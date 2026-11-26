import math
import re
from collections import Counter

import numpy as np
import ollama
import chromadb
from sentence_transformers import SentenceTransformer

CHROMA_PATH = "/home/gyana/Claude/Mat_Sci_PDF_chat_bot/data/chroma_store"
COLLECTION_NAME = "mat_sci_chunks"
EMBED_MODEL_NAME = "all-MiniLM-L6-v2"
GEN_MODEL = "qwen3.5:9b"

SYSTEM_PROMPT = (
    "You are a materials science research assistant. Answer the question using ONLY "
    "the numbered context excerpts provided. For every claim, cite the excerpt number "
    "it came from, like [1] or [2][3]. If the excerpts don't contain enough information "
    "to answer, say so explicitly instead of guessing."
)

# Retrieval defaults (Phase 8b). Chosen by eval, see tasks/todo.md:
#   "dense"  - embedding cosine only (Phase 2 behaviour)
#   "hybrid" - dense + BM25 keyword ranking, merged with reciprocal rank fusion
#   "rerank" - hybrid top-RERANK_POOL candidates re-scored by a cross-encoder
#
# 2026-11-25 eval (42 Qs, eval/results/8b-*): dense k=4 31/42 -> hybrid k=8 39/42 by
# keyword scoring (41/42 on manual read), median latency 7.0s. rerank k=6 scored 37/42
# and made a factual error (850 -> "840 C") that hybrid didn't, so hybrid is the default.
RETRIEVAL_MODE = "hybrid"
RETRIEVAL_K = 8
CANDIDATE_POOL = 50      # how deep each ranker looks before fusion
RERANK_POOL = 30         # hybrid candidates handed to the cross-encoder
RRF_K = 60               # standard RRF constant; damps the weight of top ranks
RERANK_MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

_embed_model = None
_collection = None
_corpus = None
_reranker = None


def _get_embed_model():
    global _embed_model
    if _embed_model is None:
        _embed_model = SentenceTransformer(EMBED_MODEL_NAME)
    return _embed_model


def _get_collection():
    global _collection
    if _collection is None:
        client = chromadb.PersistentClient(path=CHROMA_PATH)
        _collection = client.get_collection(COLLECTION_NAME)
    return _collection


_STOP = set(
    "a an and are as at be by for from has have in into is it its of on or that the this "
    "to was were which with what how why who when where does did do than then there these "
    "those their they can been during after before between".split()
)
# markdown/italic noise from pymupdf4llm (e.g. "0 _._ 693", "<sup>") hurts exact matching
_MARKUP = re.compile(r"</?sup>|</?sub>|[*_`]")
_TOKEN = re.compile(r"[a-z]+|\d+(?:\.\d+)?")


# Element names -> symbols, so "aluminium-bearing" matches "Fe-6.5Si-0.3Al". Single-letter
# symbols (C, N, O, S, B) are deliberately left out: "c" is also degrees C in this corpus.
_ELEMENTS = {
    "aluminium": "al", "aluminum": "al", "copper": "cu", "silicon": "si",
    "manganese": "mn", "titanium": "ti", "chromium": "cr", "nickel": "ni", "iron": "fe",
    "antimony": "sb", "tin": "sn", "niobium": "nb", "molybdenum": "mo", "zirconium": "zr",
}
_BRIT = [("isation", "ization"), ("ised", "ized"), ("ising", "izing"), ("ise", "ize")]


def _stem(t):
    """Light suffix stripper tuned for this corpus (no NLTK in the venv, and Porter keeps
    'brazilian' != 'brazil' anyway). Conservative: only touches words of 5+ letters, and
    only maps a word form onto its base so query and document agree."""
    if t in _ELEMENTS:
        return _ELEMENTS[t]
    if len(t) < 5 or not t.isalpha():
        return t
    for a, b in _BRIT:  # recrystallisation == recrystallization
        if t.endswith(a):
            t = t[: -len(a)] + b
            break
    for suf, rep, min_len in (
        ("ization", "iz", 9), ("ation", "", 8), ("ians", "", 7), ("ian", "", 6),
        ("ies", "y", 5), ("sses", "ss", 6), ("ing", "", 6), ("ed", "", 5), ("s", "", 5),
    ):
        if t.endswith(suf) and len(t) >= min_len and not t.endswith(("ss", "us", "is")):
            t = t[: -len(suf)] + rep
            break
    if t.endswith("iz"):  # recrystallized / recrystallization -> recrystall
        t = t[:-2]
    return t


def _tokenize(text):
    text = _MARKUP.sub("", text.lower())
    return [_stem(t) for t in _TOKEN.findall(text) if t not in _STOP]


class _Corpus:
    """All chunks + their stored embeddings + a hand-rolled BM25 (Okapi) index.
    1,282 chunks fit trivially in memory; built once on first hybrid/rerank call."""

    def __init__(self, k1=1.5, b=0.75):
        data = _get_collection().get(include=["documents", "metadatas", "embeddings"])
        self.ids = data["ids"]
        self.docs = data["documents"]
        self.metas = data["metadatas"]
        self.emb = np.asarray(data["embeddings"], dtype=np.float32)  # already L2-normalized
        self.k1, self.b = k1, b

        # BM25 indexes the paper title with every chunk: titles name the material and
        # process ("strip-cast Fe-6.5 wt% Si grain-oriented"), which body chunks often only
        # imply. No-LLM check on 72 answerable eval questions: facts in context 66 -> 67,
        # expected paper retrieved 68 -> 69 (f13r), no question lost. Section headings were
        # also tried and changed nothing.
        self.tfs = [
            Counter(_tokenize(re.sub(r"\.pdf$", "", m.get("source", ""), flags=re.I) + "\n" + d))
            for d, m in zip(self.docs, self.metas)
        ]
        self.lens = np.array([sum(tf.values()) for tf in self.tfs], dtype=np.float32)
        self.avgdl = float(self.lens.mean())
        df = Counter(t for tf in self.tfs for t in tf)
        n = len(self.docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def bm25(self, query):
        q = _tokenize(query)
        scores = np.zeros(len(self.docs), dtype=np.float32)
        norm = self.k1 * (1 - self.b + self.b * self.lens / self.avgdl)
        for t in set(q):
            idf = self.idf.get(t)
            if idf is None:
                continue
            tf = np.array([d.get(t, 0) for d in self.tfs], dtype=np.float32)
            scores += idf * tf * (self.k1 + 1) / (tf + norm)
        return scores

    def cosine(self, query):
        qv = _get_embed_model().encode([query], normalize_embeddings=True)[0]
        return self.emb @ qv

    def chunk(self, i, **extra):
        return {"id": self.ids[i], "content": self.docs[i], **self.metas[i], **extra}


def _get_corpus():
    global _corpus
    if _corpus is None:
        _corpus = _Corpus()
    return _corpus


def _get_reranker():
    global _reranker
    if _reranker is None:
        from sentence_transformers import CrossEncoder
        _reranker = CrossEncoder(RERANK_MODEL_NAME)
    return _reranker


def _hybrid_ranked(query, pool):
    """Reciprocal rank fusion of dense and BM25 rankings. Returns indices (best first),
    plus the dense cosine and bm25 arrays for reporting."""
    c = _get_corpus()
    cos = c.cosine(query)
    bm = c.bm25(query)
    dense_rank = np.argsort(-cos)[:pool]
    bm_rank = np.argsort(-bm)[:pool]
    fused = Counter()
    for r, i in enumerate(dense_rank):
        fused[int(i)] += 1.0 / (RRF_K + r + 1)
    for r, i in enumerate(bm_rank):
        if bm[i] > 0:
            fused[int(i)] += 1.0 / (RRF_K + r + 1)
    order = [i for i, _ in fused.most_common()]
    return order, fused, cos, bm


def retrieve(query, k=None, mode=None):
    """Top-k chunks for a query. Every returned chunk keeps `score` = dense cosine
    similarity (what logs, the eval and any refusal threshold read), whatever the mode;
    mode-specific scores are added as `rrf` / `rerank`."""
    k = k or RETRIEVAL_K
    mode = mode or RETRIEVAL_MODE

    if mode == "dense":
        query_vec = _get_embed_model().encode([query], normalize_embeddings=True).tolist()
        results = _get_collection().query(query_embeddings=query_vec, n_results=k)
        return [
            {"score": 1 - dist, "content": doc, **meta}
            for doc, meta, dist in zip(
                results["documents"][0], results["metadatas"][0], results["distances"][0]
            )
        ]

    c = _get_corpus()
    order, fused, cos, bm = _hybrid_ranked(query, CANDIDATE_POOL)

    if mode == "hybrid":
        return [
            c.chunk(i, score=float(cos[i]), rrf=round(fused[i], 5), bm25=round(float(bm[i]), 3))
            for i in order[:k]
        ]

    if mode == "rerank":
        cands = order[:RERANK_POOL]
        ce = _get_reranker().predict([(query, c.docs[i]) for i in cands])
        ranked = sorted(zip(cands, ce), key=lambda x: -x[1])[:k]
        return [
            c.chunk(i, score=float(cos[i]), rerank=round(float(s), 4), bm25=round(float(bm[i]), 3))
            for i, s in ranked
        ]

    raise ValueError(f"unknown retrieval mode {mode!r}")


def _format_context(chunks):
    return "\n\n".join(
        f"[{i + 1}] (source: {c['source']}, section: {c['section'] or 'n/a'})\n{c['content']}"
        for i, c in enumerate(chunks)
    )


def generate_answer(question, k=None):
    chunks = retrieve(question, k=k)
    context = _format_context(chunks)
    user_prompt = f"Context:\n{context}\n\nQuestion: {question}"
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]

    response = ollama.chat(model=GEN_MODEL, messages=messages, options={"num_ctx": 8192})
    answer = response["message"]["content"]

    if not answer.strip():
        # On questions with weak/noisy retrieved context, the model's internal
        # reasoning pass can occasionally run long enough to exhaust num_ctx before
        # it ever writes to `content`, producing an empty answer. Retry once with
        # reasoning capped so it's forced to actually produce output.
        response = ollama.chat(
            model=GEN_MODEL, messages=messages, think="low", options={"num_ctx": 8192}
        )
        answer = response["message"]["content"]

    return {
        "question": question,
        "answer": answer,
        "sources": [
            {"n": i + 1, "source": c["source"], "section": c["section"]}
            for i, c in enumerate(chunks)
        ],
    }


if __name__ == "__main__":
    import sys
    result = generate_answer(sys.argv[1] if len(sys.argv) > 1 else "What causes core loss in non-oriented electrical steel?")
    print(result["answer"])
    print()
    print("Sources:")
    for s in result["sources"]:
        print(f"  [{s['n']}] {s['source']} ({s['section']})")

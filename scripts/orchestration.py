import json
import re
import time
from typing import TypedDict, Optional

import ollama
from pydantic import BaseModel, ValidationError
from langgraph.graph import StateGraph, START, END

import query_log
from refusal import is_refusal
import glossary
from generation import retrieve, _format_context, _get_collection, GEN_MODEL

ROUTE_SYSTEM_PROMPT = (
    "Classify the user's question as either RETRIEVE (a specific technical question about "
    "electrical steel research that needs looking up in papers) or META (a question about "
    "the corpus itself, e.g. what topics or papers are covered). Respond with exactly one "
    "word: RETRIEVE or META."
)

GEN_SYSTEM_PROMPTS = {
    "v1": (
        "You are a materials science research assistant. Answer the question using ONLY the "
        "numbered context excerpts provided. 'sources' must list only the excerpt numbers you "
        "actually relied on. If the excerpts don't contain enough information to answer, say so "
        "explicitly in 'answer' and return an empty sources list."
    ),
    # v2 (2026-11-26): the reworded eval showed the model refusing when the fact WAS in
    # context but the question used different words (lay terms, synonyms, notation), e.g.
    # quoting "850 °C" from the right paper then refusing because the paper never says
    # "motor steel". v2 tells it to match on meaning, and to keep sources in sync with
    # inline [n] citations (f12r wrote [1] but returned sources=[]).
    "v2": (
        "You are a materials science research assistant. Answer the question using ONLY the "
        "numbered context excerpts provided.\n"
        "Users often phrase questions differently from the papers: lay terms instead of jargon "
        "('motor steel' = non-oriented electrical steel, 'heat treatment' = annealing, "
        "'aluminium-bearing' = containing Al), synonyms, or standard notation (B8/B25/B50 = "
        "magnetic induction at 800/2500/5000 A/m; P10/50 = core loss at 1.0 T and 50 Hz; "
        "element names vs symbols). Match on meaning, not exact wording: if an excerpt clearly "
        "describes the material, study or quantity the question is about, answer from it.\n"
        "Report numbers exactly as written in the excerpts and make sure each number belongs "
        "to the quantity that was asked for.\n"
        "'sources' must list every excerpt number you relied on, including any you cite inline "
        "as [n]. Only if the excerpts genuinely do not contain the information, say so "
        "explicitly in 'answer' and return an empty sources list. Never fill gaps from outside "
        "knowledge."
    ),
}
# v2 was a NEGATIVE result (eval/results/fix-questions_reworded-v1 vs -v2): reworded set
# ~24/36 (v1) vs ~21/36 (v2) on manual read. v2 barely reduced the literal refusals it
# targeted and added confident wrong numbers (f11r: "1.686 T", paper says 1.589 T) — a
# cited wrong answer is worse than a refusal. Kept for reference; v1 is the default.
PROMPT_VERSION = "v1"

MAX_RETRIES = 1  # one re-prompt on validation failure, then fail gracefully

# One context size for EVERY call to GEN_MODEL. Ollama keys a loaded model on its
# runtime options, so route (previously num_ctx=1024) and generate (8192) alternating
# forced a full model unload/reload on every call: 81 reloads across a 42-question eval
# run (Phase 8), ~15-30s each, median latency 164s/question, and one CUDA crash
# mid-reload. A bigger KV cache for the one-word route call costs nothing by comparison.
NUM_CTX = 8192

# Context budget guard. Prompt and answer share the NUM_CTX window, and when a prompt
# overflows it Ollama truncates it silently (no error), so the model can lose part of its
# instructions or excerpts without anyone knowing. Most prompts are 3-5k tokens, but 26 of
# the 1,282 chunks are >4,000 chars (tables, reference lists); a question that pulls
# several of them could overflow. The guard drops the lowest-ranked excerpts until the
# estimated prompt fits, and caps the answer so the reserve below is real.
ANSWER_MAX_TOKENS = 768   # observed answers are 60-200 tokens; passed as num_predict
RETRY_NOTE_TOKENS = 256   # room for the "previous attempt was invalid: ..." note on retry
PROMPT_BUDGET_TOKENS = NUM_CTX - ANSWER_MAX_TOKENS - RETRY_NOTE_TOKENS  # 7168
# Measured on 12 real eval prompts (Ollama prompt_eval_count): 3.6-4.8 chars/token, lowest
# on table-heavy excerpts. 3.5 errs on the side of over-estimating tokens.
CHARS_PER_TOKEN = 3.5

# Sampling for the answer call. None = the model's own default (qwen3.5: temperature 1,
# top_p 0.95, top_k 20). Sampling options don't change the loaded-model key (no reload).
# Sweep 2026-11-26 (eval/results/sweep-*, seed 42), keyword score original/reworded:
#   t=1 38/23   t=0.7 35/21   t=0.3 38/24   t=0 38/24   (+glossary: t=0.3 38/22, t=0 39/25)
# Differences are within run-to-run noise, but t=0 had the fewest answered-wrong cases
# (4+4 vs 4+5 at t=1, 6+8 at t=0.7), turned f11r's wrong 1.482 T into an honest refusal,
# and makes every run repeatable, which the noise made impossible before.
GEN_TEMPERATURE: float | None = 0
GEN_SEED: int | None = 42

# Terminology notes (glossary.py) in the generation prompt, only for lay terms found in
# the question. NEGATIVE result, kept off: +1/+1 at t=0 but 0/-2 at t=0.3 (noise), and it
# didn't fix its main target: f32r still refuses "motor steel" while quoting the 850 °C
# answer from the right excerpt. The glossary was also written after reading the reworded
# failures, so even the +1 overstates it. (Expanding the retrieval
# query with the same glossary was tested without the LLM and rejected: +1 question net on
# the reworded set, one lost, none gained on the original set.)
GLOSSARY_NOTES = False


def _gen_options() -> dict:
    opts = {"num_ctx": NUM_CTX, "num_predict": ANSWER_MAX_TOKENS}
    if GEN_TEMPERATURE is not None:
        opts["temperature"] = GEN_TEMPERATURE
    if GEN_SEED is not None:
        opts["seed"] = GEN_SEED
    return opts


class AnswerSchema(BaseModel):
    answer: str
    sources: list[int]


class GraphState(TypedDict):
    question: str
    route: str
    route_llm: str  # what the classifier said, before the corpus-word guard
    chunks: list[dict]
    context_trim: dict  # what the budget guard did (dropped / truncated / est. tokens)
    raw_content: str
    answer: str
    sources: list[dict]
    validation_error: Optional[str]
    retry_count: int


# META must also be *about the corpus* in words. The LLM alone misrouted ordinary technical
# questions to META 2x in ~150 eval questions ("How much fuel does a car save by switching
# from a pump-driven steering assist to a motor-driven one?") and answered with the paper
# list. The guard can only turn META into RETRIEVE, never the reverse, so a question like
# "Which papers discuss Goss texture?" still goes to retrieval when the LLM says so.
CORPUS_WORDS = re.compile(
    r"\b(papers?|documents?|docs|corpus|topics?|knowledge\s*base|index(ed)?|sources?|"
    r"articles?|pdfs?|files?|library|collection|covered|cover|database|dataset|"
    r"what\s+can\s+you\s+answer|what\s+do\s+you\s+know)\b",
    re.IGNORECASE,
)
_META_LABEL = re.compile(r"\bMETA\b")  # not a substring test: "METALLURGY" contains META


def route_node(state: GraphState) -> dict:
    resp = ollama.chat(
        model=GEN_MODEL,
        messages=[
            {"role": "system", "content": ROUTE_SYSTEM_PROMPT},
            {"role": "user", "content": state["question"]},
        ],
        think=False,
        # temperature 0: same question -> same route. Sampling option only, so it doesn't
        # change the loaded-model key (num_ctx does; see NUM_CTX).
        options={"num_ctx": NUM_CTX, "temperature": 0},
    )
    label = resp["message"]["content"].strip().upper()
    llm_route = "meta" if _META_LABEL.search(label) else "retrieve"
    route = llm_route
    if llm_route == "meta" and not CORPUS_WORDS.search(state["question"]):
        route = "retrieve"
    return {"route": route, "route_llm": llm_route}


def meta_node(state: GraphState) -> dict:
    all_meta = _get_collection().get(include=["metadatas"])["metadatas"]
    sources = sorted({m["source"] for m in all_meta})
    answer = "This corpus covers the following papers:\n" + "\n".join(f"- {s}" for s in sources)
    return {"answer": answer, "sources": [], "chunks": []}


def _user_prompt(question: str, chunks: list[dict]) -> str:
    notes = glossary.glossary_notes(question) if GLOSSARY_NOTES else ""
    notes = f"\n\n{notes}" if notes else ""
    return f"Context:\n{_format_context(chunks)}{notes}\n\nQuestion: {question}"


def estimate_tokens(text: str) -> int:
    return int(len(text) / CHARS_PER_TOKEN) + 1


def fit_context(question: str, chunks: list[dict], budget: int = PROMPT_BUDGET_TOKENS):
    """Drop the lowest-ranked chunks until system prompt + user prompt fit in `budget`
    tokens (estimated). Always keeps the top chunk; if that alone is too big, cuts its
    text. Returns (kept_chunks, info) where info records what was done."""
    system = GEN_SYSTEM_PROMPTS[PROMPT_VERSION]

    def est(cs):
        return estimate_tokens(system) + estimate_tokens(_user_prompt(question, cs))

    kept = list(chunks)
    before = est(kept)
    while len(kept) > 1 and est(kept) > budget:
        kept.pop()  # chunks arrive best-first, so the last one is the least relevant
    truncated = False
    if kept and est(kept) > budget:
        over_chars = int((est(kept) - budget) * CHARS_PER_TOKEN) + 1
        top = dict(kept[0])
        top["content"] = top["content"][: max(0, len(top["content"]) - over_chars)]
        kept[0] = top
        truncated = True
    info = {
        "dropped": len(chunks) - len(kept),
        "truncated_top": truncated,
        "est_tokens_before": before,
        "est_tokens_after": est(kept),
    }
    return kept, info


def retrieve_node(state: GraphState) -> dict:
    chunks = retrieve(state["question"])  # k + mode from generation.RETRIEVAL_*
    kept, info = fit_context(state["question"], chunks)
    return {"chunks": kept, "context_trim": info}


def generate_node(state: GraphState) -> dict:
    user_prompt = _user_prompt(state["question"], state["chunks"])
    if state.get("validation_error"):
        user_prompt += (
            f"\n\nYour previous attempt was invalid: {state['validation_error']}. "
            "Correct this and try again."
        )

    # think=False: with format-constrained (JSON schema) output, this model's thinking
    # pass reliably exhausts num_ctx before ever writing to content (confirmed via
    # done_reason='length' with 0-length content). Disabling thinking for this call is
    # what makes structured output actually work, not just a latency optimization.
    response = ollama.chat(
        model=GEN_MODEL,
        messages=[
            {"role": "system", "content": GEN_SYSTEM_PROMPTS[PROMPT_VERSION]},
            {"role": "user", "content": user_prompt},
        ],
        format=AnswerSchema.model_json_schema(),
        think=False,
        # num_predict is a runtime option (no model reload). An answer cut off at the cap
        # is invalid JSON, so validate -> retry -> fallback handles it.
        options=_gen_options(),
    )
    return {"raw_content": response["message"]["content"]}


_INLINE_CITE = re.compile(r"\[(\d{1,2})\]")


def validate_node(state: GraphState) -> dict:
    retry_count = state.get("retry_count", 0)
    try:
        parsed = AnswerSchema.model_validate_json(state.get("raw_content", ""))
    except (ValidationError, json.JSONDecodeError) as e:
        return {"validation_error": f"could not parse structured output: {e}", "retry_count": retry_count + 1}

    if not parsed.answer.strip():
        return {"validation_error": "answer field was empty", "retry_count": retry_count + 1}

    n_chunks = len(state["chunks"])
    invalid = [n for n in parsed.sources if n < 1 or n > n_chunks]
    if invalid:
        return {
            "validation_error": f"cited excerpt numbers {invalid} don't exist (valid range: 1-{n_chunks})",
            "retry_count": retry_count + 1,
        }

    cited = list(parsed.sources)
    if not cited and not is_refusal(parsed.answer):
        # Answered but cited nothing. If the text cites inline ("... finest (40%) [3]"),
        # trust those numbers (f13 did exactly this: [3] and [2] inline, sources=[]).
        # Otherwise it's an ungrounded answer: make the model cite or refuse.
        inline = sorted({int(m) for m in _INLINE_CITE.findall(parsed.answer) if 1 <= int(m) <= n_chunks})
        if inline:
            cited = inline
        else:
            return {
                "validation_error": (
                    "the answer gives information but 'sources' is empty. List the excerpt "
                    "numbers the answer relies on, or, if the excerpts do not contain the "
                    "answer, say so explicitly"
                ),
                "retry_count": retry_count + 1,
            }

    sources = [
        {"n": n, "source": state["chunks"][n - 1]["source"], "section": state["chunks"][n - 1]["section"]}
        for n in cited
    ]
    return {"answer": parsed.answer, "sources": sources, "validation_error": None}


def fallback_node(state: GraphState) -> dict:
    return {
        "answer": (
            "I could not produce a reliably grounded answer to this question from the "
            f"indexed papers after {state.get('retry_count', 0)} attempt(s) "
            f"(last validation error: {state.get('validation_error')})."
        ),
        "sources": [],
    }


def route_after_route(state: GraphState) -> str:
    return state["route"]


def route_after_validate(state: GraphState) -> str:
    if not state.get("validation_error"):
        return "end"
    if state.get("retry_count", 0) <= MAX_RETRIES:
        return "retry"
    return "fail"


def build_graph():
    graph = StateGraph(GraphState)
    graph.add_node("route", route_node)
    graph.add_node("meta", meta_node)
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("generate", generate_node)
    graph.add_node("validate", validate_node)
    graph.add_node("fallback", fallback_node)

    graph.add_edge(START, "route")
    graph.add_conditional_edges("route", route_after_route, {"meta": "meta", "retrieve": "retrieve"})
    graph.add_edge("meta", END)
    graph.add_edge("retrieve", "generate")
    graph.add_edge("generate", "validate")
    graph.add_conditional_edges(
        "validate", route_after_validate, {"retry": "generate", "fail": "fallback", "end": END}
    )
    graph.add_edge("fallback", END)

    return graph.compile()


_app = None


def ask(question: str, log: bool = True, log_path=None, tags: dict | None = None) -> dict:
    """Run the graph. Streams node-by-node (instead of a single invoke) so the query log
    can record per-node timings and *every* validation attempt, not just the last one.
    Returns the same final state dict as before, so existing callers are unaffected."""
    global _app
    if _app is None:
        _app = build_graph()
    initial_state: GraphState = {
        "question": question,
        "route": "",
        "route_llm": "",
        "chunks": [],
        "context_trim": {},
        "raw_content": "",
        "answer": "",
        "sources": [],
        "validation_error": None,
        "retry_count": 0,
    }

    state = dict(initial_state)
    node_timings: list[dict] = []
    attempts: list[dict] = []
    t_start = time.perf_counter()
    t_prev = t_start
    error = None
    try:
        for event in _app.stream(initial_state, stream_mode="updates"):
            now = time.perf_counter()
            for node, update in event.items():
                node_timings.append({"node": node, "secs": round(now - t_prev, 3)})
                state.update(update or {})
                if node == "validate":
                    attempts.append({
                        "attempt": len(attempts) + 1,
                        "valid": not update.get("validation_error"),
                        "error": update.get("validation_error"),
                        "raw_content": state.get("raw_content", "")[:2000],
                    })
            t_prev = now
    except Exception as e:  # log the crash, then re-raise so callers still see it
        error = f"{type(e).__name__}: {e}"
        raise
    finally:
        if log:
            record = query_log.new_record(question, tags)
            record.update({
                "route": state.get("route"),
                "route_llm": state.get("route_llm"),
                "route_overridden": state.get("route_llm") != state.get("route"),
                "chunks": query_log.summarize_chunks(state.get("chunks", [])),
                "context_trim": state.get("context_trim", {}),
                "attempts": attempts,
                "answer": state.get("answer"),
                "sources": state.get("sources", []),
                "retry_count": state.get("retry_count", 0),
                "fell_back": bool(state.get("validation_error")),
                "final_validation_error": state.get("validation_error"),
                "node_timings": node_timings,
                "total_secs": round(time.perf_counter() - t_start, 3),
                "error": error,
            })
            query_log.write_record(record, log_path)
            state["log_id"] = record["id"]
    return state


if __name__ == "__main__":
    import sys
    result = ask(sys.argv[1] if len(sys.argv) > 1 else "What causes core loss in non-oriented electrical steel?")
    print(result["answer"])
    print()
    print("Sources:")
    for s in result["sources"]:
        print(f"  [{s['n']}] {s['source']} ({s['section']})")
    print()
    print(f"route={result['route']} retries={result['retry_count']}")

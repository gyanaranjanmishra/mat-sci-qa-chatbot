# Materials-science QA chatbot (local RAG)

Ask questions about a corpus of 50 electrical-steel research papers and get answers that
cite the excerpts they came from. Everything runs locally: a 9B model on an 8 GB laptop
GPU via Ollama, no cloud LLM calls.

```
$ python scripts/cli.py "Which two components dominate the texture of deformed austenite?"
The two major texture components of deformed austenite are Cu {112}<111> and brass
{110}<112>. ...

Sources:
  [1] Transformation textures in steels.pdf (...)
```

## How it works

A LangGraph state machine:

```
START -> route -> META     -> meta (list the papers) -> END
               -> RETRIEVE -> retrieve -> generate -> validate -> ok    -> END
                                                               -> retry -> generate (once)
                                                               -> fail  -> fallback -> END
```

| Stage | What it does |
|---|---|
| **Parse + chunk** | `pymupdf4llm` to Markdown, split by section into ~375-word chunks with 60-word overlap; 1,282 chunks from 50 PDFs |
| **Index** | `all-MiniLM-L6-v2` embeddings in ChromaDB, plus an in-memory BM25 index (light stemming, element names to symbols, paper title indexed with each chunk) |
| **Route** | The LLM labels the question RETRIEVE or META at temperature 0; a corpus-word guard stops technical questions being misrouted to META |
| **Retrieve** | Hybrid search: dense and BM25 rankings merged with reciprocal rank fusion, top 8 chunks |
| **Context budget** | Drops the lowest-ranked chunks if the prompt would overflow the 8,192-token window (Ollama otherwise truncates silently) |
| **Generate** | `qwen3.5:9b` (Q4_K_M) with JSON-schema output `{answer, sources}`, temperature 0, seed 42, thinking off |
| **Validate** | Rejects unparseable output, empty answers, citations to excerpts that don't exist, and answers that cite nothing (recovering inline `[n]` citations first). One retry, then a graceful fallback |
| **Log** | Every query goes to `logs/queries.jsonl`: route, retrieved chunks, every attempt, per-node timings |

## Setup

```bash
python3.13 -m venv .venv && .venv/bin/pip install -r requirements.txt
ollama pull qwen3.5:9b
```

The PDFs are not in this repo (they are copyrighted papers). Point `CORPUS_DIR` in
`notebooks/04_index_full_corpus.ipynb` at your folder of PDFs and run it to build
`data/chroma_store`. `CHROMA_PATH` in `scripts/generation.py` sets where the index is read
from.

## Usage

```bash
.venv/bin/python scripts/cli.py "What causes core loss in non-oriented electrical steel?"
.venv/bin/python scripts/cli.py --topics          # list indexed papers
.venv/bin/python scripts/mcp_server.py            # expose retrieval as an MCP tool
```

## Evaluation

Two question sets with hand-written answer keys:

- `eval/questions.jsonl`: 42 questions (32 factual/numeric, 4 conceptual, 4 unanswerable,
  2 about the corpus), worded close to the source papers.
- `eval/questions_reworded.jsonl`: the 36 answerable ones reworded the way a user might ask
  (lay terms, synonyms, different notation; median 27% word overlap with the original).
  This is the more honest number.

A question passes if the answer contains every key fact, cites an expected paper, and isn't
a refusal; unanswerable questions pass only if the bot refuses. Every failure was also read
by hand, since keyword matching misses correctly paraphrased answers.

```bash
.venv/bin/python scripts/run_eval.py                                   # full run, original set
.venv/bin/python scripts/run_eval.py --questions eval/questions_reworded.jsonl
.venv/bin/python scripts/run_eval.py --retrieval-only                  # no LLM: is the answer in the excerpts?
.venv/bin/python scripts/run_eval.py --sweep                           # retrieval modes x k, no LLM
```

Flags `--mode --k --prompt --temperature --seed --glossary` override the defaults. Results
go to `eval/results/<run>/` (`summary.md`, `scores.jsonl`).

### Results (current defaults)

| | Original (42) | Reworded (36) |
|---|---|---|
| Correct, keyword score | 38 (90%) | 24 (67%) |
| Median latency | ~8 s | ~10 s |
| Answer in retrieved excerpts (no LLM) | 35/36 answerable | 32/36 |

At temperature 0 with a fixed seed, reruns give identical answers (42/42).

### What moved the numbers

| Change | Effect |
|---|---|
| One `num_ctx` for every call | Median latency 164 s to 7 s; Ollama had been reloading the model 81 times per run |
| Dense k=4 to hybrid BM25+dense k=8 | 31/42 to 40/42 original; 19/36 to ~23/36 reworded |
| Router at temperature 0 + corpus-word guard | 78/78 routed correctly, twice |
| Paper title in the BM25 index | Answer in context 66 to 67 of 72; no question lost |
| Temperature 1 to 0 | Same accuracy within noise, fewer confidently wrong answers, repeatable runs |

### Tried and rejected

Kept in the code (off) with the numbers in comments, because a negative result is still a
result:

- **Cross-encoder reranker** (`--mode rerank`): 38/42, and introduced a factual error.
- **"Match on meaning" prompt (v2)**: fixed few literal refusals and added confident wrong
  numbers (1.686 T where the paper says 1.589 T).
- **Lay-term glossary** (`scripts/glossary.py`): as query expansion, +1 question net with one
  lost; as prompt notes, within noise and missed its main target.
- **Down-weighting Introduction/References chunks, indexing section headings, k=10/12**:
  no gain.

### Known limits

- **Literal refusals**: asked about "motor steel", the model refuses because the paper says
  "non-oriented electrical steel", even with the right excerpt in front of it.
- **Wrong numbers** still occur on some reworded questions, for example reporting B8 when
  B50 was asked.
- **Keyword scoring** needs a manual read of every failure; it misses correct paraphrases.
- The reworded set was used to diagnose failures, so it is no longer fully held out.

## Layout

```
scripts/
  generation.py       retrieval (dense / hybrid / rerank), BM25, embeddings
  orchestration.py    LangGraph graph, prompts, validation, context budget, query logging
  cli.py              command-line interface
  mcp_server.py       MCP server exposing retrieval
  run_eval.py         eval runner and scorer
  refusal.py          shared "excerpts don't contain this" detector
  glossary.py         lay-term glossary (experimental, off)
  chunking.py, one_pdf_parsing.py   ingestion
  test_*.py           stubbed tests: retry/validation, router, context budget
notebooks/            build phases 1-6 (parsing, chunking, FAISS vs Chroma, indexing, generation, orchestration)
eval/                 question sets and results
docs/                 real prompt/response transcripts, AWS deployment notes
tasks/todo.md         phase-by-phase plan and lab notebook
```

Run the tests with `.venv/bin/python scripts/test_retry_edge.py` (likewise
`test_router.py`, `test_context_budget.py`).

## License

MIT, see [LICENSE](LICENSE). The research papers the index is built from are not included and are not covered by this license.

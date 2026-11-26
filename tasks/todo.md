# Mat Sci PDF QA Chatbot — build plan

Corpus: 50 PDFs at `/home/gyana/Claude/projects/Mat_Sci_QA_chatbot/` (electrical steel / texture / magnetic properties research). Don't copy the 209MB into this repo — reference that path from config.

Stack: Ollama (Qwen3.5-9B for generation/routing, Qwen2.5-Coder 7B if any code-shaped step appears) + LangGraph (orchestration) + FAISS or ChromaDB (retrieval) + MCP (tool layer) + Pydantic (structured-output validation).

Guiding rule from the methodology: prove each phase standalone with plain scripts before wiring it into the LangGraph orchestrator. Don't skip ahead to orchestration before phases 1–3 work on their own.

## Phase 0 — Environment
- [ ] Install Ollama, confirm it's running (`ollama list`)
- [ ] Pull models: `ollama pull qwen3.5:9b` (or the closest tagged Q4_K_M variant available), `ollama pull qwen2.5-coder:7b`
- [x] Create Python venv; install `pymupdf`, `pymupdf4llm`, `rapidocr_onnxruntime` (OCR backend, for the 1 scanned PDF in the corpus), `sentence-transformers`, `faiss-cpu` (or `chromadb`), `langgraph`, `langchain-ollama`, `pydantic`, `typer`
- [ ] Sanity check: confirm `ollama run qwen3.5:9b` generates and GPU offload is full (check `nvidia-smi` during a generation)

## Phase 1 — PDF parsing & chunking (no LLM yet, pure code)
- [x] Start with 2–3 PDFs only, not all 50 (used ES-review.pdf)
- [x] Extract text with PyMuPDF `fitz` blocks — hand-rolled column/header/footer/table/caption
      heuristics; hit real limits (over/under-filtering, chart-embedded axis text impossible to
      catch reliably with position/regex heuristics alone). Abandoned in favor of below.
- [x] Switched to `pymupdf4llm` (ML-based layout engine, `use_layout(True)`) — classifies each
      region as text/title/table/picture/header/footer properly. `header=False, footer=False`
      drops header/footer using the library's own classification. Tables come out as real
      markdown tables. Picture-embedded text (chart axis labels/tick values/legends) is wrapped
      in `<!-- Start of picture text --><!-- End of picture text -->` markers by the library
      itself — stripped via regex in `extract_pdf_text()`, exact rather than heuristic.
      Final implementation: `scripts/one_pdf_parsing.py`.
- [x] Verify on 2-3 more PDFs (different journals/layouts likely behave differently) before
      moving to chunking — confirmed working across several papers
- [x] Found edge case: `6.5Si-workability.pdf` is a scanned image (0 extractable text, 1 full-page
      image per page) — `pymupdf4llm`'s `use_ocr=SELECT_KEEP_OLD` default auto-invokes OCR on
      pages with no text layer once a backend is installed. Installed `rapidocr_onnxruntime`
      (pure pip, CPU/ONNX, no system package needed) — no code changes needed, extraction just
      started working. ~5s/page OCR, ~19s for this 4-page doc.
- [x] Audited all 50 PDFs for scanned pages (checked page-1 text length) — only this ONE file is
      scanned, rest have real text layers. OCR overhead across the full corpus is negligible.
- [x] Investigated "tables not picked up properly" report. Two distinct issues found:
      (a) false-positive tables — layout model sometimes misclassifies a 2-column Article-Info/
      Abstract box as a table (low stakes, abstract text still present, just oddly boxed)
      (b) genuine tables with multi-row spanning headers + wrapped multi-line cells don't
      round-trip correctly into flat markdown tables (e.g. ES-review.pdf's magnetic properties
      table) — a hard, general PDF-table-extraction problem, not specific to this library.
      Decision: not worth perfecting now — the raw data/names are still present in the text even
      when misaligned. Revisit only if Phase 8 eval shows the model actually gets table-based
      questions wrong because of it.
- [x] Decide chunking strategy (~300-500 tokens, with overlap; fixed-size vs section-aware) once
      extraction is confirmed clean across multiple papers — `notebooks/02_chunking.ipynb`:
      `parse_blocks()` splits extracted markdown into heading/paragraph/table blocks,
      `merge_table_captions()` folds a preceding run of caption-like lines (e.g. "Table 1" +
      title) into the table block that follows, `chunk_blocks()` accumulates paragraphs into
      ~375-word (~500 token) buffers with 60-word overlap, flushing on headings. Word count is
      a rough token proxy — revisit with the real embedding tokenizer in Phase 2.
- [x] When chunking: keep each detected markdown table as one intact chunk, don't split mid-table
      — tables (already merged with caption) always flush and stand alone, never combined with
      surrounding text.
- [x] Checkpoint: print 5 sample chunks and manually confirm they're coherent, self-contained
      passages — verified on ES-review.pdf.
- [x] Run the same chunking pipeline on 2-3 other PDFs (different heading/table layouts) before
      treating the chunking strategy as locked in for the full 50-PDF corpus — ran on
      `6.5Si-workability.pdf`, `Characterization of microstructure, texture and.pdf`,
      `Effect of initial grain size...nonoriented electrical steels.pdf`. Found and fixed a real
      bug: `merge_table_captions`'s caption heuristic (short line, no ending punctuation) was
      swallowing unrelated short paragraphs — specifically author/affiliation lines sitting right
      above the known misclassified Article-Info/Abstract "table" — into that table's chunk.
      Fixed by requiring the first line of a caption run to match `^(table|fig\.?|figure)\s*\d+`
      before merging kicks in. Re-verified clean across all 4 PDFs after the fix.
      Known, deliberately deferred (same "not worth it until Phase 8 eval" call as the
      article-info false-positive table): boilerplate lines (journal name, URL) sometimes become
      their own near-empty (1-5 word) chunks or get treated as a section heading, because
      `pymupdf4llm` occasionally emits them as markdown headings.

## Phase 2 — Embedding & retrieval (still no generation LLM)
- [x] Embed chunks with `sentence-transformers` (e.g. `all-MiniLM-L6-v2` or `bge-small-en`)
      — `all-MiniLM-L6-v2`, 384-dim, `normalize_embeddings=True` (cosine similarity).
- [x] Store in FAISS or ChromaDB — built both (`notebooks/03a_embed_retrieve_faiss.ipynb`,
      `03b_embed_retrieve_chroma.ipynb`) on a 4-PDF subset for comparison; identical retrieval
      results (FAISS's `IndexFlatIP` is exact search, so no accuracy difference at this scale).
      Chose **ChromaDB** — metadata (type/section/source) lives with the vector instead of a
      hand-rolled side list, and it leaves room for filtered queries later.
- [x] Write a bare retrieval script: query in, top-k chunks out — `retrieve()` in both notebooks;
      full-corpus version in `notebooks/04_index_full_corpus.ipynb`.
- [x] Checkpoint: run 5 questions you know the answer to and manually verify the retrieved
      passages actually contain the answer — ran 8 (5 original + 3 corpus-specific) against the
      full 1282-chunk index, results look right on manual read-through.
- [x] Indexed the full 50-PDF corpus — `notebooks/04_index_full_corpus.ipynb`, persisted to
      `data/chroma_store` (collection `mat_sci_chunks`) so later phases can load it without
      re-embedding. 1282 chunks, 0 extraction failures (down from 1 — see bug below).
- [x] Fixed a real extraction bug found during the full-corpus run: `pymupdf4llm`'s layout model
      misclassified every region on `Recent_developments_of_non-oriented_electrical_steel_sheets.pdf`
      (two-column IEEE Xplore layout) as header/footer, so `header=False, footer=False` silently
      dropped the entire paper (0 chunks) even though raw `fitz` text extraction confirmed the
      content was there. Fixed in `scripts/one_pdf_parsing.py`: if the layout-based markdown comes
      back under 200 chars, fall back to raw per-page `fitz` text (no markdown structure/table
      detection, but recovers the content). Recovered paper now yields 7 chunks.
- [ ] Decide whether to re-run the deferred boilerplate-junk-chunk cleanup (todo Phase 1) now that
      the full corpus is indexed and it's easier to see how often it actually shows up in results

## Phase 3 — Local LLM generation (standalone, no orchestration yet)
- [x] Write a script: retrieved chunks + question → prompt → Ollama (Qwen3.5-9B) → answer —
      `scripts/generation.py`, `generate_answer(question, k=4)`. Uses `ollama.chat()` (not
      `generate()`) so the model's `thinking` trace comes back separated from `content` —
      needed since qwen3.5:9b does visible chain-of-thought and we only want the final answer.
      `num_ctx=8192` (default 4096 was too tight once context + reasoning are counted together).
- [x] Require the answer to cite which chunk/paper it drew from — system prompt requires
      numbered citations like [1]/[2][3] referencing the numbered context excerpts; `sources`
      in the return value maps each number back to paper + section so citations are checkable
      against what was actually retrieved, rather than trusting the model to reproduce exact
      filenames.
- [x] Checkpoint: run the same 5 questions from Phase 2 end-to-end (plus the 3 corpus-specific
      ones from Phase 2's expanded checkpoint — 8 total); check both answer quality and whether
      citations are correct — `notebooks/05_generation.ipynb`. Automated check: every [N] the
      model cites must exist in its own retrieved sources list (0 invalid citations across all
      8 runs). Manual read-through: answers correctly grounded and cite real content.
- [x] Found and fixed a reliability bug during the checkpoint: one question ("What texture forms
      during grain growth...") got retrieved context that was mostly junk (a keywords list, a
      references bibliography, the known false-positive article-info table) and the model
      returned a **completely empty answer** instead of the "say so explicitly" fallback the
      system prompt asks for. Diagnosis: the model's internal reasoning pass ran long enough
      (23k chars / 5675 tokens) to exhaust `num_ctx=8192` before ever writing to `content` —
      confirmed non-deterministic (a rerun of the identical prompt succeeded). Fix in
      `generate_answer()`: if `content` comes back empty, retry once with `think="low"` to cap
      the reasoning pass. Verified with 3 repeat runs of the failing question — all produced
      real, correctly-grounded answers.

## Phase 4 — Orchestration graph (LangGraph)
- [x] Node: route — fast `think=False` classification call (RETRIEVE vs META), `num_ctx=1024`
      since it only needs to output one word.
- [x] Node: retrieve — Phase 2 `retrieve()` wrapped as a graph node.
- [x] Node: meta — answers corpus-level questions (e.g. "what papers are covered") directly from
      ChromaDB metadata (`collection.get(include=["metadatas"])`), no generation LLM call needed.
- [x] Node: generate answer with citation (Phase 3 logic, wrapped).
- [x] Node: validate output (Pydantic schema: `{answer: str, sources: list[int]}`) — force
      structured output via Ollama's `format=<json schema>` param, not free-text + regex
      parsing. All in `scripts/orchestration.py`.
- [x] Retry edge: on validation failure (bad JSON, empty answer, or a cited excerpt number that
      doesn't exist in what was retrieved), re-prompt once with the error appended to the
      prompt, then fall back to a graceful failure message (bounded — max 1 retry, no infinite
      loop).
- [x] Found a real interaction bug while wiring this up: forcing JSON-schema output while the
      model's thinking mode is on reliably exhausts `num_ctx` before any content is written at
      all (`done_reason='length'`, 0-length content) — worse than Phase 3's free-text case, and
      Phase 3's `think="low"` retry mitigation didn't fix it either. Root cause isolated by
      testing `think=False` vs `think="low"` vs default with `format=` set: only fully disabling
      thinking produced clean, fast (~2-30s) structured JSON. Fixed by setting `think=False`
      specifically on the schema-constrained generate call (`generate_node` in
      `scripts/orchestration.py`) — this supersedes Phase 3's `think="low"` retry patch for the
      generation node (that patch stays relevant only if Phase 3's script is used standalone
      outside the graph).
- [x] Checkpoint: same 8 questions from Phase 2/3 plus 1 meta-question, through the full graph —
      `notebooks/06_orchestration.ipynb`. All 9 passed with 0 retries and 0 validation failures,
      route branched correctly (8x retrieve, 1x meta). Caveat: since nothing failed validation in
      this run, the retry edge's logic was exercised in isolated testing but not observed firing
      live end-to-end in the checkpoint — worth a forced-failure test if this becomes load-bearing
      later (e.g. Phase 8 eval).

## Phase 5 — Tool/MCP layer
- [x] Wrap the retrieval function as an MCP tool — `scripts/mcp_server.py`, `FastMCP` server
      exposing `retrieve_chunks(question, k)` (wraps `generation.retrieve()`) and
      `list_papers()` (wraps the same ChromaDB metadata query used by the graph's `meta` node).
      Verified with a real MCP client session over stdio (not just direct function calls) —
      `list_tools()` correctly discovers both tools with their JSON schemas, both tools return
      real results when called through the actual JSON-RPC wire protocol.
      Note: this is a separate interface, not wired into the Phase 4 graph — `orchestration.py`
      still calls `generation.retrieve()` directly in-process (simpler/faster for our own code).
      The MCP server exists so an external MCP client (Claude Desktop, Claude Code, etc.) can
      query the corpus without needing this codebase at all.
- [x] "Optional: filesystem MCP server... for list topics/papers" — superseded by `list_papers()`
      above (reads indexed metadata, not the raw PDF folder — more accurate since it reflects
      what's actually searchable, not just what files exist on disk).

## Phase 6 — CLI
- [x] Typer CLI: ask a question, print answer + cited sources — `scripts/cli.py`, wraps
      `orchestration.ask()`. Tested end-to-end, correct grounded answer + citations.
- [x] `--topics` flag: list indexed papers/topics — reads ChromaDB metadata directly (same
      source as the graph's `meta` node), not the raw PDF folder. Tested, lists all 50.

## Phase 7 — Web app / portfolio presentation
- [x] Decision (2026-07-24): no live web app / hosted deployment — portfolio traffic is
      low enough that even the cheapest option (~$5/mo Lightsail, retrieval-only, no GPU
      generation) isn't worth it. Going with a static write-up instead: real recorded
      transcripts + architecture/bug narrative, published as a Medium post + portfolio
      case study, linking back to this repo.
- [x] `docs/prompts_and_responses.md` — real, unedited transcripts from the actual
      pipeline: route classification, the META path (no LLM call), a full RETRIEVE path
      worked example (retrieval scores -> full prompt -> structured JSON response ->
      validation), the empty-answer failure case with the `think=False` fix, and the
      layout-misclassification extraction bug. This is the content backbone for the
      Medium post.
- [x] `docs/aws_deployment_guide.md` — reference-only deployment guide (explicitly *not*
      deployed): architecture (retrieval hosted, generation stays local-only), a reference
      FastAPI wrapper, Lightsail step-by-step, verified current AWS cost numbers
      (Lightsail ~$5/mo vs. self-hosted GPU ~$384/mo vs. Bedrock hosted-generation
      pennies/mo), and a conceptual CI/CD workflow. Written so the reasoning is legible
      even though nothing is actually running.
- [x] Medium post #1 drafted — `Medium/01-local-rag-electrical-steel/` (article.md +
      4 custom infographic-style figures in images/, rendered via headless Chrome to
      match the user's reference visual style). Voice modeled on a reference Towards
      Data Science article (punchy hooks, direct first-person, scenario framing) per
      user's example link. Real bug transcripts shown as code blocks, not just described.
      Still needs: user's own voice pass, and a repo link before publishing.

## Phase 8 — Logging / eval (ongoing, not a one-time step)
- [x] Log every query: retrieved chunks, generated answer, validation pass/fail, retry count (SQLite or JSONL)
      — `scripts/query_log.py` + `orchestration.ask()` (2026-11-25). JSONL at `logs/queries.jsonl`
      (override with `MATSCI_QUERY_LOG` env var or `ask(..., log_path=)`). `ask()` now *streams*
      the graph instead of `invoke()` so each record carries per-node timings and every
      validation attempt (valid/error/raw output), not just the last error. Crashes are logged
      too, then re-raised. Return value unchanged, so `cli.py`/notebooks keep working; the CLI
      now logs every real query by default.
- [x] Forced-failure test of the retry edge (the open caveat from the Phase 4 checkpoint) —
      `scripts/test_retry_edge.py`, stubs `ollama.chat` with scripted outputs and runs the real
      compiled graph. 4/4 pass: valid first try; bad citation -> retry -> recovers (retry prompt
      verified to carry the error); non-JSON -> retry -> recovers; persistent failure -> exactly
      2 generate calls then fallback (bounded, no third call).
- [x] Eval set — `eval/questions.jsonl`, 42 questions: 32 single-paper factual/numeric (written
      from real chunks, each with expected source paper(s) + must-contain key-fact groups),
      4 conceptual multi-paper, 4 out-of-corpus (must refuse), 2 meta (must route META).
- [x] Eval runner — `scripts/run_eval.py`. `--retrieval-only` (no LLM: hit@1/4/10, MRR, top-1
      score distribution) and full mode (real `ask()`, per-question scores + `summary.md` with
      every failure printed alongside its answer, so keyword-scoring errors get caught by eye).
      Results in `eval/results/<run>/`.
- [x] Retrieval baseline (`eval/results/baseline-retrieval/`): hit@1 75%, **hit@4 94%**,
      hit@10 100%, MRR 0.844. Misses: f08 (rank 5), f32 (rank 9), both strip-casting/texture
      questions where many papers share vocabulary. Top-1 cosine score separates answerable
      (min 0.595) from out-of-corpus (max 0.527) cleanly on this set -> candidate pre-LLM
      refusal gate.
      Gotcha found: several indexed filenames contain U+202F narrow no-break spaces
      ("4.5 wt%"), so naive string equality on source names silently fails — runner
      normalizes whitespace before comparing.
- [x] Before trusting any phase, look at the failure rate — don't assume it works because it worked once
      **First full run (`eval/results/baseline/`) found a real perf bug:** median 164s/question,
      one CUDA crash. Cause: route node used `num_ctx=1024`, generate used 8192, and Ollama
      reloads the model whenever runtime options change -> 2 full reloads per question (81
      model loads in the Ollama journal for 42 questions; at 8192 ctx only 32/34 layers fit
      in 8GB VRAM). Fix: single `NUM_CTX = 8192` constant for every call in
      `orchestration.py`. Retry-edge tests re-run after the change: 4/4 pass.
      Also fixed an eval-scorer bug: the v1 refusal regex matched any negation ("unable to be
      cold-rolled") and flagged a correct answer as a refusal; now it must refer to the context.
- [x] **Current baseline (`eval/results/run2-samectx/`, 2026-11-25):**
      overall 31/42 (74%) by keyword scoring, 32/42 (76%) after manual read (f25 is correct:
      it gave the Miller indices {110}<112>/{112}<111> instead of the names Brass/Copper).
      Route 42/42. Retrieval hit@4 (paper) 34/36. Cited an expected paper 31/36.
      Out-of-corpus refusals 4/4. Retries 0, fallbacks 0, crashes 0.
      **Median latency 7.8s** (was 164s), excluding the one-off cold model load.
      Failure breakdown (11):
        - 7 right paper, but the chunk holding the fact wasn't in the top 4 (f03 f04 f06 f13 f15 f22 c04)
        - 2 wrong paper entirely (f08 rank 5, f32 rank 9)
        - 1 real generation error: f21 *inverted* the meaning (said low A = worse quality;
          the paper says low A = better). Cited the right paper, which makes it look trustworthy.
        - 1 scorer false negative (f25, above)
      Refusals were honest: every "excerpts don't contain X" on an answerable question
      was a case where X really was missing from the retrieved chunks.
      Context coverage vs k (facts present in retrieved text, no LLM): k=4 26/36,
      k=6 28/36, k=8 29/36, k=10 29/36 -> raising k helps a little, then plateaus; the rest
      needs better ranking, not more chunks.

## Phase 8b — improvements the eval points at (re-run `run_eval.py` after each)
- [x] Retrieval modes in `generation.retrieve(query, k=None, mode=None)` (2026-11-25):
      `dense` (old behaviour), `hybrid` (dense + hand-rolled Okapi BM25 over all 1,282 chunks,
      merged with reciprocal rank fusion, RRF_K=60, 50-deep candidate pools), `rerank` (hybrid
      top-30 re-scored by `cross-encoder/ms-marco-MiniLM-L-6-v2`, already in the HF cache).
      No new dependency: BM25 is ~30 lines on numpy; the tokenizer strips pymupdf4llm markup
      (`_ * <sup>`) so "0 _._ 693"-style artifacts don't break keyword matching. Every chunk
      keeps `score` = dense cosine whatever the mode, so logs and a future refusal gate stay
      comparable. Defaults live in `RETRIEVAL_MODE` / `RETRIEVAL_K`; `orchestration.py` and
      the eval read them; the MCP tool's default k is now 8.
- [x] Sweep without the LLM (`run_eval.py --sweep`, `eval/results/8b-v2-sweep/`): answer facts
      present in the retrieved text, 36 answerable Qs:
        dense k4 28 | k6 30 | k8 31   hybrid k4 31 | k6 32 | **k8 35**   rerank k4 33 | k6 34 | k8 34
      Retrieval cost: dense ~6ms, hybrid ~13ms, rerank ~135ms per query (all trivial vs ~7s LLM).
- [x] Full LLM eval on the two leaders (re-scored with the final scorer):
        | run | correct | median / max latency |
        | dense k4 (`run2-samectx`)  | 31/42 (74%) | 7.8s / — |
        | **hybrid k8 (`8b-hybrid-k8`)** | **40/42 (95%)**, 41/42 on manual read | 7.0s / 29.8s |
        | rerank k6 (`8b-rerank-k6`) | 38/42 (90%) | 6.1s / 9.8s |
      **Chosen default: hybrid, k=8.** Rerank answered f32 with a wrong value ("840 C", paper
      says 850 C); hybrid had no factual errors. The f21 meaning inversion from the dense run
      also went away with the richer context. Out-of-corpus refusals 4/4 in all three runs.
      Remaining hybrid failures: f13 (the chunk with "7.6 um" ranks 21st; real miss) and f25
      (scorer false negative: correct Miller indices instead of the names Brass/Copper).
      **Caveat:** I wrote the questions from chunk text, so their wording overlaps the source
      more than a real user's would, which favours BM25. Add paraphrased versions before
      treating 95% as the real-world number.
- [x] Scorer fixes found while doing this: italic markup inside numbers, papers writing
      `{4 1 1}` with spaces (f06 answer key), and refusals phrased "none of the excerpts
      contain ..." / "they do not contain ..." (u01 was a correct refusal scored as wrong).
      `--rescore RUN --mode M --k K` re-scores saved answers without LLM calls.
- [x] Raise k 4 -> 8: done as part of hybrid k8 (8 chunks + prompt fit in NUM_CTX=8192;
      0 retries, 0 fallbacks)
- [x] Hybrid retrieval: BM25 keyword + embeddings
- [x] Cross-encoder reranker: built and measured, not the default (see above); keep as an option
- [ ] Pre-LLM refusal gate: top-1 cosine < ~0.56 -> refuse without an LLM call (answerable
      min 0.595 vs out-of-corpus max 0.527 on this set; needs more out-of-corpus questions
      before trusting the threshold)
- [ ] Validate node: reject a non-refusal answer with an empty sources list (1/36 "uncited")
- [x] Reworded eval set (2026-11-26) — `eval/questions_reworded.jsonl`: 36 answerable
      questions (ids `<orig>r`), same answer keys, written the way a user would ask (lay terms,
      synonyms, no copied phrasing; each row keeps `original_question`). Median content-word
      overlap with the original wording: 27%.
      No-LLM sweep (`eval/results/reworded-sweep/`), facts in context:
        dense k4 25 | k8 29   hybrid k4 25 | k6 28 | **k8 32**   rerank k6 29 | k8 29   (of 36)
      -> BM25's edge shrinks with natural wording (hybrid = dense at k4), but hybrid k8 still leads.
      Full LLM eval:
        | run | source-like wording | reworded |
        | dense k4 | 31/42 | 19/36 (53%), false refusals 12/36 |
        | **hybrid k8** | 40/42 | 22/36 scorer, **23/36 (64%) manual** (c01r correct), false refusals 7/36 |
      **Honest headline: ~64% on natural phrasing, not 95%.** Failure read-through (hybrid):
        - 5 *over-literal refusals with the fact in context*: f10r f11r f20r f27r f32r. f32r quotes
          "850 °C" from the right paper then refuses because the paper never says "motor steel";
          f11r doesn't map "flux density at 2500 A/m" to the paper's "B25".
        - 5 retrieval misses: f06r f14r f22r f24r f31r. Two are vocabulary: "Brazilian" vs
          "Brazil" (BM25 has no stemming), "aluminium" vs "Al".
        - 1 factual error: f12r reported B20 (1.46 T) as B50 (paper: 1.55 T), and wrote [1]
          inline while returning an empty `sources` list (validation allows it).
        - 1 ambiguous question I wrote: f25r ("worked at high temperature" -> recrystallized).
        - 1 partial: f05r ("up to 0.5%" instead of naming 0.3 and 0.5).
      Router flake: in the dense run f18r ("How much fuel does a car save...") was routed META
      and answered with the paper list.
- [x] Generation prompt v2 (2026-11-26) — **negative result, reverted.** `GEN_SYSTEM_PROMPTS`
      now holds v1 + v2, `PROMPT_VERSION = "v1"`, `run_eval.py --prompt` to switch. v2 told the
      model questions may use lay terms/synonyms/notation (B25 = induction at 2500 A/m) and to
      match on meaning, report numbers exactly, and keep sources in sync with inline [n].
        | run (hybrid k8 + stemming) | scorer | manual |
        | reworded, v1 (`fix-questions_reworded-v1`) | 23/36 | ~24/36 |
        | reworded, v2 (`fix-questions_reworded-v2`) | 19/36 | ~21/36 |
        | original, v2 (`fix-questions-v2`) | 40/42 | 41/42 (unanswerable 4/4 kept) |
      v2 barely moved the targeted literal refusals (f27r, f32r still refuse) and introduced
      confident wrong answers: f11r "1.686 T" (paper: 1.589 T), f05r "0 to 0.7%" (paper: 0.3
      and 0.5). A cited wrong number is worse than a refusal. Run-to-run noise for the same
      config is about ±1-2 (v1: 22 then 23), so -3 to -4 plus a new error type reads as real.
      Lesson: "be less literal" trades refusals for hallucinated numbers on a 9B model; the
      literal refusals need a retrieval-side fix (better chunks) rather than a looser prompt.
- [x] BM25 tokenizer: light stemming + element-name -> symbol map (`generation._stem`,
      no new dependency; single-letter symbols excluded since "c" is also degrees C).
      15/15 word-pair unit checks pass. Effect measured with the no-LLM sweep, hybrid k8:
      original 35 -> 35, reworded 32 -> 31 (fixed the target f14r "Brazilian"; f13r/f22r
      slipped below the cut). Neutral within noise; kept as standard BM25 practice.
      Rerank improved on the original set (k8 34 -> 36) but not on reworded (29 -> 30).
- [x] **Router fix (2026-11-26).** It routed technical questions to META 2x across ~150 (f18r in
      the dense run, f25r in the v1 run) and answered with the paper list. Changes in
      `orchestration.route_node`:
        1. `temperature: 0` on the classify call (it ran at Ollama's default sampling
           temperature, so the same question could flip). Sampling option only: no reloads.
        2. Corpus-word guard (`CORPUS_WORDS`): META is honoured only if the question mentions
           papers/documents/topics/corpus/index/etc.; otherwise -> RETRIEVE. One-directional,
           so "Which papers discuss Goss texture?" still retrieves.
        3. Exact label match (`\bMETA\b`); the old `"META" in label` also matched "METALLURGY".
        4. State + query log now record `route_llm` and `route_overridden`.
      `scripts/test_router.py`: 10 stubbed cases incl. both real misroutes, 2/2 tests pass;
      retry-edge tests still 4/4.
      Live check, all 78 eval questions (42 original + 36 reworded) routed twice: **78/78
      correct both passes, 78/78 identical labels**, guard fired 0 times, ~0.6s per route call.
      So the misroutes were sampling noise that temperature 0 removes; the guard is a backstop.
- [ ] Grow the eval set further and add a wording-only check (f21-style meaning inversions
      aren't caught by keyword scoring); fix f25r's ambiguous wording
- [ ] f13: grain-size number sits in a chunk that ranks 21st; try a query-expansion or
      section-aware boost, or accept it
- [ ] Extraction artifact: pymupdf4llm italic markup splits numbers ("0 _._ 693"), so
      exact-number matching on chunk text fails; consider stripping `_` markup in chunking

---
**Status (2026-11-26, later):** Tried both fixes. Stemming: neutral. Prompt v2: worse (confident
wrong numbers), reverted to v1. Current config: hybrid k8 + stemming + prompt v1, ~24/36 reworded,
41/42 original. Router fixed (temperature 0 + corpus-word guard; 78/78 live). Next: git/requirements/README.
**Status (2026-11-26):** Reworded eval: hybrid k8 scores ~64% on natural phrasing (dense k4: 53%),
vs 95% on source-like wording. Biggest levers: over-literal refusals (prompt) and vocabulary
mismatch (stemming/synonyms in BM25).
**Status (2026-11-25, later):** Phase 8b retrieval done: hybrid BM25+dense, k=8 is the default,
40/42 (95%) on the eval set, 7.0s median. Open 8b items: refusal gate, uncited-answer check,
paraphrased eval questions, f13.
**Status (2026-11-25):** Phase 8 logging + eval harness done; baseline 32/42 (76%), 7.8s median.
Housekeeping still open: `git init` + `.gitignore` (exclude .venv, logs/, eval/results/?, chroma_store,
*:Zone.Identifier), `requirements.txt`, README, delete stray `notebooks/chroma_store`.

**Status (2026-08-01):** Phases 1–7 done. Phase 0's checkboxes are stale (never checked off) but the environment they describe is confirmed working — Ollama + qwen3.5:9b + GPU offload were verified in Phase 3/4 testing. Only Phase 8 (ongoing logging/eval) and the one deferred Phase 1/2 boilerplate-chunk cleanup remain open.
**When stuck:** come back with which numbered checkbox you're on and what broke — that's enough context to pick back up.

### Context budget guard (2026-11-26)
- [x] Prompt + answer share NUM_CTX=8192; Ollama silently truncates an overflowing prompt. Measured 3.6-4.8 chars/token on 12 real prompts; largest eval prompt 6,602 real tokens (fits, but no protection).
- [x] `fit_context()` in orchestration.py: budget = 8192 - 768 answer (num_predict cap) - 256 retry note = 7,168 est. tokens at a conservative 3.5 chars/token. Drops lowest-ranked chunks first; truncates the top chunk only if it alone overflows. Result logged as `context_trim`.
- [x] scripts/test_context_budget.py 6/6; retry 4/4 and router 2/2 still pass.
- [x] Eval impact: trims 3/78 questions (f25, f25r, f27r), none loses key facts or expected paper. f25 live run still correct (Cu + brass).

### Quality fixes + temperature sweep (2026-11-26)
- [x] Validation: an answer that cites nothing and isn't a refusal -> sources recovered from inline [n] if present, else retry ("'sources' is empty..."). Refusal regex moved to scripts/refusal.py (shared by validation and scoring; rescoring reproduces 37/42, 21/36). Tests: test_retry_edge 8/8.
- [x] f21/f21r answer key: dropped ['100'] group (correct answers were scored fail).
- [x] f13 retrieval: BM25 now indexes paper title with each chunk (facts in context 66->67/72, f13r recovered, nothing lost). Tried + rejected: section headings in BM25 (no change), down-weighting Introduction/References (no change), k=10/12 (budget guard trims it back).  f13 itself still misses ("smallest" vs "much smaller"): known limit.
- [x] Glossary (scripts/glossary.py): query expansion rejected (+1 net, 1 lost); prompt notes rejected (noise-level, f32r still refuses). Off by default; --glossary flag. Caveat: written after reading reworded failures.
- [x] Temperature sweep, seed 42 (sweep-*): t1 38/23, t0.7 35/21, t0.3 38/24, t0 38/24, t0.3+g 38/22, t0+g 39/25. Default now temperature 0, seed 42.
- [ ] Remaining: literal refusals with facts in context (f30r, f32r), wrong numbers f32 (840 vs 850 °C) and f12r (B8 vs B50).

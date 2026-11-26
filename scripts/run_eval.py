"""Phase 8 eval runner.

Two modes:
  --retrieval-only   no LLM; hit@1/4/10 + MRR per question (seconds). Separates
                     "retrieval missed it" from "generation got it wrong".
  (default)          full graph via orchestration.ask(); every query logged to
                     eval/results/<run>/queries.jsonl; per-question scores + summary.md.

Scoring is deliberately simple and transparent (keyword groups, not an LLM judge):
  facts_ok      every must_contain group has at least one alternative in the answer
  refused       answer matches a "the excerpts don't cover this" pattern
  correct       answerable: facts_ok and not refused | unanswerable: refused | meta: route ok
Keyword scoring under-credits paraphrases and can over-credit a stray number, so every
failure is printed with its answer for a manual read before trusting the headline number.

Usage:
  .venv/bin/python scripts/run_eval.py --retrieval-only
  .venv/bin/python scripts/run_eval.py                 # all questions
  .venv/bin/python scripts/run_eval.py --ids f01 u01   # subset
"""
import argparse
import json
import re
import statistics
import sys
import time
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

QUESTIONS_PATH = ROOT / "eval" / "questions.jsonl"
RESULTS_DIR = ROOT / "eval" / "results"

from refusal import REFUSAL_RE, is_refusal  # noqa: E402,F401  (shared with validation)


def load_questions(path=QUESTIONS_PATH, ids=None):
    qs = [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]
    if ids:
        qs = [q for q in qs if q["id"] in set(ids)]
    return qs


def _norm(text: str) -> str:
    text = (text or "").lower()
    for d in ("–", "—", "−", "‐"):
        text = text.replace(d, "-")
    text = text.replace(" ", " ").replace(" ", " ").replace(" ", " ")
    # pymupdf4llm italic markup can split numbers: "0 _._ 693" -> "0.693"
    text = re.sub(r"</?su[pb]>|[*_`]", "", text)
    return re.sub(r"(\d)\s*\.\s+(\d)|(\d)\s+\.\s*(\d)", lambda m: f"{m.group(1) or m.group(3)}.{m.group(2) or m.group(4)}", text)


def src(name: str) -> str:
    """Filenames in the index contain narrow no-break spaces (e.g. '4.5\\u202fwt%'),
    so compare sources on a whitespace-normalized key."""
    return re.sub(r"\s+", " ", (name or "").replace(" ", " ").replace(" ", " ")).strip().lower()


def facts_ok(answer: str, groups: list[list[str]]) -> tuple[bool, list[list[str]]]:
    a = _norm(answer)
    missing = [g for g in groups if not any(_norm(alt) in a for alt in g)]
    return (not missing), missing


# ---------------------------------------------------------------- retrieval-only
def run_retrieval_only(questions, out_dir: Path):
    from generation import retrieve

    rows = []
    for q in questions:
        if q["category"] == "meta":
            continue
        chunks = retrieve(q["question"], k=10)
        srcs = [src(c["source"]) for c in chunks]
        exp = {src(s) for s in q["expected_sources"]}
        first = next((i + 1 for i, s in enumerate(srcs) if s in exp), None)
        rows.append({
            "id": q["id"], "category": q["category"],
            "top1_score": round(chunks[0]["score"], 4),
            "first_hit_rank": first,
            "hit@1": first is not None and first <= 1,
            "hit@4": first is not None and first <= 4,
            "hit@10": first is not None and first <= 10,
            "rr": (1 / first) if first else 0.0,
            "top_sources": srcs[:4],
        })

    ans = [r for r in rows if r["category"] != "unanswerable"]
    una = [r for r in rows if r["category"] == "unanswerable"]
    lines = [f"# Retrieval-only eval ({len(ans)} answerable questions)", ""]
    for k in ("hit@1", "hit@4", "hit@10"):
        lines.append(f"- **{k}**: {sum(r[k] for r in ans)}/{len(ans)} = {sum(r[k] for r in ans)/len(ans):.0%}")
    lines.append(f"- **MRR@10**: {statistics.mean(r['rr'] for r in ans):.3f}")
    lines += ["", "## Top-1 cosine score: answerable vs unanswerable",
              f"- answerable:   min {min(r['top1_score'] for r in ans):.3f} / median {statistics.median(r['top1_score'] for r in ans):.3f} / max {max(r['top1_score'] for r in ans):.3f}"]
    if una:
        lines.append(f"- unanswerable: min {min(r['top1_score'] for r in una):.3f} / median {statistics.median(r['top1_score'] for r in una):.3f} / max {max(r['top1_score'] for r in una):.3f}")
    lines += ["", "## Misses at k=4", ""]
    for r in ans:
        if not r["hit@4"]:
            lines.append(f"- `{r['id']}` first hit rank={r['first_hit_rank']} top-4: {r['top_sources']}")
    summary = "\n".join(lines)
    (out_dir / "retrieval.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    (out_dir / "retrieval_summary.md").write_text(summary + "\n", encoding="utf-8")
    print(summary)


# ---------------------------------------------------------------- retrieval sweep
def run_sweep(questions, out_dir: Path, modes=("dense", "hybrid", "rerank"), ks=(4, 6, 8)):
    """No LLM. For each (mode, k): paper hit, facts-in-retrieved-text coverage, latency.
    Facts-in-context is the ceiling for answer accuracy: the model can't cite what it
    wasn't given."""
    from generation import retrieve

    qs = [q for q in questions if q["category"] not in ("meta", "unanswerable")]
    rows, lines = [], ["# Retrieval sweep", "",
                       f"{len(qs)} answerable questions. *facts* = every must_contain group present in the retrieved text.", "",
                       "| mode | k | paper hit | facts in context | ms/query | facts missing |", "|---|---|---|---|---|---|"]
    for mode in modes:
        retrieve(qs[0]["question"], k=max(ks), mode=mode)  # warm up (index build / model load)
        for k in ks:
            hit = fact = 0
            missing = []
            t0 = time.perf_counter()
            for q in qs:
                chunks = retrieve(q["question"], k=k, mode=mode)
                exp = {src(s) for s in q["expected_sources"]}
                hit += bool(exp & {src(c["source"]) for c in chunks})
                ok = facts_ok("\n".join(c["content"] for c in chunks), q["must_contain"])[0]
                fact += ok
                if not ok:
                    missing.append(q["id"])
            ms = (time.perf_counter() - t0) / len(qs) * 1000
            rows.append({"mode": mode, "k": k, "paper_hit": hit, "facts": fact, "ms": round(ms, 1), "missing": missing})
            lines.append(f"| {mode} | {k} | {hit}/{len(qs)} | **{fact}/{len(qs)}** | {ms:.0f} | {' '.join(missing)} |")
    summary = "\n".join(lines)
    (out_dir / "sweep.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    (out_dir / "sweep_summary.md").write_text(summary + "\n", encoding="utf-8")
    print(summary)


# ---------------------------------------------------------------- full graph
def context_has_facts(q) -> bool | None:
    """Were the must_contain facts actually in the 4 retrieved chunks? Re-runs retrieval
    (deterministic) with full chunk text. Splits 'model missed it' from 'right paper,
    wrong chunk'."""
    if not q.get("must_contain") or q["category"] in ("unanswerable", "meta"):
        return None
    from generation import retrieve
    ctx = "\n".join(c["content"] for c in retrieve(q["question"]))  # same k/mode as ask()
    return facts_ok(ctx, q["must_contain"])[0]


def score(q, result):
    cat = q["category"]
    answer = result.get("answer") or ""
    exp = {src(s) for s in q.get("expected_sources", [])}
    retrieved = [src(c["source"]) for c in result.get("chunks", [])]
    cited = [src(s["source"]) for s in result.get("sources", [])]
    ok_facts, missing = facts_ok(answer, q.get("must_contain", []))
    refused = is_refusal(answer) or answer.startswith("<crash")
    # answered (not a refusal) but cited nothing: schema allows it, grounding says it shouldn't
    uncited = cat != "meta" and not refused and not cited
    route_ok = result.get("route") == q.get("expected_route", "retrieve")

    if cat == "meta":
        correct = route_ok
    elif cat == "unanswerable":
        correct = refused
    else:
        correct = ok_facts and not refused

    return {
        "id": q["id"], "category": cat, "question": q["question"],
        "route": result.get("route"), "route_ok": route_ok,
        "retrieval_hit": bool(exp & set(retrieved)) if exp else None,
        "cited_expected": bool(exp & set(cited)) if exp else None,
        "facts_ok": ok_facts if q.get("must_contain") else None,
        "missing_facts": missing,
        "context_has_facts": context_has_facts(q),
        "refused": refused,
        "uncited": uncited,
        "crashed": answer.startswith("<crash"),
        "correct": correct,
        "retry_count": result.get("retry_count", 0),
        "fell_back": bool(result.get("validation_error")),
        "secs": result.get("_secs"),
        "answer": answer,
        "cited_sources": cited,
        "retrieved_sources": retrieved,
        "log_id": result.get("log_id"),
    }


def _rate(rows, key):
    vals = [r[key] for r in rows if r[key] is not None]
    return (sum(vals), len(vals)) if vals else (0, 0)


def _fmt(n, d):
    return f"{n}/{d} ({n/d:.0%})" if d else "n/a"


def summarize(rows, run_name):
    lines = [f"# Eval run `{run_name}`", "", f"{len(rows)} questions", ""]
    lines += ["| metric | value |", "|---|---|"]
    for label, key, subset in [
        ("**Overall correct**", "correct", rows),
        ("Route correct", "route_ok", rows),
        ("Retrieval hit@4 (answerable)", "retrieval_hit", [r for r in rows if r["category"] not in ("unanswerable", "meta")]),
        ("Cited an expected paper", "cited_expected", [r for r in rows if r["category"] not in ("unanswerable", "meta")]),
        ("Key facts present", "facts_ok", rows),
    ]:
        lines.append(f"| {label} | {_fmt(*_rate(subset, key))} |")
    answerable = [r for r in rows if r["category"] not in ("unanswerable", "meta")]
    una = [r for r in rows if r["category"] == "unanswerable"]
    lines.append(f"| False refusals (answerable) | {_fmt(sum(r['refused'] for r in answerable), len(answerable))} |")
    lines.append(f"| Correct refusals (unanswerable) | {_fmt(sum(r['refused'] for r in una), len(una))} |")
    lines.append(f"| Answered but cited nothing | {_fmt(sum(r.get('uncited', False) for r in answerable), len(answerable))} |")
    lines.append(f"| Facts were in retrieved context | {_fmt(*_rate(answerable, 'context_has_facts'))} |")
    lines.append(f"| Crashes | {_fmt(sum(r.get('crashed', False) for r in rows), len(rows))} |")
    lines.append(f"| Questions needing a retry | {_fmt(sum(r['retry_count'] > 0 for r in rows), len(rows))} |")
    lines.append(f"| Fallbacks | {_fmt(sum(r['fell_back'] for r in rows), len(rows))} |")
    secs = [r["secs"] for r in rows if r["secs"] is not None]
    if secs:
        lines.append(f"| Latency median / max | {statistics.median(secs):.1f}s / {max(secs):.1f}s |")

    lines += ["", "## By category", "", "| category | correct |", "|---|---|"]
    by = defaultdict(list)
    for r in rows:
        by[r["category"]].append(r)
    for cat, rs in sorted(by.items()):
        lines.append(f"| {cat} | {_fmt(sum(r['correct'] for r in rs), len(rs))} |")

    lines += ["", "## Failures (read these before trusting the numbers)", ""]
    for r in rows:
        if r["correct"]:
            continue
        diag = []
        if r.get("crashed"):
            diag.append("CRASH")
        if r["retrieval_hit"] is False:
            diag.append("RETRIEVAL MISS (paper)")
        elif r.get("context_has_facts") is False:
            diag.append("right paper, fact not in retrieved chunks")
        elif r.get("context_has_facts"):
            diag.append("FACT WAS IN CONTEXT -> generation miss")
        if r.get("uncited"):
            diag.append("uncited")
        if r["refused"] and r["category"] != "unanswerable":
            diag.append("false refusal")
        if r["missing_facts"]:
            diag.append(f"missing {r['missing_facts']}")
        if r["category"] == "unanswerable":
            diag.append("answered instead of refusing")
        lines.append(f"### `{r['id']}` ({r['category']}) {'; '.join(diag)}")
        lines.append(f"**Q:** {r['question']}  ")
        lines.append(f"**A:** {r['answer'][:700]}  ")
        lines.append(f"**Cited:** {r['cited_sources']}  ")
        lines.append(f"**Retrieved:** {r['retrieved_sources']}")
        lines.append("")
    return "\n".join(lines)


def run_full(questions, out_dir: Path, run_name: str):
    from orchestration import ask

    log_path = out_dir / "queries.jsonl"
    rows = []
    for i, q in enumerate(questions, 1):
        t0 = time.perf_counter()
        try:
            result = ask(q["question"], log_path=log_path, tags={"eval_run": run_name, "eval_id": q["id"]})
        except Exception as e:
            result = {"answer": f"<crash: {type(e).__name__}: {e}>", "route": None, "chunks": [], "sources": []}
        result["_secs"] = round(time.perf_counter() - t0, 2)
        row = score(q, result)
        rows.append(row)
        with (out_dir / "scores.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"[{i}/{len(questions)}] {q['id']:<4} {'OK ' if row['correct'] else 'BAD'} "
              f"route={row['route']} retries={row['retry_count']} {row['secs']}s", flush=True)

    summary = summarize(rows, run_name)
    (out_dir / "summary.md").write_text(summary + "\n", encoding="utf-8")
    print("\n" + summary)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--questions", default=str(QUESTIONS_PATH))
    ap.add_argument("--ids", nargs="*")
    ap.add_argument("--retrieval-only", action="store_true")
    ap.add_argument("--sweep", action="store_true", help="compare retrieval modes x k (no LLM)")
    ap.add_argument("--name", help="run name (default: timestamp)")
    ap.add_argument("--rescore", metavar="RUN", help="re-score an existing run's answers (no LLM calls)")
    ap.add_argument("--mode", choices=["dense", "hybrid", "rerank"], help="override generation.RETRIEVAL_MODE")
    ap.add_argument("--k", type=int, help="override generation.RETRIEVAL_K")
    ap.add_argument("--prompt", help="override orchestration.PROMPT_VERSION (e.g. v1, v2)")
    ap.add_argument("--temperature", type=float, help="override orchestration.GEN_TEMPERATURE")
    ap.add_argument("--seed", type=int, help="override orchestration.GEN_SEED")
    ap.add_argument("--glossary", action="store_true", help="turn on orchestration.GLOSSARY_NOTES")
    args = ap.parse_args()

    import generation
    import orchestration
    if args.mode:
        generation.RETRIEVAL_MODE = args.mode
    if args.k:
        generation.RETRIEVAL_K = args.k
    if args.prompt:
        assert args.prompt in orchestration.GEN_SYSTEM_PROMPTS, args.prompt
        orchestration.PROMPT_VERSION = args.prompt
    if args.temperature is not None:
        orchestration.GEN_TEMPERATURE = args.temperature
    if args.seed is not None:
        orchestration.GEN_SEED = args.seed
    if args.glossary:
        orchestration.GLOSSARY_NOTES = True
    print(f"retrieval: mode={generation.RETRIEVAL_MODE} k={generation.RETRIEVAL_K} prompt={orchestration.PROMPT_VERSION} "
          f"temperature={orchestration.GEN_TEMPERATURE} seed={orchestration.GEN_SEED} glossary={orchestration.GLOSSARY_NOTES}")

    questions = load_questions(args.questions, args.ids)

    if args.rescore:
        out_dir = RESULTS_DIR / args.rescore
        by_id = {q["id"]: q for q in questions}
        old = [json.loads(l) for l in (out_dir / "scores.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        rows = []
        for o in old:
            result = {
                "answer": o["answer"], "route": o["route"], "retry_count": o["retry_count"],
                "validation_error": "x" if o["fell_back"] else None, "_secs": o["secs"],
                "chunks": [{"source": s} for s in o["retrieved_sources"]],
                "sources": [{"source": s} for s in o["cited_sources"]], "log_id": o.get("log_id"),
            }
            rows.append(score(by_id[o["id"]], result))
        (out_dir / "scores.rescored.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
        summary = summarize(rows, args.rescore + " (rescored)")
        (out_dir / "summary.rescored.md").write_text(summary + "\n", encoding="utf-8")
        print(summary)
        return
    run_name = args.name or datetime.now().strftime("%Y%m%d-%H%M%S")
    if args.retrieval_only:
        run_name += "-retrieval"
    if args.sweep:
        out_dir = RESULTS_DIR / (run_name + "-sweep")
        out_dir.mkdir(parents=True, exist_ok=True)
        run_sweep(questions, out_dir)
        return
    out_dir = RESULTS_DIR / run_name
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"{len(questions)} questions -> {out_dir}")

    if args.retrieval_only:
        run_retrieval_only(questions, out_dir)
    else:
        run_full(questions, out_dir, run_name)


if __name__ == "__main__":
    main()

"""Context budget guard tests (fit_context in orchestration.py).

Pure logic, no LLM or vector store: synthetic chunks of known size.
Run:  .venv/bin/python scripts/test_context_budget.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import orchestration as o  # noqa: E402

Q = "What is the core loss of 6.5% Si steel?"


def _chunks(sizes):
    return [{"source": f"paper{i}.pdf", "section": "Results", "content": "x" * n} for i, n in enumerate(sizes)]


def _est(chunks):
    return o.estimate_tokens(o.GEN_SYSTEM_PROMPTS[o.PROMPT_VERSION]) + o.estimate_tokens(o._user_prompt(Q, chunks))


def test_budget_leaves_room_for_answer_and_retry():
    assert o.PROMPT_BUDGET_TOKENS + o.ANSWER_MAX_TOKENS + o.RETRY_NOTE_TOKENS == o.NUM_CTX


def test_typical_prompt_untouched():
    chunks = _chunks([1700] * 8)  # median chunk size, ~4k tokens total
    kept, info = o.fit_context(Q, chunks)
    assert kept == chunks
    assert info["dropped"] == 0 and not info["truncated_top"]


def test_oversized_drops_lowest_ranked_first():
    chunks = _chunks([2000, 2000, 2000, 8500, 8500, 8500, 2000, 2000])  # ~10k tokens
    kept, info = o.fit_context(Q, chunks)
    assert info["dropped"] > 0
    assert kept == chunks[: len(kept)], "must keep a prefix of the ranking"
    assert _est(kept) <= o.PROMPT_BUDGET_TOKENS
    assert _est(chunks[: len(kept) + 1]) > o.PROMPT_BUDGET_TOKENS, "dropped more than needed"


def test_single_huge_chunk_is_truncated_not_dropped():
    chunks = _chunks([40000, 2000])
    kept, info = o.fit_context(Q, chunks)
    assert len(kept) == 1 and info["truncated_top"]
    assert kept[0]["source"] == "paper0.pdf"
    assert _est(kept) <= o.PROMPT_BUDGET_TOKENS
    assert len(chunks[0]["content"]) == 40000, "input chunk must not be mutated"


def test_estimate_is_conservative_for_measured_prompts():
    # (chars, real prompt_eval_count) measured from Ollama on eval prompts, 2026-11-26
    for chars, real in [(20394, 5682), (22552, 6012), (28348, 6602), (12356, 2748)]:
        assert o.estimate_tokens("x" * chars) >= real, (chars, real)


def test_largest_real_prompt_still_fits():
    # largest eval prompt measured 6,602 real tokens; it must not overflow NUM_CTX
    assert 6602 + o.ANSWER_MAX_TOKENS + o.RETRY_NOTE_TOKENS <= o.NUM_CTX


if __name__ == "__main__":
    tests = [v for k, v in dict(globals()).items() if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except Exception as e:
            failed += 1
            print(f"FAIL  {t.__name__}: {type(e).__name__}: {e}")
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)

"""Forced-failure tests for the Phase 4 retry edge (Phase 8).

The live checkpoint never triggered a retry, so the validate -> retry -> generate loop and
the fallback node were only checked in isolation. These tests stub out ollama.chat with
scripted responses so each path fires deterministically, end-to-end through the real
compiled graph (real retrieval, real validate/fallback nodes, real query logging).

Run:  .venv/bin/python scripts/test_retry_edge.py
(also pytest-compatible if pytest is ever installed)
"""
import json
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

import orchestration  # noqa: E402
import query_log  # noqa: E402

QUESTION = "What causes core loss in non-oriented electrical steel?"


def _fake_chat_factory(generate_responses: list[str]):
    """Route calls (no `format=`) always answer RETRIEVE; generate calls (with `format=`)
    pop the next scripted response. Records the prompts generate saw."""
    script = list(generate_responses)
    seen_prompts: list[str] = []

    def fake_chat(*args, **kwargs):
        if "format" not in kwargs:
            return {"message": {"content": "RETRIEVE"}}
        seen_prompts.append(kwargs["messages"][-1]["content"])
        if not script:
            raise AssertionError("generate called more times than scripted")
        return {"message": {"content": script.pop(0)}}

    return fake_chat, seen_prompts, script


def _run(generate_responses):
    fake_chat, seen_prompts, remaining = _fake_chat_factory(generate_responses)
    with tempfile.TemporaryDirectory() as d:
        log_path = Path(d) / "q.jsonl"
        with patch.object(orchestration.ollama, "chat", fake_chat):
            result = orchestration.ask(QUESTION, log_path=log_path, tags={"test": True})
        records = query_log.read_log(log_path)
    assert len(records) == 1, f"expected 1 log record, got {len(records)}"
    return result, records[0], seen_prompts, remaining


VALID = json.dumps({"answer": "Hysteresis and eddy current losses [1].", "sources": [1]})
BAD_CITATION = json.dumps({"answer": "Something [9].", "sources": [9]})
EMPTY_ANSWER = json.dumps({"answer": "   ", "sources": []})
NOT_JSON = "Sure! Here is the answer: core loss comes from..."


def test_valid_first_try():
    result, rec, prompts, _ = _run([VALID])
    assert result["retry_count"] == 0
    assert result["validation_error"] is None
    assert result["sources"][0]["n"] == 1
    assert len(rec["attempts"]) == 1 and rec["attempts"][0]["valid"]
    assert rec["fell_back"] is False
    assert len(prompts) == 1


def test_bad_citation_then_recovers():
    result, rec, prompts, _ = _run([BAD_CITATION, VALID])
    assert result["retry_count"] == 1, result["retry_count"]
    assert result["validation_error"] is None
    assert result["answer"].startswith("Hysteresis")
    # retry prompt must carry the validation error back to the model
    assert "previous attempt was invalid" in prompts[1]
    assert "[9]" in prompts[1]
    assert [a["valid"] for a in rec["attempts"]] == [False, True]
    assert rec["fell_back"] is False
    nodes = [t["node"] for t in rec["node_timings"]]
    assert nodes == ["route", "retrieve", "generate", "validate", "generate", "validate"], nodes


def test_not_json_then_recovers():
    result, rec, _, _ = _run([NOT_JSON, VALID])
    assert result["retry_count"] == 1
    assert "could not parse" in rec["attempts"][0]["error"]
    assert rec["attempts"][1]["valid"]


def test_persistent_failure_falls_back():
    # MAX_RETRIES = 1  ->  exactly 2 generate attempts, then fallback (bounded, no loop)
    result, rec, prompts, remaining = _run([EMPTY_ANSWER, BAD_CITATION, VALID])
    assert len(prompts) == 2, f"expected 2 generate calls, got {len(prompts)}"
    assert remaining == [VALID], "fallback should stop before a 3rd generate call"
    assert result["sources"] == []
    assert "could not produce a reliably grounded answer" in result["answer"]
    assert rec["fell_back"] is True
    assert [a["valid"] for a in rec["attempts"]] == [False, False]
    assert rec["node_timings"][-1]["node"] == "fallback"


UNCITED = json.dumps({"answer": "Core loss comes from hysteresis and eddy currents.", "sources": []})
INLINE_ONLY = json.dumps({"answer": "Finest at 40% reduction [3], homogeneous [2].", "sources": []})
HONEST_REFUSAL = json.dumps({"answer": "The provided excerpts do not contain this information.", "sources": []})


def test_uncited_answer_is_retried():
    result, rec, prompts, _ = _run([UNCITED, VALID])
    assert result["retry_count"] == 1
    assert "'sources' is empty" in rec["attempts"][0]["error"]
    assert "'sources' is empty" in prompts[1]
    assert result["sources"][0]["n"] == 1


def test_inline_citations_recover_sources_without_retry():
    result, rec, prompts, _ = _run([INLINE_ONLY])
    assert result["retry_count"] == 0 and len(prompts) == 1
    assert [s["n"] for s in result["sources"]] == [2, 3]


def test_honest_refusal_with_no_sources_is_accepted():
    result, rec, prompts, _ = _run([HONEST_REFUSAL])
    assert result["retry_count"] == 0 and len(prompts) == 1
    assert result["sources"] == []
    assert result["validation_error"] is None


def test_sampling_options_passed_only_when_set():
    seen = []

    def fake_chat(*args, **kwargs):
        if "format" not in kwargs:
            return {"message": {"content": "RETRIEVE"}}
        seen.append(kwargs["options"])
        return {"message": {"content": VALID}}

    for temp, seed in [(None, None), (0.3, 42)]:
        with patch.object(orchestration, "GEN_TEMPERATURE", temp), patch.object(orchestration, "GEN_SEED", seed), \
             patch.object(orchestration.ollama, "chat", fake_chat), tempfile.TemporaryDirectory() as d:
            orchestration.ask(QUESTION, log_path=Path(d) / "q.jsonl")
    assert "temperature" not in seen[0] and "seed" not in seen[0]
    assert seen[1]["temperature"] == 0.3 and seen[1]["seed"] == 42
    assert all(o["num_ctx"] == orchestration.NUM_CTX for o in seen)  # no model reloads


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

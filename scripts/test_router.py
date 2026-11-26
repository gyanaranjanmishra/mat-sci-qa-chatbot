"""Router regression tests (Phase 8b).

The route node's LLM call is stubbed, so these check the deterministic guard around it:
META is only honoured when the question is about the corpus; otherwise -> RETRIEVE.
Includes the two real misroutes from the eval runs as regression cases.

Run:  .venv/bin/python scripts/test_router.py
"""
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

import orchestration  # noqa: E402


def _route(question: str, llm_says: str) -> dict:
    def fake_chat(*args, **kwargs):
        assert kwargs["options"]["temperature"] == 0
        assert kwargs["options"]["num_ctx"] == orchestration.NUM_CTX  # no model reloads
        return {"message": {"content": llm_says}}

    with patch.object(orchestration.ollama, "chat", fake_chat):
        return orchestration.route_node({"question": question})


# (question, what the LLM says, expected final route)
CASES = [
    # real misroutes seen in eval runs: LLM said META on a technical question
    ("How much fuel does a car save by switching from a pump-driven steering assist to a motor-driven one?", "META", "retrieve"),
    ("Which two orientation components dominate austenite after it has been worked at high temperature?", "META", "retrieve"),
    # genuine corpus questions keep META
    ("Which papers are in your knowledge base?", "META", "meta"),
    ("List the topics covered by the indexed documents.", "META", "meta"),
    ("What can you answer questions about?", "META", "meta"),
    ("How many PDFs have you got?", "META", "meta"),
    # mentions papers but is technical: guard never forces META, LLM's RETRIEVE stands
    ("Which papers discuss Goss texture in strip-cast steel?", "RETRIEVE", "retrieve"),
    # label parsing: substring "META" inside another word must not count
    ("What is the metallurgy of 6.5% Si steel?", "METALLURGY", "retrieve"),
    ("What topics are covered?", " meta\n", "meta"),
    ("What causes core loss?", "RETRIEVE", "retrieve"),
]


def test_cases():
    failures = []
    for q, llm, expected in CASES:
        got = _route(q, llm)
        if got["route"] != expected:
            failures.append(f"{q!r}: llm={llm!r} expected {expected}, got {got['route']}")
    assert not failures, "\n".join(failures)


def test_override_is_recorded():
    got = _route(CASES[0][0], "META")
    assert got == {"route": "retrieve", "route_llm": "meta"}, got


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
    print(f"\n{len(tests) - failed}/{len(tests)} passed  ({len(CASES)} routing cases)")
    sys.exit(1 if failed else 0)

"""Detects 'the excerpts don't contain this' answers. Shared by validation (orchestration.py)
and scoring (run_eval.py) so both agree on what counts as a refusal."""
import re

# A refusal must be *about the context* ("the excerpts do not contain ..."), not any
# negation: v1 of this pattern matched "unable to be cold-rolled" in a correct answer.
_CTX = r"(excerpts?|context|provided|texts?|documents?|sources?|passages?|papers?)"
REFUSAL_RE = re.compile(
    _CTX + r"[^.]{0,80}?(do(es)?\s+not|don't|doesn't|did\s+not|never)\s+"
    r"(contain|provide|include|mention|specify|address|discuss|cover|give|state|report|explicitly)"
    r"|none\s+of\s+the\s+" + _CTX + r"[^.]{0,40}?(contain|provide|include|mention|specify|address|discuss|cover|give|state)"
    r"|\b(they|it)\s+(do(es)?\s+not|don't|doesn't)\s+(contain|provide|include|mention)"
    r"|not\s+(contain|include)\s+enough"
    r"|(not\s+enough|insufficient|no\s+(relevant\s+|specific\s+)?)\s*(information|details|data)"
    r"|cannot\s+(be\s+)?(answered|determined)\s+from",
    re.IGNORECASE,
)


def is_refusal(answer: str) -> bool:
    return bool(REFUSAL_RE.search(answer or ""))

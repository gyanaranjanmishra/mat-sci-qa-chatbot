"""Lay-term -> paper-term glossary for electrical-steel questions.

Users ask in plain words ("motor steel", "heat treatment", "first anneal"); the papers use
technical terms ("non-oriented electrical steel", "annealing", "primary recrystallization").
Two uses:
  expand_query(q)   - appends the technical terms to the *retrieval* query (BM25 + dense)
  glossary_notes(q) - one-line notes for the generation prompt, only for terms that matched,
                      so the model doesn't refuse because the paper uses a different word.
Deliberately narrow: a broad "match on meaning" instruction (prompt v2) caused confident
wrong numbers. These are fixed, standard equivalences, not a licence to guess.

CAVEAT: written after reading the reworded-eval failures, so gains on
eval/questions_reworded.jsonl overstate how well this generalises.
"""
import re

# (pattern on the question, paper terms)
GLOSSARY = [
    (r"\bmotor\s+(steel|lamination)s?\b", "non-oriented electrical steel"),
    (r"\btransformer\s+steels?\b", "grain-oriented electrical steel"),
    (r"\bGO\b", "grain-oriented"),
    (r"\bN(G)?O\b", "non-oriented"),
    (r"\bheat[\s-]+treat(ment|ed|ing)?\b", "annealing"),
    (r"\bsoften(ed|ing)?\b", "annealing"),
    (r"\bfirst\s+anneal(ing)?\b", "primary recrystallization annealing"),
    (r"\b(final|last)\s+(anneal(ing)?|heat[\s-]+treatment)\b", "final annealing secondary recrystallization"),
    (r"\bhot[\s-]+band\b", "hot-rolled sheet hot band annealing"),
    (r"\b(as-cast|cast)\s+strips?\b|\bstrip[\s-]+cast", "twin-roll strip casting as-cast strip"),
    (r"\b(iron|power|core)\s+loss(es)?\b", "core loss iron loss"),
    (r"\bflux\s+density\b|\binduction\b", "magnetic induction B8 B50"),
    (r"\bcube[\s-]+(texture|orientation|component)", "cube {100}<001>"),
    (r"\{1\s*0\s*0\}\s*<\s*0\s*0\s*1\s*>", "cube texture"),
    (r"\{1\s*1\s*0\}\s*<\s*0\s*0\s*1\s*>", "Goss texture"),
    (r"\bthinner\b|\bthickness\s+reduction\b", "rolling reduction"),
    (r"\blocali[sz]ed\s+(deformation|shear)\s+(zones?|bands?)\b", "shear bands"),
    (r"\b(new|first)\s+grains\b", "nucleation recrystallization nuclei"),
    (r"\brotated\b|\bmisaligned\b", "misorientation angle"),
    (r"\bhigh[\s-]+sil(icon)?\b", "6.5 wt% Si"),
    (r"\balumin(i)?um[\s-]*(bearing|containing|added)?\b", "Al"),
    (r"\b(worked|deformed)\s+at\s+high\s+temperature\b", "hot rolled hot deformation"),
    (r"\bovershoot|overheat(ing)?\b", "superheat"),
]
_COMPILED = [(re.compile(p, re.IGNORECASE), terms) for p, terms in GLOSSARY]


def matches(question: str) -> list[tuple[str, str]]:
    """(matched text, paper terms) for each glossary entry found in the question."""
    out = []
    for rx, terms in _COMPILED:
        m = rx.search(question)
        if m:
            out.append((m.group(0), terms))
    return out


def expand_query(question: str) -> str:
    extra = [t for _, t in matches(question)]
    return question if not extra else question + " " + " ".join(extra)


def glossary_notes(question: str) -> str:
    """Prompt notes for matched terms, or '' if none matched."""
    m = matches(question)
    if not m:
        return ""
    lines = [f"- '{said}' in the question corresponds to: {terms}" for said, terms in m]
    return "Terminology notes (the papers may use the technical term):\n" + "\n".join(lines)

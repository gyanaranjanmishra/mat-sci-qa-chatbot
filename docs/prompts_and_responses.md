# Prompts and responses — how the pipeline actually works

Every example on this page is a **real, unedited transcript** from this project's own
notebooks and scripts (`scripts/orchestration.py`, `scripts/generation.py`) — nothing here
is written for illustration. All generation runs on local Ollama (`qwen3.5:9b`), no cloud
LLM calls anywhere.

The pipeline is a LangGraph state machine:

```
START -> route -> ┬─ (META)     -> meta      -> END
                   └─ (RETRIEVE) -> retrieve -> generate -> validate -> ┬─ (ok)      -> END
                                                                         ├─ (retry)   -> generate
                                                                         └─ (fail)    -> fallback -> END
```

---

## 1. Route node — deciding RETRIEVE vs META

Every question first goes through a cheap, thinking-disabled classification call
(`num_ctx=1024`, `think=False` — this only needs to output one word, so there's no reason
to pay for a slow reasoning pass).

**System prompt:**
> Classify the user's question as either RETRIEVE (a specific technical question about electrical steel research that needs looking up in papers) or META (a question about the corpus itself, e.g. what topics or papers are covered). Respond with exactly one word: RETRIEVE or META.

| User message | Model output |
|---|---|
| `What causes core loss in non-oriented electrical steel?` | `RETRIEVE` |
| `What papers/topics are covered in this corpus?` | `META` |

---

## 2. META path — no LLM call for generation at all

If routed to META, the graph skips retrieval and generation entirely and answers directly
from the ChromaDB index's own metadata (`collection.get(include=["metadatas"])`) — a plain
Python set-union over 1,282 chunk records, not a model call.

**Question:** `What papers/topics are covered in this corpus?`

**Response (truncated to 6 of 50):**
```
This corpus covers the following papers:
- 328344920_Nanograin_Formation_within_Shear_Bands_in_Cold-Rolled_Titanium.pdf
- 6.5Si review.pdf
- 6.5Si-workability.pdf
- Advances in the production of high-silicon electrical.pdf
- Characterization of microstructure, texture and.pdf
- Contribution of shear banding to origin of Goss texture in silicon iron.pdf
... (44 more)
```

---

## 3. RETRIEVE path — full worked example

**Question:** `What causes core loss in non-oriented electrical steel?`

### Step 1 — retrieve top-4 chunks (cosine similarity, `all-MiniLM-L6-v2`, 384-dim)

| # | score | source | section |
|---|---|---|---|
| 1 | 0.624 | Recent development of non-oriented electrical steel sheets.pdf | H. SHIMANAKA, Y. ITO, K. MATSUMURA and B. FUKUDA |
| 2 | 0.607 | 6.5Si-workability.pdf | 3.2 Magnetic properties of magnetic gradient high Si steel sheet |
| 3 | 0.606 | 6.5Si-workability.pdf | 3.2 Magnetic properties of magnetic gradient high Si steel sheet |
| 4 | 0.560 | Recent_developments_of_non-oriented_electrical_steel_sheets.pdf | *(n/a — recovered via the raw-text fallback, see §5)* |

### Step 2 — generation prompt sent to the model

**System prompt:**
> You are a materials science research assistant. Answer the question using ONLY the numbered context excerpts provided. 'sources' must list only the excerpt numbers you actually relied on. If the excerpts don't contain enough information to answer, say so explicitly in 'answer' and return an empty sources list.

**User prompt** (excerpts abbreviated here; the real prompt sends full chunk text, ~2100 tokens):
```
Context:
[1] (source: Recent development of non-oriented electrical steel sheets.pdf, section: H. SHIMANAKA, Y. ITO, K. MATSUMURA and B. FUKUDA)
The magnetic properties required of non-oriented electrical steel sheets are discussed
from the viewpoint of reducing core losses in generators and motors...

[2] (source: 6.5Si-workability.pdf, section: 3.2 Magnetic properties of magnetic gradient high Si steel sheet)
In order to clarify the mechanism of low core losses of magnetic gradient high Si steel
sheet, the core losses were separated into hysteresis losses and eddy-current losses...

[3] (source: 6.5Si-workability.pdf, section: 3.2 Magnetic properties of magnetic gradient high Si steel sheet)
Table 4 Comparison of core losses
|Materials|Core loss/(W/kg)|...

[4] (source: Recent_developments_of_non-oriented_electrical_steel_sheets.pdf, section: n/a)
...When Si content in steel is changed, crystalline anisotropy constant K1, electrical
resistivity, and saturation induction change... Hysteresis loss Wh decreases with
increasing Si content. Eddy current loss We... also decreases with increasing Si content...
When the grain diameter d increases, the hysteresis loss Wh decreases in proportion to
1/d and the eddy current loss We increases in proportion to d...

Question: What causes core loss in non-oriented electrical steel?
```

### Step 3 — model's raw structured output (`format=<Pydantic JSON schema>`, `think=False`)

```json
{
  "answer": "According to the provided context, hysteresis losses (W_h) and eddy-current losses (W_e) constitute the separation of core losses [2]. The text indicates that hysteresis loss is roughly proportional to domain wall energy [4], while eddy current loss is inversely proportional to electrical resistivity (rho) [4] and also increases with grain diameter (domain wall spacing) [4].",
  "sources": [2, 4]
}
```

### Step 4 — validate node

Parses cleanly as `{answer: str, sources: list[int]}`, `answer` non-empty, both cited
numbers (2, 4) fall within the retrieved range 1–4 → **valid, no retry needed.**

---

## 4. Failure case and fix — what happens when retrieval hands the model junk

Not every retrieval is this clean. This transcript is the one that actually broke during
development, kept exactly as it happened (see `todo.md` Phase 3/4 for the full writeup).

**Question:** `What texture forms during grain growth in electrical steel?`

Top-4 retrieval for this question came back mostly noise:

| # | content |
|---|---|
| 1 | *just a keyword list*: "grain-oriented electrical steel; secondary recrystallization; primary recrystallization; texture; grain growth; inhibitor" |
| 2 | *a raw bibliography*: "...[68] Hayakawa Y. A mechanism of the secondary recrystallization... [69] Hayakawa Y, Omura T..." |
| 3 | an abstract table (contains the real answer, buried) |
| 4 | a generic Introduction paragraph |

**What happened (Phase 3, free-text prompting, thinking enabled):** the model returned a
**completely empty string.** Diagnostic replay showed why — `thinking` ran to 23,088
characters (5,675 tokens) against a `num_ctx` of 8192, and `done_reason` came back
`'length'`: the model exhausted the whole context budget reasoning about a confusing,
low-signal context and never got to write anything to `content`.

**Phase 4 made it worse before making it better:** adding `format=<json schema>` for
structured output caused the *same* exhaustion on nearly every call, even for a trivial
`"What is 2+2?"` sanity check, with `think="low"` still not enough to prevent it:

```
content: ''
thinking len: 17042
eval_count: 4049  done_reason: length
```

**The fix:** `think=False` (not `"low"` — fully disabled) specifically for the
schema-constrained generate call. Same trivial question, same schema, only `think` changed:

```
content: '{\n  "answer": "4",\n  "sources": []\n}'
thinking: None
done_reason: stop
time: 2.5s
```

Re-run three times on the original failing question with the fix in place — all three
produced real, correctly-grounded answers referencing excerpt [3]'s actual content
(coarse- vs fine-grained g-fibre/Goss texture comparison), e.g.:

> "According to the provided excerpts regarding nonoriented electrical steels containing
> 2% Si, during the recrystallization stage new grains formed in coarse-grained specimens
> exhibit stronger Goss but weaker g-fibre texture than those in fine-grained specimens
> [3]. During the subsequent grain growth..."

This is also what the bounded retry edge (`MAX_RETRIES = 1` in `orchestration.py`) exists
to catch generically — if a first attempt does come back invalid, the graph re-prompts
once with the validation error appended, then falls back to a graceful failure message
rather than looping forever.

---

## 5. One more real bug, for context: the paper that returned zero chunks

Not a generation issue — an extraction one, found during the full 50-PDF indexing run.
`Recent_developments_of_non-oriented_electrical_steel_sheets.pdf` (a two-column IEEE
Xplore PDF) produced **0 extracted characters** from `pymupdf4llm`'s layout-aware
extraction, even though raw `fitz` text extraction confirmed real content was present
(4,500+ characters per page). Root cause: the layout model classified every region on
the page as header/footer, and `header=False, footer=False` silently dropped all of it.

Fix in `scripts/one_pdf_parsing.py`: if layout-based markdown comes back under 200
characters, fall back to raw per-page `fitz` text (no heading/table structure, but the
content survives). That's the same paper cited as excerpt [4] in §3 above — it went from
contributing 0 chunks to the index to correctly answering a real question.

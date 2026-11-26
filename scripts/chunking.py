import re

# Word-count is a rough proxy for tokens (~0.75 words/token for English text).
# Revisit with the real embedding tokenizer once Phase 2 picks a model.
TARGET_WORDS = 375   # ~500 tokens
OVERLAP_WORDS = 60    # carried into the next chunk for context continuity

LABEL_RE = re.compile(r"^(table|fig\.?|figure)\s*\d+", re.IGNORECASE)


def parse_blocks(markdown_text):
    raw_blocks = re.split(r"\n\s*\n", markdown_text)  # split on blank lines
    blocks = []
    for b in raw_blocks:
        b = b.strip()
        if not b:
            continue
        if b.startswith("#"):
            level = len(b) - len(b.lstrip("#"))
            blocks.append(("heading", level, b.lstrip("#").strip()))
        elif b.startswith("|"):
            blocks.append(("table", None, b))
        else:
            blocks.append(("paragraph", None, b))
    return blocks


def merge_table_captions(blocks, max_caption_words=20):
    def looks_like_caption(text):
        return (
            len(text.split()) <= max_caption_words
            and "\n" not in text
            and not text.rstrip().endswith((".", "!", "?"))
        )

    merged = []
    i = 0
    while i < len(blocks):
        b = blocks[i]
        # only start a caption run on an explicit "Table N" / "Fig. N" label —
        # otherwise short unrelated lines before a (possibly misclassified) table
        # get swallowed in, e.g. author/affiliation lines above an article-info box
        if b[0] == "paragraph" and LABEL_RE.match(b[2].strip()) and looks_like_caption(b[2]):
            run = [b]
            j = i + 1
            while j < len(blocks) and blocks[j][0] == "paragraph" and looks_like_caption(blocks[j][2]):
                run.append(blocks[j])
                j += 1
            if j < len(blocks) and blocks[j][0] == "table":
                caption_text = "\n".join(r[2] for r in run)
                table_text = blocks[j][2]
                merged.append(("table", None, caption_text + "\n\n" + table_text))
                i = j + 1
                continue
        merged.append(b)
        i += 1
    return merged


def chunk_blocks(blocks, target_words=TARGET_WORDS, overlap_words=OVERLAP_WORDS):
    chunks = []
    current_section = None
    buffer_words = []
    buffer_section = None

    def flush():
        nonlocal buffer_words, buffer_section
        if buffer_words:
            chunks.append({"type": "text", "section": buffer_section, "content": " ".join(buffer_words)})
        buffer_words = []

    for block_type, level, content in blocks:
        if block_type == "heading":
            flush()
            current_section = content
            continue

        if block_type == "table":
            # tables are already merged with their caption (see merge_table_captions)
            # and always stand alone as their own chunk, never split or combined with text
            flush()
            chunks.append({"type": "table", "section": current_section, "content": content})
            continue

        # paragraph
        if not buffer_words:
            buffer_section = current_section
        buffer_words.extend(content.split())

        if len(buffer_words) >= target_words:
            chunks.append({"type": "text", "section": buffer_section, "content": " ".join(buffer_words)})
            buffer_words = buffer_words[-overlap_words:] if overlap_words else []
            buffer_section = current_section

    flush()
    return chunks


def chunk_text(markdown_text, target_words=TARGET_WORDS, overlap_words=OVERLAP_WORDS):
    blocks = parse_blocks(markdown_text)
    blocks = merge_table_captions(blocks)
    return chunk_blocks(blocks, target_words=target_words, overlap_words=overlap_words)

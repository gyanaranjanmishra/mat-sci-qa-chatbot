import re
import fitz
import pymupdf4llm

pymupdf4llm.use_layout(True)  # ML-based layout engine: classifies each page region
                               # as text/title/table/picture/header/footer, instead of
                               # us guessing from raw coordinates.

# Chart-embedded text (axis labels, tick values, legend entries) gets wrapped in these
# markers by the library itself whenever it detects the region is a picture, not body
# text. Stripping between these markers is exact, not a heuristic guess.
_PICTURE_TEXT_RE = re.compile(
    r"<!-- Start of picture text -->.*?<!-- End of picture text -->", re.DOTALL
)

# Below this, treat the layout-based markdown as a failed extraction, not a short paper.
_MIN_MARKDOWN_CHARS = 200


def _raw_text_fallback(path):
    doc = fitz.open(path)
    pages = [page.get_text().strip() for page in doc]
    return "\n\n".join(p for p in pages if p)


def extract_pdf_text(path):
    md = pymupdf4llm.to_markdown(path, header=False, footer=False)
    md = _PICTURE_TEXT_RE.sub("", md)
    if len(md.strip()) < _MIN_MARKDOWN_CHARS:
        # On some layouts (seen on a two-column IEEE Xplore PDF) the layout model
        # misclassifies every region on the page as header/footer, so header=False,
        # footer=False silently drops the entire paper. Raw per-page text has no
        # markdown structure (no detected headings/tables) but beats losing the
        # paper outright.
        raw = _raw_text_fallback(path)
        if len(raw.strip()) > len(md.strip()):
            return raw
    return md


if __name__ == "__main__":
    import sys
    print(extract_pdf_text(sys.argv[1]))

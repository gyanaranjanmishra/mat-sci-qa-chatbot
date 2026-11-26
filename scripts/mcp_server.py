import sys
sys.path.append("/home/gyana/Claude/Mat_Sci_PDF_chat_bot/scripts")

from mcp.server.fastmcp import FastMCP
from generation import retrieve as _retrieve, _get_collection

mcp = FastMCP(
    name="mat-sci-qa",
    instructions=(
        "Tools for querying a local corpus of electrical steel materials science papers "
        "(50 PDFs on grain-oriented/non-oriented electrical steel, magnetic properties, "
        "texture, and processing). Use retrieve_chunks for specific technical questions; "
        "use list_papers for questions about what the corpus covers."
    ),
)


@mcp.tool()
def retrieve_chunks(question: str, k: int = 8) -> list[dict]:
    """Retrieve the top-k most relevant chunks from the electrical steel research corpus
    for a given question, using hybrid search (embeddings + BM25 keyword match). Each
    result includes the excerpt text, its source paper filename, section heading, chunk
    type (text or table), and a cosine-similarity score.
    """
    chunks = _retrieve(question, k=k)
    return [
        {
            "score": round(c["score"], 4),
            "source": c["source"],
            "section": c["section"],
            "type": c["type"],
            "content": c["content"],
        }
        for c in chunks
    ]


@mcp.tool()
def list_papers() -> list[str]:
    """List every paper (PDF filename) indexed in the electrical steel research corpus."""
    all_meta = _get_collection().get(include=["metadatas"])["metadatas"]
    return sorted({m["source"] for m in all_meta})


if __name__ == "__main__":
    mcp.run()

import sys
sys.path.append("/home/gyana/Claude/Mat_Sci_PDF_chat_bot/scripts")

import typer
from orchestration import ask
from generation import _get_collection

app = typer.Typer(add_completion=False)


@app.command()
def main(
    question: str = typer.Argument(None, help="Question to ask the electrical steel corpus"),
    topics: bool = typer.Option(False, "--topics", help="List indexed papers instead of asking a question"),
):
    """Ask a question about the indexed electrical steel research corpus."""
    if topics:
        all_meta = _get_collection().get(include=["metadatas"])["metadatas"]
        sources = sorted({m["source"] for m in all_meta})
        typer.echo(f"{len(sources)} papers indexed:\n")
        for s in sources:
            typer.echo(f"  - {s}")
        return

    if not question:
        typer.echo("Provide a question, or use --topics to list indexed papers.", err=True)
        raise typer.Exit(code=1)

    result = ask(question)
    typer.echo(result["answer"])

    if result["sources"]:
        typer.echo("\nSources:")
        for s in result["sources"]:
            typer.echo(f"  [{s['n']}] {s['source']} ({s['section'] or 'n/a'})")

    if result["retry_count"] > 0:
        typer.echo(f"\n(needed {result['retry_count']} retry to validate)", err=True)


if __name__ == "__main__":
    app()

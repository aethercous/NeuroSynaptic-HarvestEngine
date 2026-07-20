from __future__ import annotations

import json
from pathlib import Path

import typer
from rich import print

from .agent import structure_page
from .scraper import extract_text, fetch_html

app = typer.Typer(help="NeuroSynaptic-HarvestEngine CLI")


@app.command()
def harvest(url: str, out: Path | None = typer.Option(None, help="Write JSON to file")):
    """Fetch a URL and produce AI-structured harvest JSON."""
    print(f"[cyan]Fetching[/cyan] {url}")
    html = fetch_html(url)
    extracted = extract_text(html)
    print(f"[cyan]Extracted[/cyan] {extracted['paragraph_count']} paragraphs — running agent…")
    structured = structure_page(extracted["title"], extracted["text"])
    result = {"url": url, "title": extracted["title"], "harvest": structured}
    payload = json.dumps(result, indent=2)
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload)
        print(f"[green]Wrote[/green] {out}")
    else:
        print(payload)


@app.command()
def version():
    from . import __version__
    print(__version__)


if __name__ == "__main__":
    app()

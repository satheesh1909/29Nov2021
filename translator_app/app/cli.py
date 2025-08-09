from typing import Optional
import sys
import typer
from rich.console import Console
from rich.table import Table

from .lt_client import LibreTranslateClient

app = typer.Typer(help="Translate text using LibreTranslate")
console = Console()


@app.command()
def translate(
    text: str = typer.Argument(..., help="Text to translate"),
    source: str = typer.Option("auto", "--source", "-s", help="Source language code or 'auto'"),
    target: str = typer.Option(..., "--target", "-t", help="Target language code"),
    text_format: str = typer.Option("text", "--format", "-f", help="'text' or 'html'"),
):
    client = LibreTranslateClient()
    try:
        result = client.translate(text, source, target, text_format)
    except Exception as exc:
        console.print(f"[red]Translation failed:[/] {exc}")
        raise typer.Exit(code=1)
    console.print(result)


@app.command()
def languages():
    client = LibreTranslateClient()
    try:
        langs = client.languages()
    except Exception as exc:
        console.print(f"[red]Failed to fetch languages:[/] {exc}")
        raise typer.Exit(code=1)
    table = Table(title="Available Languages")
    table.add_column("Code", style="cyan")
    table.add_column("Name")
    for l in langs:
        table.add_row(l.get("code", ""), l.get("name", ""))
    console.print(table)


if __name__ == "__main__":
    app()
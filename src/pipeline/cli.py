import typer
from .ingest import generate_raw
from .transform import run_transform
from .util import ensure_dirs

app = typer.Typer(help="Data pipeline CLI")

@app.command()
def run(date: str = typer.Option(..., help="Partition date, e.g., 2025-01-01")):
    ensure_dirs()
    generate_raw(date)
    run_transform(date)
    typer.echo(f"Pipeline finished for {date}")

if __name__ == "__main__":
    app()

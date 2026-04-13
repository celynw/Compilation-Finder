"""Compilation Finder."""

import typer

app = typer.Typer()


@app.command()
def main() -> None:
	"""Run Compilation Finder."""
	typer.echo("Hello!")


if __name__ == "__main__":
	app()

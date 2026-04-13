"""Compilation Finder."""

import pathlib
from typing import Annotated

import acoustid
import typer
from rich.console import Console
from rich.table import Table

app = typer.Typer()

MatchRow = tuple[float, str, str, str]


def _build_matches_table(matches: list[MatchRow]) -> Table:
	"""Build the terminal table for AcoustID matches.

	Returns
	-------
	Table
		Rich table containing the formatted match rows.
	"""
	table = Table(title="AcoustID Matches")
	table.add_column("Score", justify="right")
	table.add_column("Title")
	table.add_column("Artist")
	table.add_column("Recording ID")

	for score, recording_id, title, artist in matches:
		table.add_row(f"{score:.3f}", title, artist, recording_id)

	return table


@app.command()
def main(
	api_key: Annotated[str, typer.Argument(..., help="API key for AcoustID")],
	path: Annotated[pathlib.Path, typer.Argument(..., help="Path to the audio file")],
) -> None:
	"""Run Compilation Finder."""
	console = Console()
	path = pathlib.Path(path).expanduser()
	matches = list(acoustid.match(api_key, path))
	if not matches:
		console.print("No matches found.")
		return

	console.print(_build_matches_table(matches))


if __name__ == "__main__":
	app()

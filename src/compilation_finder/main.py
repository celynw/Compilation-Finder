"""Compilation Finder."""

import pathlib
from typing import Annotated

import acoustid
import typer
from rich.console import Console
from rich.table import Table
from rich.text import Text

app = typer.Typer()

MatchRow = tuple[float, str, str, str]
HIGH_MATCH_THRESHOLD = 0.9
MEDIUM_MATCH_THRESHOLD = 0.7


def _score_style(score: float) -> str:
	"""Return the Rich style for a match score.

	Returns
	-------
	str
		Rich style name for the score band.
	"""
	if score >= HIGH_MATCH_THRESHOLD:
		return "bold green"
	if score >= MEDIUM_MATCH_THRESHOLD:
		return "bold yellow"
	return "bold red"


def _score_text(score: float) -> Text:
	"""Render a score as a colored percentage.

	Returns
	-------
	Text
		Styled percentage text for the score.
	"""
	percentage = Text(f"{score:.1%}")
	percentage.stylize(_score_style(score))
	return percentage


def _build_matches_table(matches: list[MatchRow]) -> Table:
	"""Build the terminal table for AcoustID matches.

	Returns
	-------
	Table
		Rich table containing the formatted match rows.
	"""
	table = Table(
		title="AcoustID Matches",
		title_style="bold bright_white",
		header_style="bold bright_cyan",
		border_style="bright_blue",
	)
	table.add_column("Match", justify="right", style="bold")
	table.add_column("Title", style="bold white")
	table.add_column("Artist", style="cyan")
	table.add_column("Recording ID", style="magenta")

	for score, recording_id, title, artist in matches:
		title_text = Text(title)
		artist_text = Text(artist)
		recording_text = Text(recording_id, style="magenta")

		table.add_row(_score_text(score), title_text, artist_text, recording_text)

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
		console.print("No matches found.", style="bold yellow")
		return

	console.print(_build_matches_table(matches))


if __name__ == "__main__":
	app()

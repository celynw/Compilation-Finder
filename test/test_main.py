from collections.abc import Generator
from pathlib import Path
from typing import TYPE_CHECKING

from typer.testing import CliRunner

from compilation_finder.main import app

if TYPE_CHECKING:
	from _pytest.monkeypatch import MonkeyPatch


runner = CliRunner()


def test_main_renders_matches_as_table(monkeypatch: MonkeyPatch) -> None:
	def fake_match(
		_api_key: str, _path: Path
	) -> Generator[tuple[float, str, str, str]]:
		yield (0.9876, "recording-1", "Track One", "Artist One")
		yield (0.5432, "recording-2", "Track Two", "Artist Two")

	monkeypatch.setattr("compilation_finder.main.acoustid.match", fake_match)

	result = runner.invoke(app, ["api-key", "audio/example.mp3"])

	assert result.exit_code == 0
	assert "AcoustID Matches" in result.stdout
	assert "Track One" in result.stdout
	assert "Artist Two" in result.stdout
	assert "recording-1" in result.stdout
	assert "0.988" in result.stdout


def test_main_prints_message_when_no_matches(monkeypatch: MonkeyPatch) -> None:
	def fake_match(
		_api_key: str, _path: Path
	) -> Generator[tuple[float, str, str, str]]:
		if False:
			yield

	monkeypatch.setattr("compilation_finder.main.acoustid.match", fake_match)

	result = runner.invoke(app, ["api-key", "audio/example.mp3"])

	assert result.exit_code == 0
	assert "No matches found." in result.stdout

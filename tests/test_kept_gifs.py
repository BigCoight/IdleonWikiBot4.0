"""An animation kept from an earlier export is the one the writer would write now."""

from __future__ import annotations

from pathlib import Path

import pytest
from PIL import Image

from idleonwikibot.core.sprites import kept_gifs, transparent_gif


def _frames(shade: int = 200) -> list[Image.Image]:
    first = Image.new("RGBA", (6, 4), (0, 0, 0, 0))
    first.putpixel((1, 1), (shade, 10, 10, 255))
    second = first.copy()
    second.putpixel((2, 2), (10, shade, 10, 255))
    return [first, second]


def test_a_kept_animation_has_the_writers_bytes_and_is_written_once(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    transparent_gif.save_transparent_gif(_frames(), [100, 200], tmp_path / "plain.gif")
    kept_gifs.save_transparent_gif(_frames(), [100, 200], tmp_path / "first.gif")

    def refuse(*_: object) -> None:
        raise AssertionError("written again")

    monkeypatch.setattr(transparent_gif, "save_transparent_gif", refuse)
    kept_gifs.save_transparent_gif(_frames(), [100, 200], tmp_path / "second.gif")
    plain = (tmp_path / "plain.gif").read_bytes()
    assert plain == (tmp_path / "first.gif").read_bytes() == (tmp_path / "second.gif").read_bytes()


@pytest.mark.parametrize(("shade", "durations"), [(201, [100, 200]), (200, [100, 201]), (200, 100)])
def test_other_pixels_or_timing_are_written_anew(tmp_path: Path, shade: int, durations: int | list[int]) -> None:
    kept_gifs.save_transparent_gif(_frames(), [100, 200], tmp_path / "first.gif")
    kept_gifs.save_transparent_gif(_frames(shade), durations, tmp_path / "other.gif")
    transparent_gif.save_transparent_gif(_frames(shade), durations, tmp_path / "plain.gif")
    assert (tmp_path / "other.gif").read_bytes() == (tmp_path / "plain.gif").read_bytes()

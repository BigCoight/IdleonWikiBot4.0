"""Which sheet each monster is drawn on, held to two things that can disprove it.

The sixth naming route reads the pairing out of the game's own resource table by
**position** -- the kth animation belongs to the kth sheet that ships -- so it is
only ever as good as the reader's ability to walk the animation list without
missing an entry. A list that slides by one renames 58 sheets after other
monsters and **nothing about the output looks different**: every name is a real
monster's, every sheet has one, and the totals do not move. No count can see it
and neither can the reconcile.

So the checks here are both against something outside the route:

* **the hand-worked map** -- 135 pairings a person wrote down one at a time. Its
  highest sheet is `sprite-2-172`, so it pins the head of the list, which is the
  half the route derives; everything past that is pinned by
  `overrides/sprites/sprite_sheets.toml` instead. A slide beginning past 180 is invisible
  to this half.
* **the pictures** -- every named sheet's frame count has to divide its own
  picture into a grid. This is the half that catches a slide: 21 sheets that
  could not be cut at all, every one of them past 180.

Both need a capture whose `default.pak` matched its bundle, because the resource
table is packed inside it. Where the machine has none, they skip -- the archive
is not in the repository and never can be.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.extract.images import png_dimensions
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.blobs import ImageCache
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.images import (
    Pictures,
    PictureSource,
    image_hashes,
    picture_source,
)

SHEET = re.compile(r"sprite-2-\d+$")
FIXTURE = Path(__file__).parent / "data" / "monster_sheets.toml"


def hand_worked() -> dict[str, str]:
    """``registration key -> sheet stem``, as a person wrote them down."""
    written = tomllib.loads(FIXTURE.read_text(encoding="utf-8"))["sheets"]
    return {str(monster): str(sheet) for monster, sheet in written.items()}


#: One capture: its label, its ``AssetRepo`` rows, and its ``MonsterRepo`` rows.
#: Both row sets come out of the same read, because they are both in the one
#: ``data.json`` a capture holds.
Capture = tuple[str, dict[str, Any], dict[str, Any]]


def captures() -> list[Capture]:
    """Every archived capture that named a sheet.

    One read of each capture's ``data.json`` serves every check below. That read
    is the cost of this file: it is the whole archive, so it grows by one capture
    a patch and never by anything the code does.
    """
    found = []
    archive = Archive()
    for entry in archive.entries():
        version = archive.open(entry)
        if not version.holds(Artefact.DATA):
            continue
        data = version.read(Artefact.DATA)
        rows = data.get("Misc/AssetRepo", {})
        if any(
            isinstance(row, dict) and row.get("namedBy") == "Sprite" for row in rows.values()
        ):
            found.append((entry.label, rows, data.get("Enemies/MonsterRepo", {})))
    return found


@pytest.fixture(scope="session")
def held() -> list[Capture]:
    """The captures every check here runs over, read once for the session.

    Session-scoped because the read is the expensive part and nothing a test does
    to the returned rows should carry meaning between tests. Shared read-only.

    Skips rather than fails where the machine holds no capture with a resource
    table: the archive is not in the repository, so its absence is a fact about
    the machine and not about the code.
    """
    found = captures()
    if not found:
        pytest.skip("no capture on this machine holds a resource table")
    return found


@pytest.mark.archive
class TestAgainstTheMapSomebodyWorkedOutByHand:
    def test_every_pairing_comes_back(self, held: list[Capture]) -> None:
        hand = hand_worked()
        for label, rows, monsters in held:
            named = {
                str(row["name"]): str(row.get("displayName") or "")
                for row in rows.values()
                if isinstance(row, dict) and row.get("namedBy") == "Sprite"
            }
            wrong = {
                monster: (str(monsters[monster]["name"]), named[sheet])
                for monster, sheet in hand.items()
                if sheet in named
                and monster in monsters
                and named[sheet] != str(monsters[monster]["name"])
            }
            assert not wrong, (
                f"{label}: {len(wrong)} of these sheets are drawn on somebody else, "
                f"which is what a list sliding along by one looks like: {wrong}"
            )

    def test_the_fixture_still_reaches_the_route(self, held: list[Capture]) -> None:
        # A fixture whose keys stopped matching anything would pass the test
        # above by checking nothing at all, which is the failure mode of every
        # check that looks its subject up by key.
        hand = hand_worked()
        for label, rows, _ in held:
            named = {
                str(row["name"])
                for row in rows.values()
                if isinstance(row, dict) and row.get("namedBy") == "Sprite"
            }
            landed = sum(1 for sheet in hand.values() if sheet in named)
            assert landed > 100, f"{label}: only {landed} of the pairings still land"


@pytest.mark.archive
class TestAgainstThePictures:
    """The check that actually caught it, and the only one that could have.

    A sheet named off a shifted list carries somebody else's frame count, and a
    frame count belonging to a different picture usually cannot be laid out on
    this one at all. Arithmetic only -- no pixels -- so it is quick enough to
    keep in the suite: a grid that divides the sheet exactly and holds the
    frames with no whole empty row at the end.
    """

    def test_every_named_sheet_can_hold_the_frames_it_claims(
        self, held: list[Capture]
    ) -> None:
        archive = Archive()
        cache = ImageCache()
        # Sizes by content hash, across every capture. The same sheet ships in
        # most of them: the checks below are 9,976 of them drawn from 226
        # distinct pictures, so reading each capture's copy separately reads the
        # same bytes forty-four times over. Every sheet is still checked.
        sizes: dict[str, tuple[int, int]] = {}
        for label, rows, _ in held:
            version = archive.by_label(label)
            assets = version.read(Artefact.ASSETS)
            hashes = image_hashes(assets)
            # Opened on the first picture this run has not already sized:
            # reaching a capture's pictures unpacks its archived bundle, and
            # most captures redraw nothing, so most never need one opened.
            source: PictureSource | None = None
            impossible = []
            for path, row in rows.items():
                if not isinstance(row, dict) or row.get("namedBy") != "Sprite":
                    continue
                frames = int(row.get("frames") or 0)
                if not frames:
                    continue
                digest = hashes.get(str(path), "")
                size = sizes.get(digest)
                if size is None:
                    if source is None:
                        source = picture_source(
                            Pictures(archive, cache), version.entry, assets
                        )
                    try:
                        size = png_dimensions(source.read(str(path)))
                    except Exception:  # pragma: no cover - pictures not on this machine
                        pytest.skip(f"{label}: the pictures are not on this machine")
                    if digest:
                        sizes[digest] = size
                width, height = size
                if not _fits(width, height, frames):
                    impossible.append((row.get("displayName"), width, height, frames))
            assert not impossible, (
                f"{label}: {len(impossible)} sheets claim a frame count no grid of "
                f"their own picture can hold: {impossible[:5]}"
            )


def _fits(width: int, height: int, frames: int) -> bool:
    """Whether any grid divides this sheet and holds exactly these frames."""
    return any(
        frames <= columns * rows < frames + columns
        for columns in range(1, width + 1)
        if width % columns == 0
        for rows in range(1, height + 1)
        if height % rows == 0
    )

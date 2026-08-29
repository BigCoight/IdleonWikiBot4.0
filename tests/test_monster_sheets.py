"""Which sheet each monster is drawn on, held to two things that can disprove it.

The sixth naming route reads the pairing out of the game's own resource table by
**position** -- the kth animation belongs to the kth sheet that ships -- so it is
only ever as good as the reader's ability to walk the animation list without
missing an entry. When it missed two, 58 sheets came out under other monsters'
names and *nothing about the output looked different*: every name was a real
monster's, every sheet had one, the totals did not move. No count could see it
and the reconcile could not either (decision 139).

So the checks here are both against something outside the route:

* **the hand-worked map** -- 135 pairings a person wrote down one at a time,
  years before any of this. Worth knowing what it does not cover: its highest
  sheet is `sprite-2-172` and the slide began at 180, so this fixture would
  *not* have caught decision 139. It pins the head, which is the half the route
  derives; the tail is pinned by `overrides/sprite_sheets.toml` instead.
* **the pictures** -- every named sheet's frame count has to divide its own
  picture into a grid. That is what caught it: 21 sheets could not be cut at
  all, every one of them past 180.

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
from idleonwikibot.core.store.images import picture_source

SHEET = re.compile(r"sprite-2-\d+$")
FIXTURE = Path(__file__).parent / "data" / "monster_sheets.toml"


def hand_worked() -> dict[str, str]:
    """``registration key -> sheet stem``, as a person wrote them down."""
    written = tomllib.loads(FIXTURE.read_text(encoding="utf-8"))["sheets"]
    return {str(monster): str(sheet) for monster, sheet in written.items()}


def captures() -> list[tuple[str, dict[str, Any]]]:
    """Every archived capture that named a sheet, with its ``AssetRepo`` rows."""
    found = []
    archive = Archive()
    for entry in archive.entries():
        version = archive.open(entry)
        if not version.holds(Artefact.DATA):
            continue
        rows = version.read(Artefact.DATA).get("Misc/AssetRepo", {})
        if any(
            isinstance(row, dict) and row.get("namedBy") == "Sprite" for row in rows.values()
        ):
            found.append((entry.label, rows))
    return found


def held() -> list[tuple[str, dict[str, Any]]]:
    found = captures()
    if not found:
        pytest.skip("no capture on this machine holds a resource table")
    return found


class TestAgainstTheMapSomebodyWorkedOutByHand:
    def test_every_pairing_comes_back(self) -> None:
        hand = hand_worked()
        for label, rows in held():
            monsters = Archive().by_label(label).read(Artefact.DATA)["Enemies/MonsterRepo"]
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

    def test_the_fixture_still_reaches_the_route(self) -> None:
        # A fixture whose keys stopped matching anything would pass the test
        # above by checking nothing at all, which is the failure mode of every
        # check that looks its subject up by key.
        hand = hand_worked()
        for label, rows in held():
            named = {
                str(row["name"])
                for row in rows.values()
                if isinstance(row, dict) and row.get("namedBy") == "Sprite"
            }
            landed = sum(1 for sheet in hand.values() if sheet in named)
            assert landed > 100, f"{label}: only {landed} of the pairings still land"


class TestAgainstThePictures:
    """The check that actually caught it, and the only one that could have.

    A sheet named off a shifted list carries somebody else's frame count, and a
    frame count belonging to a different picture usually cannot be laid out on
    this one at all. Arithmetic only -- no pixels -- so it is quick enough to
    keep in the suite: a grid that divides the sheet exactly and holds the
    frames with no whole empty row at the end.
    """

    def test_every_named_sheet_can_hold_the_frames_it_claims(self) -> None:
        archive = Archive()
        for label, rows in held():
            version = archive.by_label(label)
            source = picture_source(
                archive, version.entry, version.read(Artefact.ASSETS), ImageCache(), None, None
            )
            impossible = []
            for path, row in rows.items():
                if not isinstance(row, dict) or row.get("namedBy") != "Sprite":
                    continue
                frames = int(row.get("frames") or 0)
                if not frames:
                    continue
                try:
                    width, height = png_dimensions(source.read(str(path)))
                except Exception:  # pragma: no cover - pictures not on this machine
                    pytest.skip(f"{label}: the pictures are not on this machine")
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

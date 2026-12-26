"""Update-day check on the hidden caps: which of them the game has fixed, moved or added since the build before.

Every bonus listed with a hidden cap (`CappedBonuses`) is read on both builds and compared by its row:
its words, which a fix may give the limit, and the note on where it stops. A bonus no longer listed is
shown with the caps the new build's code still puts on it, so a limit that moved is told from one lifted.
"""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.wiki.upgrade_caps import capped_note
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.views.bonus_caps import caps_by_row
from idleonwikibot.views.plumbing.bonus_index.capped_bonuses import CappedBonuses
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import Loaded


class ListedCap(Model):
    """One bonus with a hidden cap, as the pages show it."""

    name: str
    words: str
    note: str


def listed_caps(version: Version) -> dict[str, ListedCap]:
    """Every bonus the build lists with a hidden cap, by ``<repository>|<key>``."""
    listed = Loader.for_version(version).get(CappedBonuses)
    if not listed.as_list:
        raise LookupError(f"{version.version} has no record of the game's caps: run `extract --facts-only` on it")
    return {row: ListedCap(name=f"{one.system}: {one.listed_name}", words=one.words, note=capped_note(one))
            for row, one in listed.items()}


def cap_changes(before: Mapping[str, ListedCap], after: Mapping[str, ListedCap], still: Mapping[str, list[str]]) -> list[str]:
    """Each bonus whose hidden cap is gone, moved, reworded or new; ``still`` holds the caps the new build's code puts on each."""
    lines: list[str] = []
    for row, was in before.items():
        now = after.get(row)
        if now is None:
            left = still.get(row, [])
            verdict = f"no longer listed, but the code still reads it in {'; '.join(left)}" if left else "FIXED? no cap on it is left in the code"
            lines.append(f"{was.name} ({row}): {verdict}. It was: {was.note}")
            continue
        if now.note != was.note:
            lines.append(f"{now.name} ({row}): the note changes: {was.note} -> {now.note}")
        if now.words != was.words:
            lines.append(f"{now.name} ({row}): the game's text changes, see whether it now names the limit: {was.words} -> {now.words}")
    lines += [f"{now.name} ({row}): new: {now.note}" for row, now in after.items() if row not in before]
    return lines


def between(then: Version, now: Version) -> tuple[list[str], int]:
    """What changed among the hidden caps from ``then`` to ``now``, and how many ``then`` listed."""
    before = listed_caps(then)
    return cap_changes(before, listed_caps(now), caps_by_row(Loaded(now))), len(before)

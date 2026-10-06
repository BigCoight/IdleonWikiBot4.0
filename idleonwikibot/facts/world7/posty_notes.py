"""How many Posty Notes a Research level gives, as the game's code counts them.

    "PostyNotesOwned"==e) return Math.min(14, Math.floor(c.asNumber(Lv0[20]) / 10))

so note ``n`` (from 1) arrives at Research level ``levels_per_note * n``, and
there are at most ``most`` notes.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

NUMBER = r"(\d+(?:\.\d+)?)"


def read_posty_notes(root: Node, source: bytes) -> Record:
    """``{"levels_per_note", "most"}``.

    Raises:
        FactNotFound: If the branch is missing or not ``Math.min(n, Math.floor(level / d))``.
    """
    found = set(
        re.findall(
            r'"PostyNotesOwned"==e\)return Math\.min\(' + NUMBER
            + r',Math\.floor\(c\.asNumber\(a\.engine\.getGameAttribute\("Lv0"\)\[20\]\)/' + NUMBER + r"\)\)",
            text_of(root, source),
        )
    )
    if len(found) != 1:
        raise FactNotFound(f"PostyNotesOwned: {len(found)} different rules")
    most, per = found.pop()
    return {"levels_per_note": float(per), "most": float(most)}


class PostyNotesRecord(Model):
    """The ``posty_notes`` record."""

    levels_per_note: float
    most: float


POSTY_NOTES = Fact(
    name="posty_notes",
    at=WHOLE_FILE,
    about="the Research levels the Posty Notes arrive at",
    read=read_posty_notes,
    gives=PostyNotesRecord,
)

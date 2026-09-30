"""The item bonus slots as ``Module:Item/data.json`` publishes them.

A slot is the game's value joined to its text. The game writes the space
between them as the text's leading ``_``; a join that loses it prints
``250Base Damage`` on an item page.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.item import item_data
from idleonwikibot.repos.version import Version

#: A number followed directly by a letter: a value glued to its words.
GLUED = re.compile(r"^-?[\d.]+[A-Za-z]")

#: The fields that hold a value joined to a text.
JOINED = ("misc1", "misc2")


def test_no_value_is_glued_to_its_words(
    extracted: Callable[[str], Version],
) -> None:
    # 22 values on 1.22 began with `_` (_BASE_DAMAGE, _FRAMES, ...). Every one
    # must read "250 Base Damage"; a `%` text reads "5% Money" and is not glued.
    page = item_data(Source.for_version(extracted("1.22")), "1.22")
    rows = json.loads(page.text)["items"]
    glued = [
        (row["internalName"], field, row[field])
        for row in rows
        for field in JOINED
        if field in row and GLUED.match(str(row[field]))
    ]
    assert glued == []
    joined = {row["internalName"]: row.get("misc1") for row in rows}
    assert joined["WorshipSkull8"] == "250 Base Damage"
    assert joined["EquipmentGown0"] == "163 Frames"

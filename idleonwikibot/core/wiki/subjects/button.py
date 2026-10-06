"""``Module:Button/data.json``: The Button's tasks, bonuses and presses.

`ButtonTaskRepo` holds the fifty-seven tasks' texts, `ButtonBonusFacts` the nine
bonuses, and `ButtonPressRepo` each press: the task it sets, its requirement
and the bonus it raises, all run from the game's own rules.

**A requirement is published as the Button's panel shows it**: the panel draws
it through ``CommaNotation`` or ``NotateNumber``, which both round, so
104,217.09 Tachyons is shown, and published, as 104,217.
"""

from __future__ import annotations

import json
import math
import re

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.button_bonus_facts import ButtonBonusFacts
from idleonwikibot.repos.world7.button_press_repo import ButtonPressRepo
from idleonwikibot.repos.world7.button_task_repo import ButtonTaskRepo

#: The font's picture glyphs, which the panel draws beside a bonus's name
#: (``}x_Res._XP割``). They are icons, not words, and a table has no font for them.
GLYPHS = re.compile(r"[　-鿿]")


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def label(text: object) -> str:
    """A bonus's panel name on one line: glyphs dropped, each ``@`` a space."""
    return " ".join(GLYPHS.sub("", said(text)).replace("@", " ").split())


def shown(value: float) -> float:
    """The requirement as the panel rounds it (JavaScript's ``Math.round``)."""
    return float(math.floor(value + 0.5))


def button_data(source: Source, version: str) -> DataPage:
    """The Button's tasks, its bonuses, and every press the table draws."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "tasks": [{"text": said(one.description)} for one in source.repo(ButtonTaskRepo).as_list],
        "bonuses": [
            {"label": label(one.label), "perPress": one.per_press}
            for one in source.repo(ButtonBonusFacts).as_list
        ],
        "presses": [
            {
                "press": one.press,
                "task": one.task,
                "requirement": shown(one.requirement),
                "bonus": one.bonus,
            }
            for one in source.repo(ButtonPressRepo).as_list
        ],
    }
    return DataPage(
        title="Module:Button/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Button-data.json",
    )

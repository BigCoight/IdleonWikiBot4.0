"""``Module:Button/data.json``: The Button's tasks, bonuses and presses.

`ButtonTaskRepo` holds the fifty-seven tasks' texts, `ButtonBonusRepo` the nine
bonuses, and `ButtonPressRepo` each press: the task it sets, its requirement
and the bonus it raises, all run from the game's own rules.

**A requirement is published as the Button's panel shows it**: the panel draws
it through ``CommaNotation`` or ``NotateNumber``, which both round, so
104,217.09 Tachyons is shown, and published, as 104,217.

The table draws each press, its task with the requirement filled in, and the
bonus it adds; an article keeps a hundred presses with ``from=`` and ``to=``.
The keys the unconverted ``Module:Button`` reads (tasks, bonuses, presses) are
published beside the declared table until nothing reads them.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field, Noted
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.world7.button_bonus_repo import ButtonBonusRepo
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


def _tasks(source: Source) -> list[dict[str, Any]]:
    return [{"text": said(one.description)} for one in source.repo(ButtonTaskRepo).as_list]


def _bonuses(source: Source) -> list[dict[str, Any]]:
    return [{"label": label(one.label), "perPress": one.per_press} for one in source.repo(ButtonBonusRepo).as_list]


def _presses(source: Source) -> list[dict[str, Any]]:
    return [
        {"press": one.press, "task": one.task, "requirement": shown(one.requirement), "bonus": one.bonus}
        for one in source.repo(ButtonPressRepo).as_list
    ]


class Button(Subject):
    """The Button's presses: each one's task and the bonus it adds."""

    # An article draws a hundred presses at a time (from=, to=). The wiki's words
    # are notes: a task's text where it corrects the game's, a bonus's name.
    presses = Table(
        "press_rows", key="press", caption="Button Presses", range="press", collapsible=True,
        style="text-align:center",
        columns=[
            col.plain("Button Press #", "press"),
            col.text("Description", "task_text", id="task", noted=Noted("text", table="tasks", key="task"),
                     fill={"{": col.amount(field="requirement")}),
            # What one press adds: a multiplier written +0.02×, a sum +5%.
            col.amount("Bonus", "per_press", id="bonus", before=Field("head_before"), after=Field("head_after"),
                       then=[col.plain(field="bonus_name", noted=Noted("name", table="bonuses", key="bonus"),
                                       before=" ")]),
        ],
    )

    def press_rows(self) -> list[dict[str, Any]]:
        tasks, bonuses = _tasks(self.source), _bonuses(self.source)
        out = []
        for one in _presses(self.source):
            bonus = bonuses[one["bonus"]]
            head, _, name = bonus["label"].partition(" ")
            if "}" in head:
                shown_head, per_press = ("+", "×"), float(bonus["perPress"]) / 100
            else:
                before, _, after = head.partition("{")
                shown_head, per_press = (before, after), bonus["perPress"]
            out.append({
                "press": one["press"], "task": one["task"], "task_text": tasks[one["task"]]["text"],
                "requirement": one["requirement"], "bonus": one["bonus"], "per_press": per_press,
                "head_before": shown_head[0], "head_after": shown_head[1], "bonus_name": name,
            })
        return out

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Button`` reads until its table is drawn from ``_tables``."""
        return {"tasks": _tasks(self.source), "bonuses": _bonuses(self.source), "presses": _presses(self.source)}

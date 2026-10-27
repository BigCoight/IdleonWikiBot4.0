"""``Module:Button/data.json``: The Button's tasks, bonuses and presses.

`ButtonTaskRepo` holds the fifty-seven tasks' texts, `ButtonBonusFacts` the nine
bonuses, and `ButtonPressRepo` each press: the task it sets, its requirement
and the bonus it raises, all run from the game's own rules.

**A requirement is published as the Button's panel shows it**: the panel draws
it through ``CommaNotation`` or ``NotateNumber``, which both round, so
104,217.09 Tachyons is js_round, and published, as 104,217.

The table draws each press, its task with the requirement filled in, and the
bonus it adds; an article keeps a hundred presses with ``from=`` and ``to=``.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.extract.evaluate_values import js_round
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.the_button.button_bonus_facts import ButtonBonusFacts
from idleonwikibot.repos.world_7.the_button.button_press_repo import ButtonPressRepo
from idleonwikibot.repos.world_7.the_button.button_task_repo import ButtonTaskRepo

#: The font's picture glyphs, which the panel draws beside a bonus's name
#: (``}x_Res._XP割``). They are icons, not words, and a table has no font for them.
GLYPHS = re.compile(r"[　-鿿]")


def label(text: object) -> str:
    """A bonus's panel name on one line: glyphs dropped, each ``@`` a space."""
    return " ".join(GLYPHS.sub("", spaced(text)).replace("@", " ").split())


def _tasks(source: Source) -> list[dict[str, Any]]:
    return [{"text": spaced(one.description)} for one in source.repo(ButtonTaskRepo).as_list]


def _bonuses(source: Source) -> list[dict[str, Any]]:
    return [{"label": label(one.label), "perPress": one.per_press} for one in source.repo(ButtonBonusFacts).as_list]


def _presses(source: Source) -> list[dict[str, Any]]:
    return [
        {"press": one.press, "task": one.task, "requirement": js_round(one.requirement), "bonus": one.bonus}
        for one in source.repo(ButtonPressRepo).as_list
    ]


class Button(Subject):
    """The Button's presses: each one's task and the bonus it adds."""

    place = Place("The Button")

    # An article draws a hundred presses at a time (from=, to=). The wiki's words
    # are notes: a task's text where it corrects the game's, a bonus's name.
    presses = Table("press_rows", key="press", range="press")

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

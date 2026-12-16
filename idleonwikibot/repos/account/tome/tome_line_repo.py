"""The Tome."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, maybe_number_of, whole_of
from idleonwikibot.models.account.tome.tome_line import TomeLine
from idleonwikibot.models.account.tome.tome_scaling import BY_INDEX
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: Columns of a `Tome` row.
NAME = section_column(0)
KEY_QUANTITY = section_column(1)
SCALING = section_column(2)
TOTAL_VALUE = section_column(3)
DECIMAL_DISPLAY = section_column(4)
DESCRIPTION = section_column(5)

#: The entry of `NinjaInfo` holding the order the interface lists tome lines in.
#: The game's own logic annotates it `isTomeUnlocked`.
UI_ORDER = section_index("NinjaInfo", "isTomeUnlocked")

#: The interface's "tap for more info" mark, on 46 of the 121 names. It is an
#: icon the game draws, not a word, so it is taken out rather than spelled.
TOOLTIP_MARK = "膛"

#: What a line's text column holds where the screen draws no text for it.
NO_EXPLANATION = "filler"

#: The line whose text is the screen's score banner, not an explanation: the
#: screen fills its `#` and `$` from the player's own score when it draws it.
SCORE_LINE = section_column(0)


def _said(name: object) -> str:
    """A tome line's name as a reader sees it.

    The underscore is the game's space, and the tooltip mark is dropped. 45 of
    the 46 names carrying it end with it; the one that does not is followed by
    its own ``(Tap for more info)``, which is left alone.
    """
    text = str(name).replace(TOOLTIP_MARK, " ").replace("_", " ")
    return " ".join(text.split())


class TomeLineRepo(Repository[TomeLine]):
    """`Tome` and `NinjaInfo`, keyed by the line's name.

    121 lines, and `NinjaInfo[32]` is a 121-long permutation saying where each
    one appears in the interface. A line missing from that list is placed after
    every listed one rather than at zero: placing it at zero would put an
    unlisted line ahead of every listed one.
    """

    lines = Section(Texts, "Tome")
    ui_order = Section(Texts, "NinjaInfo", entry=UI_ORDER, one=True)
    place = Place("Tome")

    def build(self) -> None:
        order = self._ui_order()
        for index, line in self.lines.items():
            row = line.values
            scaling, which = self._scaling(index, row[SCALING])
            name = _said(row[NAME])
            self.add(
                name,
                TomeLine(
                    name=name,
                    index=index,
                    key_quantity=whole_of(row[KEY_QUANTITY]),
                    scaling=scaling,
                    scaling_id=which,
                    total_value=whole_of(row[TOTAL_VALUE]),
                    decimal_display=maybe_number_of(row[DECIMAL_DISPLAY]),
                    description=row[DESCRIPTION],
                    explanation=self._explanation(index, row[DESCRIPTION]),
                    ui_position=order.get(index, len(order) + index),
                ),
            )

    @staticmethod
    def _explanation(index: int, text: object) -> str:
        """The text the screen shows when the line is tapped, or empty where it shows none."""
        if index == SCORE_LINE or str(text) == NO_EXPLANATION:
            return ""
        return str(text)

    def _ui_order(self) -> dict[int, int]:
        """Tome line index to its place in the interface's order."""
        order: dict[int, int] = {}
        for position, line in enumerate(self.ui_order.values):
            try:
                order[int(line)] = position
            except (TypeError, ValueError):
                self.version.problem(
                    f"NinjaInfo[{UI_ORDER}] position {position} reads {line!r}, "
                    f"which is not a tome line index"
                )
        return order

    def _scaling(self, index: int, raw: object) -> tuple[str, int]:
        """The scaling name for the game's number, and the number itself.

        **A number naming no shape this knows is reported, not dropped.** The
        line is still a metric the tome scores, and its name, quantity and
        total are still the game's; refusing to name a shape is not a reason to
        take the whole line off the page. The name comes back empty and the
        number is kept, so a page can show the line and say nothing about how
        it scales.
        """
        try:
            which = int(str(raw))
        except ValueError:
            which = -1
        if 0 <= which < len(BY_INDEX):
            return str(BY_INDEX[which]), which
        self.version.problem(
            f"Tome[{index}] has scaling type {raw!r}; this repository knows "
            f"{len(BY_INDEX)} ({', '.join(str(s) for s in BY_INDEX)})"
        )
        return "", which

"""One press of the Button: the task it sets and the bonus it raises."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ButtonPress(Model):
    """Press ``press`` (from 1), with ``press - 1`` presses already made.

    The task and its requirement are the game's for that count of presses
    made (``OptionsListAccount[594]``); the bonus is the one that press adds to.
    """

    press: Count
    #: ``Minehead("Button_Task")``: the index of the task in ``ButtonTasks``.
    task: Count
    #: ``Minehead("Button_REQ")``: the rule's own value, rounded up by the game
    #: for a linear or step task and not for an exponent one.
    requirement: Numeric
    #: Which of the nine bonuses the press adds to (``ButtonBonusFacts``).
    bonus: Count

    class Meta:
        match_on = "press"

    def render(self) -> str:
        return f"press {self.press}: task {self.task}, {self.requirement}"

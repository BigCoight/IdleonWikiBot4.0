"""The Button's presses, run from the game's own rules."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.arithmetic import whole
from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.world_7.the_button.button_bonuses import BUTTON_BONUSES
from idleonwikibot.facts.world_7.the_button.button_rules import BUTTON_RULES
from idleonwikibot.models.world_7.the_button.button_press import ButtonPress
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

TASK, REQUIREMENT = "Button_Task", "Button_REQ"

#: ``OptionsListAccount``'s slot counting the presses made.
PRESSES_MADE = section_column(594)

#: The presses the table holds: the wiki's range. The rules have no ceiling.
PRESSES = bot_parameter(range(1, 501), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class ButtonPressRepo(Repository[ButtonPress]):
    """``Minehead("Button_Task")`` and ``("Button_REQ")`` per press, keyed by the press.

    Both rules read the presses made and the task lists; nothing else is bound,
    so a rule that comes to read the player's state is refused rather than
    run on a zero. The bonus is the subscript ``Minehead("Button_Bonuses")``
    adds the press at.
    """

    sections = ("ButtonTasks", "Research")
    place = Place("The Button")

    def build(self) -> None:
        rules = self.rules(BUTTON_RULES)
        screen = self.fact(BUTTON_BONUSES)
        if rules is None or screen is None:
            return
        lists = {"h": {"ButtonTasks": self.version.section_read_by_rules("ButtonTasks"),
                       "Research": self.version.section_read_by_rules("Research")}}
        slot = screen.slot
        for press in PRESSES:
            made = press - 1
            try:
                bindings = self._bindings(lists, made, rules[TASK])
                row = ButtonPress(
                    press=press,
                    task=int(rules[TASK].run(0, 0, bindings=bindings)),
                    requirement=rules[REQUIREMENT].run(0, 0, bindings=bindings),
                    bonus=whole(run_rule(slot.expression, slot.inputs, (made,))),
                )
            except (RuleRefused, ValueError) as error:
                self.refused(f"{BUTTON_RULES.name} press {press}", error)
                return
            self.add(str(press), row)

    @staticmethod
    def _bindings(lists: dict[str, Any], made: int, task: GameRule) -> dict[str, Any]:
        """The terms both rules read, with ``made`` presses behind the account.

        ``Button_REQ`` reads the task through ``Minehead("Button_Task")``, which
        is answered by running that rule on the same terms.
        """
        bindings: dict[str, Any] = {
            "CustomLists": lists,
            "OptionsListAccount": [0] * PRESSES_MADE + [made],
        }
        bindings["Minehead(...)"] = lambda *_: task.run(0, 0, bindings=bindings)
        return bindings

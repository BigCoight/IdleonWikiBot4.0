"""The Button's presses, run from the game's own rules."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.models.world7.button_press import ButtonPress
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import GameRule, RuleRefused, game_rules

RULES, SCREEN = "button_rules", "button_bonuses"
TASK, REQUIREMENT = "Button_Task", "Button_REQ"

#: ``OptionsListAccount``'s slot counting the presses made.
PRESSES_MADE = 594

#: The presses the table holds: the wiki's range. The rules have no ceiling.
PRESSES = range(1, 501)


class ButtonPressRepo(Repository[ButtonPress]):
    """``Minehead("Button_Task")`` and ``("Button_REQ")`` per press, keyed by the press.

    Both rules read the presses made and the task lists; nothing else is bound,
    so a rule that comes to read the player's state is refused rather than
    run on a zero. The bonus is the subscript ``Minehead("Button_Bonuses")``
    adds the press at.
    """

    sections = (FACTS, "ButtonTasks", "Research")
    category = "Worlds/7"

    def build(self) -> None:
        rules = game_rules(self, RULES)
        screen = code_fact(self, SCREEN)
        if rules is None or screen is None:
            return
        lists = {"h": {"ButtonTasks": self.section("ButtonTasks"),
                       "Research": self.section("Research")}}
        slot = screen["slot"]
        for press in PRESSES:
            made = press - 1
            try:
                bindings = self._bindings(lists, made, rules[TASK])
                row = ButtonPress(
                    press=press,
                    task=int(rules[TASK].run(0, 0, bindings=bindings)),
                    requirement=rules[REQUIREMENT].run(0, 0, bindings=bindings),
                    bonus=int(run_rule(slot["expression"], slot["inputs"], (made,))),
                )
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"{RULES} press {press}: {error}")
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

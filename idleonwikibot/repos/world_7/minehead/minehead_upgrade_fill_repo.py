"""What each Mr Minehead upgrade's ``$`` is, run from the screen's own expressions."""

from __future__ import annotations

import re
from functools import partial
from typing import Any

from idleonwikibot.core.logic import new_account
from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.core.logic.run_rule import ReadsSave, RuleRefused, run_rule
from idleonwikibot.facts.world_7.minehead.minehead_screen_rules import (
    MINEHEAD_SCREEN_RULES,
)
from idleonwikibot.facts.world_7.minehead.minehead_upgrade_fills import (
    MINEHEAD_UPGRADE_FILLS,
)
from idleonwikibot.models._core.common.level_curve import fit_level_curve
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_7.minehead.minehead_upgrade_fill import (
    MineheadUpgradeFill,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import rows_of
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.screen_fill import (
    FORMATTING,
    level_list,
    list_entry,
    number_and_unit,
    pieces,
)
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_7.luminous_menagerie.doublable_upgrades_repo import (
    DoublableUpgradesRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_boost_repo import (
    MenagerieBoostRepo,
)
from idleonwikibot.repos.world_7.menagerie_doublers import (
    doubled_by,
    doubler_names,
)

SECTION = "MineheadUPG"
#: The game lists a fill picks an entry from by the level (the grid sizes).
LISTS = "Research"

#: The row of the save that holds each upgrade's level: ``Research[8][row]``.
LEVEL = section_index("Research", "MineheadUpgradeFillLevel")


class MineheadUpgradeFillRepo(Repository[MineheadUpgradeFill]):
    """One row per upgrade the screen fills ``$`` for, keyed by its row.

    A fill that picks a word from a list by the level is read as that list
    (`repos.screen_fill.level_list`). Any other is run at several levels with
    the game's own ``Minehead`` branches (the ``minehead_screen_rules`` fact),
    its formatting taken off, and fitted. One that lies on no such curve:

    - a text joined from pieces is kept up to the first piece that reads the
      player, cut where that clause starts; a piece that is the upgrade's bonus
      is ``{``, one that picks an entry of a game list by the level is ``$``
      and the list its words (`_sentence`);
    - a number of an upgrade with at most `MOST_LISTED` levels is run at each
      level, its words the values (`_by_level`);
    - anything else holds neither.

    A fill that shows the next level's value (it reads ``UpgradeQTY + 1``, or
    the list's next entry) stands for what the next purchase gives, so its
    words are shifted by one: ``words[L]`` is what level ``L`` gives.
    """

    sections = (SECTION, LISTS)
    upgrade_rows = Section(Texts, SECTION)
    place = Place("Minehead", plumbing=True)

    boosts: MenagerieBoostRepo
    doublable: DoublableUpgradesRepo

    def build(self) -> None:
        fills = self.fact(MINEHEAD_UPGRADE_FILLS)
        rules = self.rules(MINEHEAD_SCREEN_RULES)
        if fills is None or rules is None:
            return
        upgrades = self.version.section_read_by_rules(SECTION)
        count = len(self.upgrade_rows)
        doublers: dict[str, str] | None = None
        for row, expression in fills.dollar.items():
            number = int(row)
            listed = level_list(expression)
            if listed is not None and listed[2] == number:
                self.add(
                    row, MineheadUpgradeFill(row=number, words=listed[0], unit=listed[1])
                )
                continue
            value, unit = number_and_unit(expression)
            refusal: RuleRefused | None = None
            with new_account.recording() as filled:
                try:
                    found = fit_level_curve(partial(_run, value, rules, upgrades, count, number))
                except ArithmeticError:
                    # An odds of 0 at level 0 makes "1 in $" infinite: no curve here.
                    found = None
                except RuleRefused as error:
                    found, refusal = None, error
            if filled and doublers is None:
                doublers = doubler_names(self, self.boosts)
            if found is None:
                sentence = self._sentence(expression, number)
                if sentence is not None:
                    self.add(row, sentence)
                    continue
                words = _by_level(value, rules, upgrades, count, number, self._most(number))
                if words is not None:
                    self.add(row, MineheadUpgradeFill(row=number, words=words, unit=unit))
                    continue
            if refusal is not None:
                self.refused(f"row {number}", refusal)
            self.add(row, MineheadUpgradeFill(
                row=number, curve=found, unit=unit if found else "",
                shows=refusal.shows if isinstance(refusal, ReadsSave) else None,
                doubled_by=doubled_by(tuple(filled), doublers or {})
                if found and self.doublable.takes("MineheadDoublersOwned", number) else None,
            ))

    def _most(self, row: int) -> int:
        """Upgrade ``row``'s top level: the second column of its row."""
        return int(self.upgrade_rows[row].values[1])

    def _sentence(
        self, expression: str, row: int
    ) -> MineheadUpgradeFill | None:
        """The game's text a fill joins, up to the first piece that reads the player; None if it joins none."""
        text, words = "", None
        for piece in pieces(expression):
            if len(piece) >= 2 and piece.startswith('"') and piece.endswith('"'):
                text += piece[1:-1]
                continue
            entry = list_entry(piece)
            if entry is None and BONUS.search(piece) and "*" not in piece:
                text += "{"
            elif entry is not None and entry["row"] == row and words is None:
                listed = list(rows_of(self.version, Texts, entry["section"])[entry["index"]].values)
                if entry["replace"]:
                    listed = [one.replace(*entry["replace"]) for one in listed]
                # The entry at a level is what that level gives: the next level's
                # entry is shown before it is bought.
                words = listed[: self._most(row) + 1]
                text += "$"
            else:
                # The player's own figure: the clause it sits in goes.
                cut = max(text.rfind(","), text.rfind("!"))
                text = text[:cut] if cut > 0 else text
                break
        text = spaced(text).strip()
        if not any(char.isalpha() for char in text):
            return None
        return MineheadUpgradeFill(row=row, words=words, sentence=text)


#: The most levels an upgrade may have for its fill to be listed level by level.
MOST_LISTED = bot_parameter(100, why="a bound, step or probe of the bot's own search, not a value of the game")
#: The upgrade's own bonus, written by the screen: ``CommaNotation(Minehead("UpgradeQTY", <row>, 0))``.
BONUS = re.compile(r'CommaNotation\(\w+\._customBlock_Minehead\("UpgradeQTY",')


def _by_level(expression: str, rules: Any, upgrades: GameValue, count: int, row: int, most: int) -> list[str] | None:
    """The fill's value at each level from 0 to ``most``, shifted where it shows the next level's; None past `MOST_LISTED`."""
    if most > MOST_LISTED:
        return None
    shift = 1 if f'"UpgradeQTY",{row},0)+1' in expression else 0
    try:
        values = [
            _run(expression, rules, upgrades, count, row, level - shift)
            for level in range(most + 1)
        ]
    except (RuleRefused, ArithmeticError):
        # Probe: a fill with no curve may still list a value a level; the curve's refusal is reported.
        return None
    return [f"{value:g}" for value in values]


def _run(expression: str, rules: Any, upgrades: GameValue, count: int, row: int, level: int) -> float:
    """``expression`` with upgrade ``row`` at ``level`` and every other upgrade at 0.

    Raises:
        RuleRefused: The expression reads the player, or returns no number.
    """
    levels = [0] * count
    levels[row] = level
    bindings: dict[str, Any] = {
        "CustomLists": {"h": {SECTION: upgrades}},
        "Research": {LEVEL: levels},
        **FORMATTING,
    }

    def minehead(name: Any, t: Any = 0, i: Any = 0, *_: Any) -> Any:
        if name not in rules:
            raise RuleRefused(f"Minehead({name!r}) reads the player")
        return rules[name].run(t, i, bindings=bindings)

    bindings["Minehead(...)"] = minehead
    value = run_rule(expression, bindings=bindings)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ReadsSave(f"the fill is {value!r}, not a number")
    return float(value)

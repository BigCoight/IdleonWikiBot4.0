"""The Luminous Menagerie's side jellyfish and what each one sells or upgrades."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki.cost_formula import at
from idleonwikibot.facts.world_7.jelly_operation.red_jelly_reread import RED_JELLY_REREAD
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_ladles import (
    MENAGERIE_LADLES,
)
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_rules import MENAGERIE_RULES
from idleonwikibot.facts.world_7.luminous_menagerie.silver_jelly_max_levels import (
    SILVER_JELLY_MAX_LEVELS,
    SilverJellyMaxLevelsRecord,
)
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.world_7.luminous_menagerie.menagerie import (
    MenagerieJelly,
    MenagerieJellyPanel,
)
from idleonwikibot.overrides.constants.world_7.spelunking import PAGES_COLUMN
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_rules import (
    INPUTS,
    expression,
    run,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_lore.spelunking_chapter_repo import (
    SpelunkingChapterRepo,
)

#: A save slot of the Menagerie, as the rules name it.
SLOT = "Menagerie[0][{}]"
#: Each side jelly's colour and the words its screen's banner prints
#: (``MenaJellyBG0.png`` to ``MenaJellyBG5.png``), by its number from 1. The
#: banners are pictures: the words are transcribed from them, not read from a table.
SCREENS: dict[int, tuple[str, str]] = {
    1: ("Pink", ""),
    2: ("Blue", "Give me ladles, and I'll use them every day!"),
    3: ("Red", "I'll keep track of all the Spelunking Pages you read... so we can re-read them together!"),
    4: ("Silver", "Obols auto recycle into fragments!"),
    5: ("Yellow", "Leave your 8th Construction Slot open for me to build in!"),
    6: ("Green", "You must be good to get this far... but are you one of the greats? "
                 "Turn in 12 Top 0.1% Nametags to claim the Top 0.01% Nametag!"),
}
#: Each Yellow build's label as its screen prints it, by its place from 0 (``ConstBuildBONUSES``).
BUILDS = ("Construction Build Rate", "Construction EXP Gain", "Flaggy Rate", "hourly Lumi gains rate")


def _formula(rules: Any, key: str, t: int, terms: dict[str, str | float]) -> str:
    """``MenagerieStuff(key, t)`` as a formula of ``L``."""
    return level_formula(expression(rules, key), terms, INPUTS, (t, 0))


def _line(formula: str) -> tuple[float, float]:
    """A formula that rises in a straight line, as its start and its rise a level.

    Raises:
        ValueError: If it does not rise in a straight line.
    """
    start, rise = at(formula, 0), at(formula, 1) - at(formula, 0)
    if abs(at(formula, 10) - (start + 10 * rise)) > 1e-9:
        raise ValueError(f"{formula} is not a straight line")
    # To ten places: the difference of two floats carries noise past them (0.01 as 0.009999999999999995).
    return round(start, 10), round(rise, 10)


class MenagerieJellyRepo(Repository[MenagerieJelly]):
    """The six side jellyfish, keyed by their number from 1.

    The unlock each opens with is the game's rule (``SideJellyUnlocked``, run
    with each unlock owned in turn); Red's, Blue's and Yellow's calculators are
    its rules written as formulas of the number typed: the days kept, the
    Ladles given (``menagerie_ladles``), the four builds' levels added up.
    Red's also holds how it re-reads the pages it keeps (``red_jelly_reread``):
    the re-reads a chapter gets at the days typed, and the chance of each try
    down a chapter's bonuses, for as many tries as the longest chapter has.
    """

    place = Place("Luminous Menagerie")
    source = "derived"

    unlocks: MenagerieUnlockRepo
    chapters: SpelunkingChapterRepo

    def build(self) -> None:
        rules = self.fact(MENAGERIE_RULES)
        ladles = self.fact(MENAGERIE_LADLES)
        if rules is None or not self.unlocks.by_key:
            return
        ranks = {int(one.position): int(one.rank) for one in self.unlocks.as_list}
        for number, (colour, words) in SCREENS.items():
            try:
                owned = {f'MenagerieStuff("UnlockOwned",{u},0)': 0 for u in ranks}
                unlock = next(u for u in ranks if run(rules, "SideJellyUnlocked", number - 1,
                                                     bindings=owned | {f'MenagerieStuff("UnlockOwned",{u},0)': 1}) == 1)
                reread = self.fact(RED_JELLY_REREAD) if colour == "Red" else None
                if reread is not None and (int(reread.jelly) != number - 1 or int(reread.column) != PAGES_COLUMN):
                    raise ValueError(
                        f"the re-read code counts days while side jelly {reread.jelly} is out and compares column "
                        f"{reread.column} of a chapter's bonus, not side jelly {number - 1} and column {PAGES_COLUMN}")
                label, outputs = self._box(rules, ladles, colour, reread)
                tries = max((len(one.bonuses) for one in self.chapters.as_list), default=0)
                self.add(str(number), MenagerieJelly(
                    number=number, colour=colour, words=words, unlock=unlock + 1, rank=ranks[unlock],
                    box_label=label, box_outputs=outputs,
                    reread_divisor=None if reread is None else reread.divisor,
                    reread_spread=None if reread is None else reread.spread,
                    reread_most=None if reread is None else reread.most,
                    reread_power=None if reread is None else reread.power,
                    reread_tries=None if reread is None else [reread.try_chance(attempt) for attempt in range(tries)]))
            except (StopIteration, RuleRefused, ValueError) as error:
                self.refused(f"Menagerie jelly {number}", error)

    @staticmethod
    def _box(rules: Any, ladles: Any, colour: str, reread: Any = None) -> tuple[str | None, list[list[str]] | None]:
        if colour == "Red":
            if reread is None:
                return None, None
            multiplier = _formula(rules, "RedJellyReadingMulti", 0, {SLOT.format(reread.days): "L"})
            divisor, spread, most = (f"{float(one):g}" for one in (reread.divisor, reread.spread, reread.most))
            return "Days kept", [
                ["Re-reading multiplier", multiplier],
                ["Fewest re-reads of a chapter", f"min(ceil(({multiplier}) / {divisor}), {most})"],
                ["Most re-reads of a chapter", f"min(ceil(({multiplier}) / {divisor} + {spread}), {most})"],
            ]
        if colour == "Blue" and ladles is not None:
            return "Ladles given", [["Hours of Cooking a day", f"L * {float(ladles.seconds) / 3600:g}"]]
        if colour == "Yellow":
            levels: dict[str, str | float] = {SLOT.format(11): "L", SLOT.format(12): 0, SLOT.format(13): 0, SLOT.format(14): 0}
            return "Build levels, added up", [["Next build costs", _formula(rules, "ConstBuildREQ", 0, levels)]]
        return None, None


class MenagerieJellyPanelRepo(Repository[MenagerieJellyPanel]):
    """What the jellyfish sell or upgrade, keyed by ``<colour>: <name>``.

    Pink sells a Shell and +1% Lumi gains for coins (``PinkJellyCosts``);
    Silver upgrades its Obols' MISC multiplier and the fragments an auto trash
    earns (``ObolMISCmulti``, ``ObolAutoTrashRate``, ``SilverJellyCosts``);
    Yellow builds four bonuses (``ConstBuildBONUSES``), their cost shared
    (``MenagerieJellyRepo``'s box). Each bonus a level and cost is the rule's;
    a Silver upgrade's most levels are the screen's (``silver_jelly_max_levels``).
    """

    place = Place("Luminous Menagerie")
    source = "derived"

    def build(self) -> None:
        rules = self.fact(MENAGERIE_RULES)
        if rules is None:
            return
        caps = self.fact(SILVER_JELLY_MAX_LEVELS)
        try:
            for one in self._panels(rules, caps):
                self.add(f"{one.jelly}: {one.name}", one)
        except (RuleRefused, ValueError) as error:
            self.refused("Menagerie jelly panels", error)

    @staticmethod
    def _panels(rules: Any, caps: SilverJellyMaxLevelsRecord | None) -> list[MenagerieJellyPanel]:
        panels: list[MenagerieJellyPanel] = []
        for at_, (name, text, slot) in enumerate((
            ("Shell", "Gives you +1 Shell for your Luminous Menagerie", 3),
            ("Lumi", "Boost your hourly Lumi gains rate by +1%", 4),
        )):
            cost = _formula(rules, "PinkJellyCosts", at_, {SLOT.format(slot): "L"})
            panels.append(MenagerieJellyPanel(jelly="Pink", position=at_, name=name, text=text, cost_formula=cost,
                                              first_cost=at(cost, 0), cost_unit="coins"))
        for at_, (name, text, rule, slot) in enumerate((
            ("Obol MISC", "Multiply the MISC bonuses of all obols by: }x", "ObolMISCmulti", 9),
            ("Fragments", "Fragments earned per auto trash: {", "ObolAutoTrashRate", 10),
        )):
            start, rise = _line(_formula(rules, rule, 0, {SLOT.format(slot): "L"}))
            # A multiplier (`}`) is written as its rise in hundredths over 1.
            per, base = (Percent.of_fraction(rise), 0.0) if text.endswith("}x") else (rise, start)
            cost = _formula(rules, "SilverJellyCosts", at_, {SLOT.format(slot): "L"})
            panels.append(MenagerieJellyPanel(jelly="Silver", position=at_, name=name, text=text, per_level=per,
                                              base=base, cost_formula=cost, first_cost=round(at(cost, 0)),
                                              cost_unit=" Obol Fragments",
                                              max_level=caps.most_of(at_) if caps is not None else None))
        for at_, label in enumerate(BUILDS):
            per = float(run(rules, "ConstBuildBONUSES", at_, bindings={"Menagerie[0]": [0] * (11 + at_) + [1]}))
            panels.append(MenagerieJellyPanel(jelly="Yellow", position=at_, name=f"Build {at_ + 1}",
                                              text=f"{label} +{{%", per_level=per))
        return panels

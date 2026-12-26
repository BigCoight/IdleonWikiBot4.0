"""Every source that gives a god's link bonuses without the link, from the game's two link rules."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.facts.world_5.divinity.coral_kid_volcano import CORAL_KID_VOLCANO
from idleonwikibot.facts.world_5.divinity.divinity_link_rules import (
    DIVINITY_LINK_RULES,
    MAJOR,
    MINOR,
)
from idleonwikibot.facts.world_5.divinity.divinity_minor_reads import (
    DIVINITY_MINOR_READS,
)
from idleonwikibot.facts.world_5.divinity.pocket_divinity_rules import (
    POCKET_DIVINITY_RULES,
)
from idleonwikibot.models.world_5.divinity.divinity_link_source import (
    DivinityLinkSource,
    GodPick,
    LinkGiver,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.rule_terms import call_index, call_numbers, slot_of
from idleonwikibot.repos.account.gem_shop.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.world_5.divinity.divinity_god_repo import DivinityGodRepo
from idleonwikibot.repos.world_5.divinity.link_runs import OTHER, Given, LinkRuns
from idleonwikibot.repos.world_5.divinity.polytheism_repo import PolytheismRepo
from idleonwikibot.repos.world_5.the_caverns.cosmo_upgrade_repo import CosmoUpgradeRepo
from idleonwikibot.repos.world_7.research.research_grid_bonus_repo import (
    ResearchGridBonusRepo,
)

#: The rules the link rules may call; another is a source this repository does not list.
KNOWN_CALLS = frozenset({"Companions", "Divinity.W7divChosen", "Divinity.DivMinorBonus", "Holes.PocketDivOwned",
                         "ResearchStuff.Grid_Bonus"})
#: The level each digit's god is tried from, so that a digit of 0 is a level above 0 too.
TENS = bot_parameter(10, why="any whole ten; the rule reads the level's last digit")


class DivinityLinkSourceRepo(Repository[DivinityLinkSource]):
    """One row per source, keyed by its giver: the rules are run on an account holding it alone, once per
    god it can give, and the row lists the bonuses that account has. A source the build does not have
    has no row; a rule calling one not listed here is a problem."""

    place = Place("Divinity")
    gods: DivinityGodRepo
    companions: CompanionRepo
    majiks: CosmoUpgradeRepo
    squares: ResearchGridBonusRepo
    purchases: GemShopItemRepo
    polytheism: PolytheismRepo

    def build(self) -> None:
        rules, reads = self.rules(DIVINITY_LINK_RULES), self.fact(DIVINITY_MINOR_READS)
        if rules is None or reads is None:
            return
        major, minor = rules[MAJOR], rules[MINOR]
        if unlisted := sorted({*major.reads.calls, *minor.reads.calls} - KNOWN_CALLS):
            self.version.problem(f"the link rules read {', '.join(unlisted)}: a source of link bonuses with no row")
        self._names = dict(zip((god.bonus_index for god in self.gods.as_list), (str(god.name) for god in self.gods.as_list), strict=True))
        self._runs = LinkRuns(major, minor, environment(self), len(self.gods.as_list), frozenset(reads.account))
        for make in (self._companion, self._pocket, self._volcano, self._research, self._gem_shop, self._talent):
            try:
                row = make(major)
            except RuleRefused as error:
                self.refused(DIVINITY_LINK_RULES.name, error)
                continue
            if row is not None:
                self.add(row.giver.value, row)

    def _companion(self, rule: GameRule) -> DivinityLinkSource | None:
        term = rule.page_inputs.get("companion")
        if term is None:
            return None
        name = self.companions.as_list[call_index(term)].display_name
        return self._row(LinkGiver.COMPANION, name, GodPick.EVERY, [Given(inputs={"companion": 1})])

    def _pocket(self, rule: GameRule) -> DivinityLinkSource | None:
        owned = self.rule(POCKET_DIVINITY_RULES, "PocketDivOwned")
        if "pocket" not in rule.page_inputs or owned is None:
            return None
        group, index = (int(one) for one in call_numbers(owned.page_inputs["bonus"]))
        majik = self.majiks.get(f"{group}:{index}")
        if majik is None:
            raise RuleRefused(f"no majik {group}:{index}")
        slots = [slot_of(owned.page_inputs[name], {}) for name in ("first", "second")]
        most = (1 + (majik.enhance_max_level or 0)) * float(majik.bonus_per_level)
        built = self._runs.built.with_slots({slot: at for at, slot in enumerate(slots)})
        held = sum(bool(owned.at(built, bonus, bonus=most)) for bonus in self._names)
        return self._row(LinkGiver.POCKET, majik.name, GodPick.CHOSEN,
                         [Given(pocket=frozenset({bonus})) for bonus in self._names], held)

    def _volcano(self, rule: GameRule) -> DivinityLinkSource | None:
        volcano = self.fact(CORAL_KID_VOLCANO)
        if volcano is None:
            return None
        given = [Given(slots={("OptionsListAccount", (volcano.chosen,)): at + 1}) for at in range(volcano.gods)]
        return self._row(LinkGiver.VOLCANO, None, GodPick.CHOSEN, given, 1)

    def _research(self, rule: GameRule) -> DivinityLinkSource | None:
        term = rule.page_inputs.get("researchSquare")
        square = None if term is None else self.squares.get(str(int(call_numbers(term)[0])))
        if square is None:
            return None
        return self._row(LinkGiver.RESEARCH, square.name, GodPick.FIXED, [Given(inputs={"researchSquare": 1})])

    def _gem_shop(self, rule: GameRule) -> DivinityLinkSource | None:
        term = rule.page_inputs.get("gemShopLink")
        if term is None:
            return None
        _attribute, (index,) = slot_of(term, {})
        sold = next((one for one in self.purchases.as_list if one.purchase_index == index), None)
        if sold is None:
            raise RuleRefused(f"the Gem Shop sells nothing at {index}")
        return self._row(LinkGiver.GEM_SHOP, sold.shop_name, GodPick.FIXED, [Given(inputs={"gemShopLink": 1})], gems=sold.cost)

    def _talent(self, rule: GameRule) -> DivinityLinkSource | None:
        talent = next(iter(self.polytheism.as_list), None)
        if talent is None:
            return None
        rows = range(len(self._names))
        return self._row(LinkGiver.TALENT, talent.name, GodPick.LEVEL,
                         [Given(talent=(talent.talent, TENS + at), linked=(at + 1) % len(rows)) for at in rows], 1)

    def _row(self, giver: LinkGiver, name: str | None, pick: GodPick, given: Sequence[Given],
             at_once: int | None = None, gems: float | None = None) -> DivinityLinkSource:
        """The row of one source, ``given`` holding it once, or once per god in the game's order."""
        bonuses = list(self._names)
        majors, minors, strays = set[int](), set[int](), dict[str, str]()
        for at, one in enumerate(given):
            own = None if len(given) == 1 else bonuses[at]
            linked = {bonuses[one.linked]} if one.linked >= 0 else set[int]()
            majors |= self._runs.majors(one, bonuses) - linked
            for bonus in self._runs.minors(one, bonuses) - linked:
                if own is None or bonus == own:
                    minors.add(bonus)
                else:
                    strays[self._names[own]] = self._names[bonus]
        if not majors:
            raise RuleRefused(f"{giver.value} gives no god's major bonus")
        gods = self._named(majors) if pick is GodPick.FIXED else list(self._names.values())
        return DivinityLinkSource(
            giver=giver, name=name, pick=pick, gods=gods, at_once=len(gods) if at_once is None else at_once,
            major=self._named(majors), minor=self._named(minors), minor_of_other=strays,
            account=any(self._runs.majors(one, bonuses, OTHER) for one in given),
            needs_link=not any(self._runs.majors(_unlinked(one), bonuses) for one in given), gems=gems,
        )

    def _named(self, bonuses: set[int]) -> list[str]:
        return [name for bonus, name in self._names.items() if bonus in bonuses]


def _unlinked(given: Given) -> Given:
    return Given(given.inputs, given.slots, given.talent, pocket=given.pocket)

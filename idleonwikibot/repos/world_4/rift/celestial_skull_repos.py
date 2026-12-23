"""The Celestial Skulls, one per Deathnote monster in its order, with what each one's tasks ask.

The Rift's skull screen draws five tasks for the next skull: its monster's kills in the Deathnote
(``Celestial_KillsREQ``), a knockout on the Deathbringer, its Medallion on the Windwalker, its map
cleared on the Arcane Cultist, and Crystal Skulls to find (``Celestial_SkullsReq``), each one in
``Celestial_SkullDR / Drop Rarity`` (at least 1). Each rule reads only the skulls claimed so far.
"""

from __future__ import annotations

from idleonwikibot.facts.world_4.rift.celestial_skull_rules import (
    CELESTIAL_SKULL_RULES,
    CRYSTAL_SKULL_ROLL,
    SLOT,
)
from idleonwikibot.models._core.rule_price import RULE_NAMED, RuleFormula
from idleonwikibot.models.world_4.rift.celestial_skull import (
    CelestialSkull,
    CelestialSkullFormulas,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.bound_rules import ValuedRepo
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.enemies.deathnote.death_note_monster_repo import (
    DeathNoteMonsterRepo,
)
from idleonwikibot.repos.world_4.rift.celestial_skull_bonus_repo import (
    CelestialSkullBonusRepo,
)

#: Each row's skulls claimed, set where the rules read them.
BY_ROW = ((SLOT, "claimed"),)
#: The calculator's one row.
ONLY = "skulls"


class CelestialSkullRepo(Repository[CelestialSkull]):
    """Each skull by its number: the Deathnote's monsters in their order, the first skull the first.
    None on a build without the skull rules."""

    monsters: DeathNoteMonsterRepo
    place = Place("Rift")

    def build(self) -> None:
        if self.fact(CELESTIAL_SKULL_RULES) is None:
            return
        for claimed, (_key, mob) in enumerate(self.monsters.items()):
            self.add(str(claimed + 1), CelestialSkull(number=claimed + 1, claimed=claimed, monster=mob.monster,
                                                       name=mob.display_name))


class CelestialSkullKillsRepo(ValuedRepo):
    """`Celestial_KillsREQ`: the Deathnote kills a skull's first task asks."""

    place = Place("Rift")
    declared = Rule(CELESTIAL_SKULL_RULES, "Celestial_KillsREQ", over=CelestialSkullRepo, terms=BY_ROW, mode=Mode.VALUED)


class CelestialSkullFindsRepo(ValuedRepo):
    """`Celestial_SkullsReq`: the Crystal Skulls a skull's last task asks."""

    place = Place("Rift")
    declared = Rule(CELESTIAL_SKULL_RULES, "Celestial_SkullsReq", over=CelestialSkullRepo, terms=BY_ROW, mode=Mode.VALUED)


class CelestialSkullOddsRepo(ValuedRepo):
    """`Celestial_SkullDR`: one in how many a Crystal Skull drops, before Drop Rarity divides it."""

    place = Place("Rift")
    declared = Rule(CELESTIAL_SKULL_RULES, "Celestial_SkullDR", over=CelestialSkullRepo, terms=BY_ROW, mode=Mode.VALUED)


class CelestialSkullTaskRepoRow(CelestialSkull):
    """A skull with its tasks' numbers: the Deathnote kills, the Crystal Skulls to find, and one
    in how many a Crystal Skull drops at no Drop Rarity bonus."""

    kills: float | None = None
    crystal_skulls: float | None = None
    drop_odds: float | None = None

    @property
    def drop_chance(self) -> float | None:
        """The chance a kill drops a Crystal Skull at no Drop Rarity bonus: the game draws it as one in
        ``drop_odds``; None where the rule was refused (the repository records why)."""
        return 1 / self.drop_odds if self.drop_odds else None


class CelestialSkullTaskRepo(Combined[CelestialSkullTaskRepoRow]):
    """Each skull with what its tasks ask."""

    primary = CelestialSkullRepo
    joins = (
        Join(CelestialSkullKillsRepo, drop=RULE_NAMED, rename={"value": "kills"}),
        Join(CelestialSkullFindsRepo, drop=RULE_NAMED, rename={"value": "crystal_skulls"}),
        Join(CelestialSkullOddsRepo, drop=RULE_NAMED, rename={"value": "drop_odds"}),
    )


class CelestialSkullCalculatorRepo(Repository[CelestialSkullFormulas]):
    """One row, ``skulls``: each skull rule, to be written in the skulls claimed. None on a build
    without them."""

    place = Place("Rift", plumbing=True)

    bonuses: CelestialSkullBonusRepo

    def build(self) -> None:
        if self.fact(CELESTIAL_SKULL_RULES) is None:
            return

        def price(rule: str) -> RuleFormula:
            return RuleFormula(fact=CELESTIAL_SKULL_RULES.name, rule=rule, arguments=[0, 0])

        odds = "Celestial_SkullDR"
        roll = self.fact(CRYSTAL_SKULL_ROLL)
        self.add(ONLY, CelestialSkullFormulas(
            kills=price("Celestial_KillsREQ"), crystal_skulls=price("Celestial_SkullsReq"), drop_odds=price(odds),
            rolled_by=roll.stat if roll is not None and roll.rule == odds else None,
            bonuses=self.bonuses.as_list))

"""The Ore Munchers by name, and the EXP each rank takes (``OreMunch("ExpReq")``).

The screen draws a muncher's name as a picture (``overrides/names/ore_muncher_names``) and its
EXP as ``EXP: <exp> / ExpReq``; the rank goes up when the EXP reaches ``ExpReq``. The rule reads
only the muncher's rank, the same curve for every muncher.
"""

from __future__ import annotations

from idleonwikibot.core.text import file_stem
from idleonwikibot.facts.world_7.ore_muncher.ore_munch_rules import ORE_MUNCH_RULES
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models._core.types import ShippedName
from idleonwikibot.models.overrides.names.ore_muncher_names import (
    OreMuncherNamesFile,
    OreMuncherNamesMuncher,
)
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord
from idleonwikibot.models.world_1.ore_muncher.ore_muncher import (
    OreMuncher,
    OreMuncherExpFormula,
    OreMuncherName,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.world_1.ore_muncher.ore_munch_food_repo import OreMunchFoodRepo

#: The save slot a step sets, by its name in `overrides/names/save_indexes`: the first muncher's
#: rank (`Research[19][2t]` at `t` 0). Every muncher's `ExpReq` is the same curve of its own rank.
FIRST_RANK = "First Ore Muncher's rank"
#: The calculator's one row.
ONLY = "rank"


class OreMuncherNameRepo(Repository[OreMuncherName]):
    """Each entry of ``overrides/names/ore_muncher_names`` the build agrees with, by its muncher: its
    picture shipped and its ore rock spelling the same name. An entry the build contradicts, and a count
    of the family's pictures other than the munchers', are problems."""

    files = Section(AssetRecord, "_assets")
    foods: OreMunchFoodRepo
    monsters: MonsterRepo
    place = Place("Ore Muncher")

    def build(self) -> None:
        names = override_file(OreMuncherNamesFile)
        shipped = {file_stem(record.id) for record in self.files.values()}
        munchers = {food.muncher for _key, food in self.foods.items()}
        family = {stem for stem in shipped if stem.startswith(names.family)}
        if names.family and len(family) != len(munchers):
            self.version.problem(f"ore_muncher_names: {len(family)} {names.family} pictures for {len(munchers)} munchers")
        for entry in names.muncher:
            if self._agrees(entry, shipped):
                self.add(str(entry.index), OreMuncherName(muncher=entry.index, name=entry.name))

    def _agrees(self, entry: OreMuncherNamesMuncher, shipped: set[str]) -> bool:
        """Whether the build ships the entry's picture and its rock spells its name; a problem where not."""
        rock = self.monsters.get(entry.monster)
        if file_stem(entry.picture) not in shipped:
            self.version.problem(f"ore_muncher_names: muncher {entry.index}'s picture {entry.picture} is not shipped")
        elif rock is None or rock.name != entry.name:
            self.version.problem(f"ore_muncher_names: {entry.monster} does not spell muncher {entry.index}'s {entry.name}")
        else:
            return True
        return False


class OreMuncherListRepo(Repository[OreMuncher]):
    """Each Ore Muncher with a food, by its number from 0."""

    foods: OreMunchFoodRepo
    place = Place("Ore Muncher")

    def build(self) -> None:
        for muncher in sorted({food.muncher for _key, food in self.foods.items()}):
            self.add(str(muncher), OreMuncher(muncher=muncher))


class OreMuncherRepoRow(OreMuncher):
    """A muncher with the name its picture spells (``overrides/names/ore_muncher_names``); no name where
    the build contradicts that file."""

    name: ShippedName = None


class OreMuncherRepo(Combined[OreMuncherRepoRow]):
    """Each Ore Muncher with the name its picture spells, where the build agrees with the entry."""

    primary = OreMuncherListRepo
    joins = (Join(OreMuncherNameRepo, drop=("muncher",)),)


class OreMuncherFirstRepo(Repository[OreMuncherRepoRow]):
    """The first Ore Muncher alone: the one whose rank `FIRST_RANK` names, for the EXP table."""

    munchers: OreMuncherRepo
    place = Place("Ore Muncher", plumbing=True)

    def build(self) -> None:
        for key, one in self.munchers.items():
            if one.muncher == 0:
                self.add(key, one)


class OreMuncherExpRepo(SteppedRepo):
    """`ExpReq` with the muncher's rank at each step: the EXP it needs there to reach the next."""

    place = Place("Ore Muncher", plumbing=True)
    declared = Rule(ORE_MUNCH_RULES, "ExpReq", over=OreMuncherFirstRepo, args=("muncher", "muncher"), field=FIRST_RANK,
                    mode=Mode.STEPPED)


class OreMuncherExpCalculatorRepo(Repository[OreMuncherExpFormula]):
    """One row, ``rank``: `ExpReq` written in the page's ``rank``. None on a build without it."""

    place = Place("Ore Muncher", plumbing=True)

    def build(self) -> None:
        if self.fact(ORE_MUNCH_RULES) is None:
            return
        self.add(ONLY, OreMuncherExpFormula(exp=RuleFormula(fact=ORE_MUNCH_RULES.name, rule="ExpReq", arguments=[0, 0])))

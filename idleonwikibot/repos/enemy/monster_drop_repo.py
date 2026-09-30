"""What each monster drops."""

from __future__ import annotations

from idleonwikibot.models.enemy.drop import Drop
from idleonwikibot.models.enemy.enemy_rules import NinjaHatRule
from idleonwikibot.models.enemy.enemy_table import EnemyTable
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.enemy.drop_table_repo import drop_from_row
from idleonwikibot.repos.enemy.enemy_rules_repo import EnemyRulesRepo
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.overrides import drop_inserts
from idleonwikibot.repos.world6.jade_emporium_upgrade_repo import JadeEmporiumUpgradeRepo
from idleonwikibot.repos.world6.sneaking_item_repo import SneakingItemRepo


class MonsterDropRepo(Repository[EnemyTable]):
    """``MonsterDrops``, plus the drops the engine splices onto monsters.

    Eight come from `overrides/tables/drop_inserts.toml`: the two boss crystals
    at all three difficulties and the two DNA guns. **All three difficulties
    drop the crystal**: the engine picks the monster by difficulty first and
    splices afterwards, so attaching each crystal to the easiest difficulty
    alone carries four of the eight.

    Fifteen are read from the game: the Ninja Castle hats (`EnemyRules`'s
    ``ninja_hats``), each spliced onto the World 6 monster that
    ``RANDOlist[monster_list]`` names for it, gated on the Jade Emporium
    upgrade and on the hat having been found.
    """

    sections = ("MonsterDrops",)
    category = "Enemies"
    names_from = NameSource.MONSTER

    rules: EnemyRulesRepo

    def build(self) -> None:
        tables: dict[str, EnemyTable] = {}
        for monster, rows in self.section().items():
            drops = []
            for index, row in enumerate(rows):
                try:
                    drops.append(drop_from_row(row))
                except ValueError as error:
                    self.version.problem(f"MonsterDrops[{monster}][{index}]: {error}")
            table = EnemyTable(monster=monster, drops=drops)
            tables[monster] = table
            self.add(monster, table)
        self._insert_missing(tables)
        self._insert_hats(tables)

    def _insert_missing(self, tables: dict[str, EnemyTable]) -> None:
        """Add the drops the engine splices on after load.

        The crystals are guaranteed and go to the front, where a player sees
        them; the two recipes go second from the end, which is where the engine
        splices them.
        """
        for insert in drop_inserts():
            if not insert.monster:
                continue
            table = tables.get(insert.monster)
            if table is None:
                self.version.problem(
                    f"overrides/tables/drop_inserts.toml adds {insert.item!r} to "
                    f"{insert.monster!r}, which MonsterDrops does not have"
                )
                continue
            drop = Drop.of(
                item=insert.item,
                chance=insert.chance,
                quantity=insert.quantity,
                quest_link=insert.condition or None,
            )
            if insert.chance >= 1:
                table.drops.insert(0, drop)
            else:
                table.drops.insert(max(len(table.drops) - 1, 0), drop)

    def _insert_hats(self, tables: dict[str, EnemyTable]) -> None:
        """Splice each Ninja Castle hat onto its monster, as the engine does.

        Second from the end, matching the engine's ``splice(length - 1, 0, ...)``.
        A build without the rule or without the list gets no hats, and says why
        only where the rule exists and the list does not.
        """
        found = self.rules.rules()
        if found is None:
            return
        rule = found.ninja_hats
        # Loaded here rather than declared: a build or a test holding only
        # `MonsterDrops` has no hat rule and never needs these sections.
        needed = (RandoListRepo, JadeEmporiumUpgradeRepo, SneakingItemRepo)
        missing = [
            name for repo in needed for name in repo.sections
            if not self.version.has_section(name)
        ]
        if missing:
            self.version.problem(f"The ninja hats need {missing}, which this build lacks")
            return
        upgrades = [str(one.name) for one in JadeEmporiumUpgradeRepo.load(self.version).as_list]
        hats = SneakingItemRepo.load(self.version)
        ordered = RandoListRepo.load(self.version).as_list
        if rule.monster_list >= len(ordered):
            self.version.problem(
                f"RANDOlist holds {len(ordered)} lists; the ninja hats name list "
                f"{rule.monster_list}"
            )
            return
        monsters = ordered[rule.monster_list].elements
        for index in range(rule.count):
            if index >= len(monsters):
                self.version.problem(
                    f"RANDOlist[{rule.monster_list}] names {len(monsters)} monsters; "
                    f"hat {index} has none"
                )
                continue
            table = tables.get(monsters[index])
            if table is None:
                self.version.problem(
                    f"Ninja hat {rule.item(index)} goes to {monsters[index]!r}, "
                    f"which MonsterDrops does not have"
                )
                continue
            table.drops.insert(
                max(len(table.drops) - 1, 0),
                Drop.of(
                    item=rule.item(index),
                    chance=rule.chance(index),
                    quantity=rule.quantity,
                    quest_link=_hat_condition(rule, index, upgrades, hats),
                ),
            )


def _hat_condition(
    rule: NinjaHatRule, index: int, upgrades: list[str], hats: SneakingItemRepo
) -> str:
    """What gates hat ``index``, by the names the game gives both halves."""
    upgrade = (
        upgrades[rule.emporium_bonus]
        if rule.emporium_bonus < len(upgrades)
        else f"Jade Emporium upgrade {rule.emporium_bonus}"
    )
    hat = hats.get(rule.owned(index))
    found = str(hat.name) if hat is not None else rule.owned(index)
    return f"({upgrade}, and the {found} found in the Ninja Castle)"

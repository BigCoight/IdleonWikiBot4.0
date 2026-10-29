"""What each monster drops."""

from __future__ import annotations

from idleonwikibot.facts.enemies.bosses.boss_rules import BOSS_RULES
from idleonwikibot.facts.enemies.enemy_rules import ENEMY_RULES
from idleonwikibot.models._core.plain_values import TextRows
from idleonwikibot.models.enemies.bosses.boss_rules import KillSplice
from idleonwikibot.models.enemies.drop import Drop
from idleonwikibot.models.enemies.enemy_rules import NinjaHatRule
from idleonwikibot.models.enemies.enemy_table import EnemyTable
from idleonwikibot.models.enemies.numbers import positional
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import bosses, difficulties, drop_inserts
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
    TaskShopUpgradeRepo,
)
from idleonwikibot.repos.enemies.drop_table_repo import drop_from_row
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_upgrade_repo import (
    JadeEmporiumUpgradeRepo,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_item_repo import SneakingItemRepo


class MonsterDropRepo(Repository[EnemyTable]):
    """``MonsterDrops``, plus the drops the engine splices onto monsters.

    Two come from `overrides/tables/drop_inserts.toml`: the DNA guns.

    Fifteen are read from the game: the Ninja Castle hats (`EnemyRules`'s
    ``ninja_hats``), each spliced onto the World 6 monster that
    ``RANDOlist[monster_list]`` names for it, gated on the Jade Emporium
    upgrade and on the hat having been found.

    **A boss monster holds what its kill rolls** (`BossRules`' ``kills``). The
    kill handler picks the list by difficulty, which is the fought monster's
    own except for the Emperor, whose kill rolls ``Boss6``: ``Boss6A`` holds
    that list, and ``Boss6``, ``Boss6B`` and ``Boss6C``, which no fight rolls,
    are left out. Each kill's splices follow: its crystal at the front, and the
    merit-gated items at the end, at merit level 1.
    """

    drops_of = KeyedSection(TextRows, "MonsterDrops")
    columns_from = "MonsterDrops"
    place = Place("Enemies")
    names_from = NameSource.MONSTER


    def build(self) -> None:
        tables: dict[str, EnemyTable] = {}
        for monster, rows in self.drops_of.items():
            drops = []
            for index, row in enumerate(rows.values):
                try:
                    drops.append(drop_from_row(row))
                except ValueError as error:
                    self.version.problem(f"MonsterDrops[{monster}][{index}]: {error}")
            tables[monster] = EnemyTable(monster=monster, drops=drops)
        for monster in self._boss_kills(tables):
            del tables[monster]
        for monster, table in tables.items():
            self.add(monster, table)
        self._insert_missing(tables)
        self._insert_hats(tables)

    def _boss_kills(self, tables: dict[str, EnemyTable]) -> set[str]:
        """Give each fought boss monster what its kill rolls and splices.

        Returns the lists no fight rolls, for the caller to leave out. A build
        without the rules keeps ``MonsterDrops`` as it is.
        """
        found = self.fact(BOSS_RULES)
        if found is None:
            return set()
        merits = TaskShopUpgradeRepo.load(self.version) if self.version.has_section("TaskShopDesc") else None
        letters = difficulties()
        unrolled: set[str] = set()
        for fight in found.fights:
            if fight.boss >= len(bosses()):
                continue
            prefix = bosses()[fight.boss]
            fought = [f"{prefix}{letter}" for letter in letters[:fight.difficulties]]
            unrolled |= {f"{prefix}{letter}" for letter in letters[fight.difficulties:]}
            for difficulty, monster in enumerate(fought):
                handled = found.kill(monster) or next(
                    ((one, difficulty) for one in found.kills
                     if len(one.monsters) == len(fought) and one.monsters[difficulty].startswith(prefix)),
                    None,
                )
                if handled is None:
                    self.version.problem(f"No boss kill handler rolls {monster}")
                    continue
                kill, at = handled
                rolled = kill.monsters[at]
                if rolled != monster:
                    if rolled not in tables:
                        self.version.problem(f"{monster}'s kill rolls {rolled}, which MonsterDrops does not have")
                        continue
                    tables[monster] = EnemyTable(monster=monster, drops=list(tables[rolled].drops))
                    unrolled.add(rolled)
                table = tables.get(monster)
                if table is None:
                    self.version.problem(f"The boss monster {monster} has no MonsterDrops list")
                    continue
                for splice in kill.splices:
                    self._splice(table, splice, merits)
        return {one for one in unrolled if one in tables}

    def _splice(self, table: EnemyTable, splice: KillSplice, merits: TaskShopUpgradeRepo | None) -> None:
        """One kill splice: a guaranteed item to the front, a merit-gated one to the end."""
        if splice.merit is None:
            table.drops.insert(0, Drop.of(item=splice.item, chance=1, quantity=splice.quantity))
            return
        merit = merits.get(f"{splice.merit.world}:{splice.merit.index}") if merits is not None else None
        if merit is not None and not splice.merit.reachable(int(merit.max_level)):
            return
        name = str(merit.description_1).split(".")[0] if merit is not None else (
            f"merit {splice.merit.world}:{splice.merit.index}")
        per = positional(splice.merit.per)
        condition = f"(Merit: {name}, 1/{per} per level"
        if splice.below is not None:
            # The counter rises by 4 for each boss fight entered at a door.
            condition += f"; the first {positional(float(splice.below.limit) / 4)} boss fights"
        table.drops.append(Drop.of(item=splice.item, chance=1 / float(splice.merit.per),
                                   quantity=splice.quantity, quest_link=condition + ")"))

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
        found = self.fact(ENEMY_RULES)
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

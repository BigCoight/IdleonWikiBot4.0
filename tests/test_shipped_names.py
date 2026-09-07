"""Resolving an internal id to the display name the game already ships.

The tests that matter here are the ones about the *namespace*. Getting the join
right is easy; getting it right for the 52 ids that exist in both tables and mean
different things is the whole job, and getting it wrong produces a real name from
the wrong table -- which reads as an answer.
"""

from __future__ import annotations

import inspect
import json
import pathlib
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.card.card_repo import CardRepo
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.misc.companion_repo import CompanionRepo
from idleonwikibot.repos.misc.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.names import NameSource, ShippedNames
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.version import Version


def monster(name: str) -> dict[str, object]:
    """A complete `MonsterDefinitions` entry. `MonsterRepo` validates every
    field, so a partial one is skipped and the namespace comes out empty."""
    return {
        "Name": name, "AFKtype": "Fighting", "MonsterFace": "0",
        "MonsterOffsetX": "0", "MonsterOffsetY": "0", "HeightOfMonster": "0",
        "MonsterMoving": "0", "MovingFrame": "0", "DeathFrame": "0",
        "RespawnTime": "1", "MonsterHPTotal": "1", "Type": "a",
        "SpecialType": "b", "ExpGiven": "1", "ExpType": "0", "Defence": "0",
        "MoveSPEED": "1", "Damages": [1],
    }


#: One monster and one item that share an id, which is the case under test.
MONSTERS = {
    "Copper": monster("Copper"),
    "babaMummy": monster("King_Doot"),
}

ITEMS = {
    "Copper": {"common": {"displayName": "Copper_Ore", "sellPrice": "3",
                          "typeGen": "bOre", "ID": "0", "Type": "ORE",
                          "lvReqToCraft": "0"}},
    "TrapBoxSet1": {"common": {"displayName": "Cardboard_Traps", "sellPrice": "1",
                               "typeGen": "aTrap", "ID": "1", "Type": "TRAP",
                               "lvReqToCraft": "0"}},
}


def write(directory: Path, **sections: object) -> None:
    for name, payload in sections.items():
        directory.joinpath(f"{name.replace('__', '.')}.json").write_text(
            json.dumps(payload), encoding="utf-8"
        )


BuildVersion = Callable[..., Version]


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    def make(**sections: object) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        write(directory, **sections)
        return Version("1.00", tmp_path)

    return make


@pytest.fixture
def both(build: BuildVersion) -> Version:
    return build(
        scripts__MonsterDefinitions=MONSTERS,
        scripts__ItemDefinitions=ITEMS,
    )


class TestNamespaces:
    def test_the_same_id_resolves_differently_in_each_namespace(
        self, both: Version
    ) -> None:
        # `Copper` is a mining node and an ore, and the two have different names.
        # 52 ids are like this. A flat map over both tables would pick whichever
        # table it read last -- silently, and on data that looks well behaved.
        names = ShippedNames.for_version(both)
        assert names.get(NameSource.MONSTER, "Copper") == "Copper"
        assert names.get(NameSource.ITEM, "Copper") == "Copper Ore"

    def test_a_namespace_never_falls_back_to_the_other(self, both: Version) -> None:
        # The failure this exists to prevent: six companions are monsters whose
        # ids are also gemstone items, so a fallback would name them after gems.
        names = ShippedNames.for_version(both)
        assert names.get(NameSource.ITEM, "babaMummy") is None
        assert names.get(NameSource.MONSTER, "TrapBoxSet1") is None

    def test_an_id_the_game_never_named_resolves_to_none(self, both: Version) -> None:
        # Not to the id itself. Repeating it back would hide a real gap behind
        # something that reads like an answer.
        assert ShippedNames.for_version(both).get(NameSource.ITEM, "shovel") is None

    def test_a_version_with_no_definition_tables_names_nothing(
        self, build: BuildVersion
    ) -> None:
        # Structural absence belongs to the version, not to whatever repository
        # happened to ask. An old capture with no `scripts.ItemDefinitions` must
        # still build every repository that opted in.
        names = ShippedNames.for_version(build(CompanionDB=[]))
        assert names.count(NameSource.ITEM) == 0
        assert names.get(NameSource.ITEM, "Copper") is None

    def test_the_table_is_built_once_per_version(self, both: Version) -> None:
        assert ShippedNames.for_version(both) is ShippedNames.for_version(both)


class TestOptIn:
    def test_a_repository_that_opts_in_gets_its_rows_named(
        self, build: BuildVersion
    ) -> None:
        version = build(
            scripts__MonsterDefinitions=MONSTERS,
            scripts__ItemDefinitions=ITEMS,
            CompanionDB=[["babaMummy", "d", "1", "0", "0", "0", "1", "2", "3", "4", "e", "5"]],
        )
        assert CompanionRepo.load(version).require("babaMummy").display_name == (
            "King Doot"
        )

    def test_a_companion_id_keeps_its_underscores(self, build: BuildVersion) -> None:
        # `Companion.id` was display text, which despaces, so `fm_frog` was keyed
        # as `fm frog` and matched nothing. Two companions were reported as
        # having no shipped name purely because of it.
        version = build(
            scripts__MonsterDefinitions={"fm_frog": monster("Abacus_Frog")},
            scripts__ItemDefinitions={},
            CompanionDB=[["fm_frog", "d", "1", "0", "0", "0", "1", "2", "3", "4", "e", "5"]],
        )
        row = CompanionRepo.load(version).require("fm_frog")
        assert row.id == "fm_frog"
        assert row.display_name == "Abacus Frog"

    def test_a_repository_that_does_not_opt_in_is_left_alone(self) -> None:
        # The two that already resolve their own names must stay untouched, and
        # so must every repository whose key is not an internal id at all.
        from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
        from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo

        assert MonsterRepo.names_from is None
        assert ItemDetailRepo.names_from is None

    def test_opting_in_without_somewhere_to_put_the_answer_raises(
        self, both: Version
    ) -> None:
        # Resolving into a model with no `display_name` would leave the export
        # exactly as it was and report success, which is the quiet failure this
        # project refuses. It is a code mistake, so it raises rather than warns.
        from idleonwikibot.models.common.component import Component

        class Nowhere(Repository[Component]):
            sections = ("CompanionDB",)
            names_from = NameSource.ITEM

            def build(self) -> None:
                self.add("Copper", Component(item="Copper", quantity=1))

        with pytest.raises(TypeError, match="no `display_name` field"):
            Nowhere(both).build()


class TestEveryOptInIsCoherent:
    def test_each_opted_in_model_can_hold_a_name(self) -> None:
        # Pins the pair. The opt-in is two lines in two files -- a field on the
        # model and a namespace on the repository -- and adding one without the
        # other is the obvious way to get this wrong.
        from idleonwikibot.repos.registry import all_repositories

        for repo_cls in all_repositories():
            if repo_cls.names_from is None:
                continue
            fields = repo_cls.model_class().model_fields
            assert "display_name" in fields, repo_cls.__name__

    def test_the_namespace_matches_what_the_repository_is_about(self) -> None:
        # A cheap guard against the 52-id trap reaching a new repository: a
        # repository of monsters asking the item namespace would resolve, and
        # resolve wrongly, on exactly those ids.
        from idleonwikibot.repos.registry import all_repositories

        expected = {
            "CompanionRepo": NameSource.MONSTER,
            "EnemyTableRepo": NameSource.MONSTER,
            "EnemyNavRepo": NameSource.MONSTER,
            "MapDataRepo": NameSource.MONSTER,
            "DungeonEnemyRepo": NameSource.MONSTER,
            "BossDetailRepo": NameSource.MONSTER,
            # A pet is bred from a monster, so `mushG` here is the Green
            # Mushroom and not the item of the same internal name.
            "PetStatRepo": NameSource.MONSTER,
            # The aggregator over five monster-keyed repositories.
            "EnemyRepo": NameSource.MONSTER,
            # Both are lists of monsters the game names by registration key.
            "DeathNoteRepo": NameSource.MONSTER,
            "RiftMonsterRepo": NameSource.MONSTER,
        }
        for repo_cls in all_repositories():
            if repo_cls.names_from is None:
                continue
            want = expected.get(repo_cls.__name__, NameSource.ITEM)
            assert repo_cls.names_from is want, repo_cls.__name__


class TestTheResolverIsNotCircular:
    """`CardRepo` reads the raw shipped names, and must keep doing so."""

    def test_the_card_repository_does_not_ask_the_resolver(self) -> None:
        # A card of a resource type is named after an *item*, so `CardRepo` asks
        # for an item name -- and `DisplayNameRepo` asks `CardRepo` for the 278
        # names the item table calls `DONTFILL`. Point `CardRepo` at the
        # resolver and the two wait on each other. Measured before this guard
        # existed: `DependencyCycle: SpecificItemRepo -> CardRepo ->
        # SpecificItemRepo`.
        source = pathlib.Path(inspect.getfile(CardRepo)).read_text(encoding="utf-8")
        assert "ShippedNames" in source
        assert "DisplayNameRepo" not in source
        assert CardRepo.names_from is None

    def test_the_resolvers_own_sources_name_themselves(self) -> None:
        # The same rule for the other three. Any of them opting in would ask the
        # resolver to build itself.
        for repo_cls in (ItemDetailRepo, MonsterRepo, CardRepo, NpcRepo):
            assert repo_cls.names_from is None, repo_cls.__name__

    def test_every_namespace_the_hook_can_ask_for_is_resolved(self) -> None:
        # A repository may name any member of `NameSource`, so the resolver has
        # to fill all of them. A namespace added without a source here would
        # resolve to None on every row rather than failing.
        source = pathlib.Path(inspect.getfile(DisplayNameRepo)).read_text(
            encoding="utf-8"
        )
        for member in NameSource:
            assert f"NameSource.{member.name}" in source, member.name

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

from idleonwikibot.models.plumbing.text.display_name import DecidedBy
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.world_7.spelunking.spelunking_haul_repo import SpelunkingHaulRepo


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


def resolver(version: Version) -> DisplayNameRepo:
    """The one thing that resolves a name, built the way anything else gets it."""
    found: DisplayNameRepo = Loader.for_version(version).get(DisplayNameRepo)
    return found


class TestNamespaces:
    def test_the_same_id_resolves_differently_in_each_namespace(
        self, both: Version
    ) -> None:
        # `Copper` is a mining node and an ore, and the two have different names.
        # 52 ids are like this. A flat map over both tables would pick whichever
        # table it read last -- silently, and on data that looks well behaved.
        names = resolver(both)
        assert names.resolved(NameSource.MONSTER, "Copper") == "Copper"
        assert names.resolved(NameSource.ITEM, "Copper") == "Copper Ore"

    def test_a_namespace_never_falls_back_to_the_other(self, both: Version) -> None:
        # The failure this exists to prevent: six companions are monsters whose
        # ids are also gemstone items, so a fallback would name them after gems.
        names = resolver(both)
        assert names.resolved(NameSource.ITEM, "babaMummy") is None
        assert names.resolved(NameSource.MONSTER, "TrapBoxSet1") is None

    def test_an_id_the_game_never_named_resolves_to_none(self, both: Version) -> None:
        # Not to the id itself. Repeating it back would hide a real gap behind
        # something that reads like an answer.
        assert resolver(both).resolved(NameSource.ITEM, "shovel") is None

    def test_a_version_with_no_definition_tables_names_nothing(
        self, build: BuildVersion
    ) -> None:
        # Structural absence belongs to the version, not to whatever repository
        # happened to ask. An old capture with no `scripts.ItemDefinitions` must
        # still build every repository that opted in.
        names = resolver(build(CompanionDB=[]))
        assert names.count(NameSource.ITEM) == 0
        assert names.resolved(NameSource.ITEM, "Copper") is None

    def test_the_table_is_built_once_per_version(self, both: Version) -> None:
        assert resolver(both) is resolver(both)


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
        from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
        from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo

        assert MonsterRepo.names_from is None
        assert ItemDetailRepo.names_from is None

    def test_opting_in_without_somewhere_to_put_the_answer_raises(
        self, both: Version
    ) -> None:
        # Resolving into a model with no `display_name` would leave the export
        # exactly as it was and report success, which is the quiet failure this
        # project refuses. It is a code mistake, so it raises rather than warns.
        from idleonwikibot.models._core.common.component import Component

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
        from idleonwikibot.repos._core.registry import all_repositories

        for repo_cls in all_repositories():
            if repo_cls.names_from is None:
                continue
            fields = repo_cls.model_class().model_fields
            assert "display_name" in fields, repo_cls.__name__

    def test_the_namespace_matches_what_the_repository_is_about(self) -> None:
        # A cheap guard against the 52-id trap reaching a new repository: a
        # repository of monsters asking the item namespace would resolve, and
        # resolve wrongly, on exactly those ids.
        from idleonwikibot.repos._core.registry import all_repositories

        expected = {
            "CompanionRepo": NameSource.MONSTER,
            "MonsterDropRepo": NameSource.MONSTER,
            "EnemyNavRepo": NameSource.MONSTER,
            "MonsterMapRepo": NameSource.MONSTER,
            "DungeonEnemyRepo": NameSource.MONSTER,
            "BossDetailRepo": NameSource.MONSTER,
            # A pet is bred from a monster, so `mushG` here is the Green
            # Mushroom and not the item of the same internal name.
            "BreedingPetStatRepo": NameSource.MONSTER,
            # The aggregator over five monster-keyed repositories.
            "EnemyRepo": NameSource.MONSTER,
            # Both are lists of monsters the game names by registration key.
            "DeathNoteMonsterRepo": NameSource.MONSTER,
            "RiftMonsterRepo": NameSource.MONSTER,
            # Keyed by the card's own id, which is neither an item id nor a
            # monster's registration key. The same card is in the item namespace
            # too, as `CardsA0`.
            "CardRepo": NameSource.CARD,
        }
        for repo_cls in all_repositories():
            if repo_cls.names_from is None:
                continue
            want = expected.get(repo_cls.__name__, NameSource.ITEM)
            assert repo_cls.names_from is want, repo_cls.__name__


class TestTheResolverIsNotCircular:
    """The naming runs one way: `CardRepo` is named, and does no naming."""

    def test_the_resolver_does_not_read_the_card_repository(self) -> None:
        # This is the whole reason the resolver reads `CardStuff` itself. A card
        # of a resource type is named after an *item*, so `CardRepo` asks for an
        # item name -- and if the resolver asked `CardRepo` for the card list,
        # the two would wait on each other. Measured, when it did:
        # `DependencyCycle: SpecificItemRepo -> CardRepo -> SpecificItemRepo`.
        source = pathlib.Path(inspect.getfile(DisplayNameRepo)).read_text(
            encoding="utf-8"
        )
        assert "CardStuff" in source
        # The prose says `CardRepo` often, explaining why it is not read. What
        # must not appear is the import: no import, no dependency, no cycle.
        assert "from idleonwikibot.repos.card" not in source

    def test_the_resolvers_own_sources_name_themselves(self) -> None:
        # A source of the resolver cannot be named by it: opting in would ask
        # the resolver to build itself. `CardRepo` is deliberately not in this
        # list -- the resolver reads its section, never the repository, so it is
        # named like anything else.
        for repo_cls in (ItemDetailRepo, MonsterRepo, NpcRepo):
            assert repo_cls.names_from is None, repo_cls.__name__
        assert CardRepo.names_from is NameSource.CARD

    def test_every_namespace_the_hook_can_ask_for_is_resolved(self) -> None:
        # A repository may name any member of `NameSource`, so the resolver has
        # to fill all of them. A namespace added without a source here would
        # resolve to None on every row rather than failing.
        source = pathlib.Path(inspect.getfile(DisplayNameRepo)).read_text(
            encoding="utf-8"
        )
        for member in NameSource:
            assert f"NameSource.{member.name}" in source, member.name


def test_an_item_counted_from_a_spelunking_haul_takes_the_hauls_name(newest: Callable[[], Version]) -> None:
    version = newest()
    hauls = {str(haul.name) for _, haul in Loader.for_version(version).get(SpelunkingHaulRepo).items()}
    hauled = [row for _, row in resolver(version).items() if row.decided_by == DecidedBy.HAUL]
    assert hauled
    assert {row.display_name for row in hauled} <= hauls

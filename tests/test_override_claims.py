"""Hand claims about the game, checked on every build: a contradicted claim is a problem the build reports."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.override_row import OverrideFile
from idleonwikibot.models.overrides.sprites.sprite_groups import SpriteGroupsFile
from idleonwikibot.models.overrides.tables.drop_inserts import DropInsertsFile
from idleonwikibot.models.overrides.tables.enemy_pages import EnemyPagesFile
from idleonwikibot.models.overrides.tables.hole_tables import HoleTablesFile
from idleonwikibot.repos._core import overrides
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.cards import card_repo
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.cards.card_sets.card_set_repo import CardSetRepo
from idleonwikibot.repos.general.maps import map_repo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.world_5.sailing import sailing_island_repo
from idleonwikibot.repos.world_5.sailing.sailing_island_repo import SailingIslandRepo
from idleonwikibot.repos.world_5.the_caverns.the_harp.harp_note_repo import HarpNoteRepo

#: Each test runs the repositories of a whole build (about eight seconds for the skilling nodes alone).
pytestmark = pytest.mark.archive


def _problems(version: Version, repository: str) -> list[str]:
    return version.problems_by_repository().get(repository, [])


def test_contradicts_no_claim(cut: Callable[..., Version]) -> None:
    version = cut()
    source = Source.for_version(version)
    source.repo(CardSetRepo)
    source.repo(SailingIslandRepo)
    source.repo(MapRepo)
    source.repo(HarpNoteRepo)
    assert _problems(version, "CardSetRepo") == []
    assert not [one for one in _problems(version, "MapRepo") if "ignored_enemies" in one]
    assert _problems(version, "HarpNoteRepo") == []
    assert not [one for one in _problems(version, "SailingIslandRepo") if "sailing_islands" in one]


def test_a_set_with_a_bonus_past_the_card_groups_is_reported(
    cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch
) -> None:
    built = CardRepo.build

    def one_group_short(self: CardRepo) -> None:
        built(self)
        self.group_names = self.group_names[:-1]

    monkeypatch.setattr(CardRepo, "build", one_group_short)
    version = cut()
    Source.for_version(version).repo(CardSetRepo)
    assert any("carries a bonus" in one for one in _problems(version, "CardSetRepo"))


def test_a_group_whose_first_card_is_not_named_is_reported_and_shifts_no_other(
    cut: Callable[[], Version], monkeypatch: pytest.MonkeyPatch
) -> None:
    names = {first: name for first, name in overrides.card_sets().items() if name != "Bosses"}
    monkeypatch.setattr(card_repo, "card_sets", lambda: names)
    version = cut()
    cards = Source.for_version(version).repo(CardRepo)
    assert any("does not name" in one for one in _problems(version, "CardRepo"))
    assert "Bosses" not in cards.group_names and None in cards.group_names
    assert cards.group_names[cards.group_names.index(None) + 1] == "Event"


def test_an_island_past_the_names_is_reported(
    cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch
) -> None:
    held = overrides.load("sailing_islands")
    monkeypatch.setattr(sailing_island_repo, "load", lambda name: {"names": held["names"][:-2]})
    version = cut()
    Source.for_version(version).repo(SailingIslandRepo)
    assert any("sailing_islands names" in one for one in _problems(version, "SailingIslandRepo"))


def test_a_map_fought_for_an_ignored_enemy_is_reported(
    cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(map_repo, "ignored_enemies", lambda: frozenset({"mushG"}))
    version = cut()
    Source.for_version(version).repo(MapRepo)
    assert any("ignored_enemies" in one for one in _problems(version, "MapRepo"))


def test_harp_names_past_the_pictures_are_reported(
    cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch
) -> None:
    from idleonwikibot.repos.world_5.the_caverns.the_harp import harp_note_repo

    held = override_file(HoleTablesFile)
    extra = HoleTablesFile(harp_notes=[*held.harp_notes, "Extra Note"])
    monkeypatch.setattr(harp_note_repo, "override_file", lambda model: extra)
    version = cut()
    Source.for_version(version).repo(HarpNoteRepo)
    assert any("harp notes" in one for one in _problems(version, "HarpNoteRepo"))


def test_builds_agree_on_the_maps_per_world(extracted: Callable[[str], Version]) -> None:
    for label in ("1.22", "1.23"):
        version = extracted(label)
        Source.for_version(version).repo(map_repo.MapRepo)
        assert not [one for one in _problems(version, "MapRepo") if "maps a world" in one]


def test_no_build_contradicts_a_recorded_index(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki import override_claims

    assert override_claims.index_claims(extracted("1.23")) == []


def test_a_moved_entry_is_reported(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki import override_claims
    from idleonwikibot.repos._core.overrides import SectionIndex

    version = extracted("1.23")
    moved = SectionIndex("HolesInfo", 21, "SedimentMax", "content", first="not the first")
    from unittest import mock

    with mock.patch.object(override_claims, "section_index_names", lambda: (moved,)):
        assert any("starts with" in one for one in override_claims.index_claims(version))


def test_no_build_contradicts_a_sentinel(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki import override_claims

    for label in ("1.22", "1.23"):
        assert override_claims.sentinel_claims(extracted(label)) == []


def test_a_real_value_past_the_threshold_is_reported(extracted: Callable[[str], Version]) -> None:
    from unittest import mock

    from idleonwikibot.core.tools.checks.constants_scan import Declared
    from idleonwikibot.core.wiki import override_claims

    entry = Declared(
        kind="game-claim", check="SENTINEL",
        repo="idleonwikibot.repos.world_6.grimoire.grimoire_upgrade_repo:GrimoireUpgradeRepo",
        field="max_level", sentinels=(12,),
    )
    key = "idleonwikibot.overrides.constants.world_6.grimoire:NO_HIGHEST_LEVEL"
    with mock.patch.object(override_claims, "declared", lambda: {key: entry}):
        assert override_claims.sentinel_claims(extracted("1.23"))


def test_no_build_contradicts_a_hand_table(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki import override_claims

    for label in ("1.22", "1.23"):
        assert override_claims.table_claims(extracted(label)) == []


def test_a_name_the_build_lacks_is_reported(extracted: Callable[[str], Version]) -> None:
    from unittest import mock

    from idleonwikibot.core.wiki import override_claims

    real = override_file
    fake = DropInsertsFile.of({"bundle": "", "insert": [{"table": "DropTable1", "item": "NoSuchItem", "chance": 1,
                                                         "quantity": 1, "evidence": "invented"}]})

    def read[F: OverrideFile](model: type[F]) -> F:
        return fake if isinstance(fake, model) else real(model)

    with mock.patch.object(override_claims, "override_file", read):
        assert any("NoSuchItem" in one for one in override_claims.table_claims(extracted("1.23")))


def test_a_monster_the_build_lacks_is_reported(cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch) -> None:
    from idleonwikibot.core.wiki import override_claims

    real = override_file
    invented: list[OverrideFile] = [EnemyPagesFile.of({"page": [{"monster": "notAMonster", "title": "Nothing"}]}),
                                    SpriteGroupsFile.of({"group": [{"name": "None", "monsters": ["alsoNotAMonster"]}]})]

    def read[F: OverrideFile](model: type[F]) -> F:
        return next((one for one in invented if isinstance(one, model)), None) or real(model)

    monkeypatch.setattr(override_claims, "override_file", read)
    found = override_claims.table_claims(cut())
    assert "enemy_pages: notAMonster is not a monster of the build" in found
    assert "sprite_groups: alsoNotAMonster is not a monster of the build" in found


def test_a_rename_for_a_name_nothing_else_holds_is_reported(
    cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch
) -> None:
    from idleonwikibot.core.wiki import override_claims

    version = cut()
    names = Source.for_version(version).repo(DisplayNameRepo)
    lone = next(key for key, row in names.items() if key.startswith("item:")
                and sum(1 for _, other in names.items() if other.display_name == row.display_name) == 1)
    said = names.by_key[lone].display_name
    monkeypatch.setattr(override_claims, "wiki_names", lambda: {lone: f"{said} (Event)"})
    assert override_claims.rename_claims(version) == [
        f"item_tables wiki_names: {lone} is titled '{said} (Event)' for '{said}', which nothing else is called"
    ]

    # Another title altogether is reported on an item, and is a spelled-out name on an NPC.
    npc = next(key for key, row in names.items() if key.startswith("npc:")
               and sum(1 for _, other in names.items() if other.display_name == row.display_name) == 1)
    monkeypatch.setattr(override_claims, "wiki_names", lambda: {lone: "Another Name VI", npc: "A Longer Name"})
    assert override_claims.rename_claims(version) == [
        f"item_tables wiki_names: {lone} is titled 'Another Name VI' for '{said}', which nothing else is called"
    ]

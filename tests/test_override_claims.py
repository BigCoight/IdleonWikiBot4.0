"""Hand claims about the game, checked on every build: a contradicted claim is a problem the build reports."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.misc import card_set_repo, map_repo
from idleonwikibot.repos.misc.card_set_repo import CardSetRepo
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world5 import sailing_island_repo
from idleonwikibot.repos.world5.hole.harp_note_repo import HarpNoteRepo
from idleonwikibot.repos.world5.sailing_island_repo import SailingIslandRepo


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


def test_a_set_with_a_bonus_past_the_names_is_reported(
    cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch
) -> None:
    names = card_set_repo.card_sets()
    monkeypatch.setattr(card_set_repo, "card_sets", lambda: names[:-1])
    version = cut()
    Source.for_version(version).repo(CardSetRepo)
    assert any("carries a bonus" in one for one in _problems(version, "CardSetRepo"))


def test_an_island_past_the_names_is_reported(
    cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch
) -> None:
    held = sailing_island_repo.load("sailing_islands")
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
    from idleonwikibot.repos.world5.hole import harp_note_repo

    held = harp_note_repo.load("hole_tables")
    monkeypatch.setattr(harp_note_repo, "load", lambda name: {"harp_notes": [*held["harp_notes"], "Extra Note"]})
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
    from idleonwikibot.repos.overrides import SectionIndex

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

    from idleonwikibot.core.wiki import override_claims

    entry = {
        "repo": "idleonwikibot.repos.misc.upgrades.grimoire_upgrade_repo:GrimoireUpgradeRepo",
        "field": "max_level",
        "sentinels": [12],
    }
    key = "idleonwikibot.subjects.grimoire:NO_HIGHEST_LEVEL"
    with mock.patch.object(override_claims, "declared", lambda: {key: entry}):
        assert override_claims.sentinel_claims(extracted("1.23"))


#: Hand files that say something about the game; each states what refuses it when a build contradicts it.
CLAIM_FILES = (
    "tables/drop_inserts", "tables/enemy_tables", "tables/flurbo_keychains", "tables/gem_shop",
    "tables/item_tables", "tables/killroy_room_upgrades", "tables/npc_heads", "tables/randolist",
    "tables/randolisto2", "tables/readouts", "tables/skill_drops", "tables/spelunking_chapters",
    "tables/talent_names", "names/royal_statue_names", "names/worship_totem_names",
    "tables/companion_groups",
)


@pytest.mark.parametrize("name", CLAIM_FILES)
def test_a_hand_file_says_what_checks_it(name: str) -> None:
    from idleonwikibot.paths import OVERRIDES_DIR

    first = (OVERRIDES_DIR / f"{name}.toml").read_text(encoding="utf-8").splitlines()[0]
    assert first.startswith(("# CHECKED BY: ", "# NOT CHECKABLE: ")), name


def test_no_build_contradicts_a_hand_table(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki import override_claims

    for label in ("1.22", "1.23"):
        assert override_claims.table_claims(extracted(label)) == []


def test_a_name_the_build_lacks_is_reported(extracted: Callable[[str], Version]) -> None:
    from unittest import mock

    from idleonwikibot.core.wiki import override_claims

    real = override_claims.load
    fake = {"insert": [{"table": "DropTable1", "item": "NoSuchItem"}]}
    with mock.patch.object(override_claims, "load", lambda n: fake if n == "drop_inserts" else real(n)):
        assert any("NoSuchItem" in one for one in override_claims.table_claims(extracted("1.23")))


def test_a_monster_the_build_lacks_is_reported(cut: Callable[..., Version], monkeypatch: pytest.MonkeyPatch) -> None:
    from idleonwikibot.core.wiki import override_claims

    real = override_claims.load
    invented = {"enemy_pages": {"page": [{"monster": "notAMonster", "title": "Nothing"}]},
                "sprite_groups": {"group": [{"name": "None", "monsters": ["alsoNotAMonster"]}]}}
    monkeypatch.setattr(override_claims, "load", lambda stem: invented.get(stem) or real(stem))
    found = override_claims.table_claims(cut())
    assert "enemy_pages: notAMonster is not a monster of the build" in found
    assert "sprite_groups: alsoNotAMonster is not a monster of the build" in found

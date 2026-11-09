"""Cape Vine's data page: every cape the vine takes, and its rules joined with the map that
unlocks them and the companion that adds to their count."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.effect_notes import LastOnlyNote
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.last_only import LastOnlyStats
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_4.cape_vine.cape_vine_page_views import CapeVineRulesView
from idleonwikibot.subjects.cape_vine import CapeVine, CapeVineMultipliers


def test_the_rules_join_the_unlock_map_and_the_companion(cut: Callable[[], Version]) -> None:
    rules = Source.for_version(cut()).repo(CapeVineRulesView).as_list
    assert [(one.unlock_map_name, one.companion_name, one.companion_bonus, one.companion_levelled) for one in rules] == [
        ("Frostbite Towndra", "Catherine", 10, 20)]
    assert [one.vine.unlock_map for one in rules] == [100]


def test_a_note_says_only_the_last_capes_stats_count(cut: Callable[[], Version]) -> None:
    source = Source.for_version(cut())
    (rules,) = source.repo(CapeVineRulesView).as_list
    assert rules.last_only == rules.vine.stats
    note = LastOnlyNote.of(rules, source).last_only_note
    assert note is not None and "only the last one" in note and "Weapon Power" in note
    assert LastOnlyNote.of(LastOnlyStats(), source).last_only_note is None


def test_each_vine_s_multiplier_is_a_formula_and_in_the_game_s_names(cut: Callable[[], Version]) -> None:
    source = Source.for_version(cut())
    (rules,) = source.repo(CapeVineRulesView).as_list
    shown = CapeVineMultipliers.of(rules, source)
    assert (shown.golden, shown.other) == ("1 + (L + cvCompanion) / 100", "0.25 * (1 + (L + cvCompanion) / 100)")
    assert (shown.golden_words, shown.other_words) == (
        "1 + (Capes deposited + Catherine) / 100", "0.25 * (1 + (Capes deposited + Catherine) / 100)")
    assert shown.last_only_note == LastOnlyNote.of(rules, source).last_only_note


def test_the_page_publishes_the_capes_and_the_rules() -> None:
    assert list(CapeVine.tables()) == ["capes"]
    assert list(CapeVine.page_values()) == ["rules"]

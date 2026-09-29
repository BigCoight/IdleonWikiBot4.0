"""A description is not a bonus, and the sweep must not read one as the other.

Everything here defends one line. A meal's `description` is "Do I smell
gratitude? Oh, no, that's colonialization..." and its effect is in `bonusText`;
fifty-two repositories have a description and no bonus field beside it, and only
somebody reading them says which kind each is. A sweep that read every
`description` in the export would publish jokes as upgrades and look thorough
doing it.
"""

from __future__ import annotations

from typing import Any, cast

import pytest

from idleonwikibot.core.bonuses.statements import (
    DERIVED,
    Statement,
    Sweep,
    _is_candidate,
    _read,
)
from idleonwikibot.core.bonuses.text import matchable, plain, words
from idleonwikibot.models.base import Model
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import (
    BonusShape,
    BonusVerdict,
    _bonus_field,
    bonus_fields,
    bonus_topics,
    wiki_bonus_tabs,
)


class _Row(Model):
    """A row shaped like a meal: a joke in one field, the effect in another."""

    name: str = ""
    description: str = ""
    bonus_text: str = ""


class _Rows:
    """Enough of a repository for `_read`, which only asks for its rows."""

    def __init__(self, rows: list[tuple[str, _Row]]) -> None:
        self._rows = rows

    def items(self) -> list[tuple[str, _Row]]:
        return list(self._rows)


def _sweep(rows: list[tuple[str, _Row]], repository: str) -> Sweep:
    found = Sweep()
    _read(cast(Repository[Any], _Rows(rows)), repository, bonus_fields(), found)
    return found


def test_a_flavour_field_contributes_no_bonus_text() -> None:
    # The whole task in one assertion. `CookingMealRepo.description` is a joke about
    # the food; reading it would put "Do I smell gratitude?" on a damage page.
    row = _Row(
        name="Turkey of Thank",
        description="Do I smell gratitude? Oh, no, that's colonialization...",
        bonus_text="+{% Total Damage",
    )
    found = _sweep([("Turkey of Thank", row)], "CookingMealRepo")
    assert [one.text for one in found.statements] == ["+{% Total Damage"]


def test_a_repository_whose_description_is_the_effect_is_read() -> None:
    # The mirror image, and why the file cannot be a rule about field names:
    # `AlchemyBubbleRepo` has no flavour field at all and its `description` is the bonus.
    assert bonus_fields()["AlchemyBubbleRepo", "description"].verdict is BonusVerdict.Effect
    assert bonus_fields()["CookingMealRepo", "description"].verdict is BonusVerdict.Flavour


def test_an_unclassified_field_is_reported_and_not_read() -> None:
    # A field nobody has decided about must not be swept up. The first run of
    # this sweep found sixteen, one of them `StarSignRepo.bonuses[]`.
    row = _Row(name="Thing", description="+{% Total Damage")
    found = _sweep([("Thing", row)], "NoSuchRepo")
    assert found.statements == []
    assert found.unclassified == {("NoSuchRepo", "description"): 1}


def test_a_field_that_only_identifies_a_row_is_not_asked_about() -> None:
    # A source's `reference` quotes the recipe it came from, markers and all.
    # Reporting those as unclassified bonus text would bury the real ones.
    assert not _is_candidate("sources[].reference", ["Recipe: +{% Damage"])
    assert _is_candidate("sources[].bonus", ["nothing marked here"])
    assert _is_candidate("whatever", ["+{% Damage"])


def test_every_effect_field_names_a_shape() -> None:
    for (repository, path), entry in bonus_fields().items():
        assert entry.reason.strip(), f"{repository}.{path} states no reason"
        assert entry.shape in BonusShape


def test_a_mixed_field_is_readable_and_an_effect_field_is_not_the_same_thing() -> None:
    # Mixed is read, because the lamp writes its wishes after a paragraph of the
    # genie declining them; what it costs is certainty, and the matcher pays it.
    mixed = bonus_fields()["LampWishRepo", "desc"]
    assert mixed.verdict is BonusVerdict.Mixed
    assert mixed.readable
    assert not mixed.states_effect


def test_a_half_written_entry_is_refused() -> None:
    with pytest.raises(ValueError):
        _bonus_field({"repository": "X", "path": "y", "verdict": "Effect"})
    with pytest.raises(ValueError):
        _bonus_field(
            {
                "repository": "X",
                "path": "y",
                "verdict": "Somethingelse",
                "shape": "prose",
                "rows": 1,
                "marked": 0,
                "reason": "because",
            }
        )
    with pytest.raises(ValueError):
        _bonus_field(
            {
                "repository": "X",
                "path": "y",
                "verdict": "Effect",
                "shape": "prose",
                "rows": 1,
                "marked": 0,
                "reason": "   ",
            }
        )


def test_the_index_is_not_swept_back_into_itself() -> None:
    # `StatBonusRepo` is built out of this sweep. Reading it back would be a
    # dependency cycle on one hand and the index reporting itself as
    # unclassified text on the other.
    assert "StatBonusRepo" in DERIVED


def test_every_marker_the_game_substitutes_is_taken_out_for_matching() -> None:
    # Counting `{` alone misses `BreedingUpgradeRepo.boostEffect` entirely, which is
    # twelve bonuses written with `}` and nothing else.
    # A marker becomes a space rather than nothing, so a line that ran two words
    # together around one does not come out as a single invented word.
    assert plain("+{% Mob Fighting Damage") == "+ % Mob Fighting Damage"
    assert plain("-}% Gene Boost Cost") == "- % Gene Boost Cost"
    assert plain("by [% faster") == "by % faster"
    assert plain("Boosts X by +{%. @ AFK Time: @ }") == "Boosts X by + %. AFK Time:"


def test_the_plus_sign_survives_because_a_prayer_also_takes_away() -> None:
    assert plain("-{% Skill EXP Gain").startswith("-")
    assert plain("+{% Skill EXP Gain").startswith("+")


def test_a_word_test_that_fires_on_grammar_groups_the_whole_export() -> None:
    # "more damage" and "more drop rate" share `more` and nothing else.
    assert "more" not in words("+{% more Daily Coral gained")
    assert "total" in words("+{% Total Damage")
    assert "dmg" in words("+30% Mob DMG for")


def test_a_short_phrase_matches_a_word_and_not_the_inside_of_one() -> None:
    assert " acc " in matchable("+{% Total Acc")
    assert " acc " not in matchable("+{% Total Accuracy")


def test_every_wiki_tab_names_a_topic_that_exists() -> None:
    # A tab checked against a topic nobody has written would report every one of
    # its entries as missing, which reads as a finding about the game.
    known = {topic.id for topic in bonus_topics()}
    for tab in wiki_bonus_tabs():
        assert tab.topic in known, f"{tab.tab} is checked against no topic"


def test_a_statement_keeps_the_games_wording_exactly() -> None:
    row = _Row(name="Croissant", bonus_text="+{% Mob Fighting Damage")
    found = _sweep([("Croissant", row)], "CookingMealRepo")
    one: Statement = found.statements[0]
    assert one.text == "+{% Mob Fighting Damage"
    assert one.shape is BonusShape.Prose

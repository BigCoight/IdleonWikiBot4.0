"""The grouping, and the two ways it can be wrong.

A bonus index can fail in one of two directions and only one of them is visible
from the inside. It can miss a row -- the wiki's *Pet Damage* tab lists a talent
whose own text says `Mob Power` and nothing about damage -- or it can swallow
one that does not belong, which is what happens the moment `shiny` is a phrase
of the breeding bonus: Trapping's Shiny Critters land on Breeding's page and the
page looks more complete for it.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.bonuses.match import (
    KEY_ROUTE,
    PHRASE_ROUTE,
    WORD_ROUTE,
    grants,
)
from idleonwikibot.core.bonuses.statements import Statement
from idleonwikibot.core.naming.verdicts import NOT_INDEPENDENT, STRONG, WEAK
from idleonwikibot.models.enums.bonus_route import BonusRoute
from idleonwikibot.repos.overrides import (
    BonusShape,
    BonusTopic,
    BonusVerdict,
    bonus_topics,
)

PET = BonusTopic(
    id="pet-damage",
    name="Pet Damage",
    group="Breeding",
    keys=("petdmg",),
    phrases=("mob fighting damage", "mob dmg", "mob damage"),
    reason="the game keys it PetDmg and writes Mob",
)

SHINY = BonusTopic(
    id="shiny-pets",
    name="Shiny Pet Chance and Speed",
    group="Breeding",
    keys=(),
    phrases=("shiny mob", "shiny pet", "shiny breed"),
    reason="the breeding shinies",
)


def _statement(
    text: str,
    *,
    repository: str = "CookingMealRepo",
    key: str = "Croissant",
    shape: BonusShape = BonusShape.Prose,
    verdict: BonusVerdict = BonusVerdict.Effect,
    path: str = "bonusText",
) -> Statement:
    return Statement(
        repository=repository,
        key=key,
        name=key,
        path=path,
        shape=shape,
        verdict=verdict,
        text=text,
    )


def test_the_games_word_and_the_players_word_reach_the_same_bonus() -> None:
    # The whole reconciliation. The game writes Mob, the player types Pet, and
    # a text search for "Pet Damage" across the entire export returns nothing.
    found = grants([_statement("+{% Mob Fighting Damage")], (PET,))
    assert [one.topic for one in found] == ["pet-damage"]
    assert found[0].text == "+{% Mob Fighting Damage"


def test_the_record_keeps_the_games_wording_and_never_the_topics() -> None:
    found = grants([_statement("+30% Mob DMG for")], (PET,))
    assert found[0].text == "+30% Mob DMG for"


def test_a_machine_key_finds_the_row_and_the_page_still_prints_prose() -> None:
    # The vial keyed `PetDmg` says `Mob Team Damage` in its own description and
    # never says pet. Printing `PetDmg` at a reader would tell them nothing.
    statements = [
        _statement(
            "PetDmg",
            repository="AlchemyBubbleRepo",
            key="Vials: ELECTROLYTE",
            shape=BonusShape.Key,
            path="bonusKey",
        ),
        _statement(
            "+{% Mob Team Damage",
            repository="AlchemyBubbleRepo",
            key="Vials: ELECTROLYTE",
            path="description",
        ),
    ]
    found = grants(statements, (PET,))
    assert len(found) == 1
    assert found[0].route is BonusRoute.Key
    assert found[0].text == "+{% Mob Team Damage"


def test_a_key_and_a_phrase_on_one_row_are_one_grant_and_not_corroboration() -> None:
    # They are not independent: the phrases were written by somebody reading the
    # rows the keys already reached. Scoring them as agreement would promote
    # every keyed row to the top band on one fact counted twice.
    statements = [
        _statement("PetDmg", shape=BonusShape.Key, path="bonusKey"),
        _statement("+{% Mob Fighting Damage"),
    ]
    found = grants(statements, (PET,))
    assert len(found) == 1
    assert found[0].confidence == STRONG
    assert frozenset({KEY_ROUTE, PHRASE_ROUTE}) in NOT_INDEPENDENT


def test_shiny_critters_do_not_land_on_the_breeding_shiny_page() -> None:
    # `shiny` is not a phrase of the breeding bonus, deliberately. Trapping has
    # Shiny Critters and Breeding has Shiny Mobs; twenty-odd rows of the first
    # would land on the second and the page would look more complete for it.
    critter = _statement(
        "+{% Shiny Critter Chance", repository="CardRepo", key="Froge Card"
    )
    assert grants([critter], (SHINY,)) == []
    mob = _statement(
        "+{% Faster Shiny Mob Lv Up Rate", repository="BreedingPetRepo", key="mushG"
    )
    assert [one.topic for one in grants([mob], (SHINY,))] == ["shiny-pets"]


def test_a_phrase_inside_a_mixed_field_is_a_proposal_and_is_not_exported() -> None:
    # The lamp's wishes come after a paragraph of the genie refusing them, so a
    # phrase found in one may be sitting in the half that grants nothing.
    one = _statement(
        "Uhh, sure, how about these bonuses: @ +}% Shiny Mob LV Up Rate",
        repository="LampWishRepo",
        key="World 4 Stuff",
        verdict=BonusVerdict.Mixed,
        path="desc",
    )
    found = grants([one], (SHINY,))
    assert found[0].confidence == WEAK
    assert not found[0].binds


def test_a_word_match_is_proposed_and_never_binds() -> None:
    one = _statement(
        "Increases your base damage by +{",
        repository="DungeonItemRepo",
        key="maxHp",
        path="description",
    )
    base = BonusTopic(
        id="base-damage",
        name="Base Damage",
        group="Combat",
        keys=(),
        phrases=("nothing that matches",),
        reason="a phrase that reaches nothing, so only the word route can fire",
    )
    found = grants([one], (base,))
    assert found[0].route is BonusRoute.Word
    assert found[0].confidence == WEAK
    assert not found[0].binds
    assert WORD_ROUTE


def test_a_one_word_name_never_fires_the_word_route() -> None:
    # "Total Damage" filtered to one word would ask only for `damage`, which
    # every damage line in the game has, and the page would be the export.
    single = BonusTopic(
        id="damage",
        name="Damage",
        group="Combat",
        keys=(),
        phrases=("nothing that matches",),
        reason="a name of one word",
    )
    one = _statement("+{% Total Damage")
    assert grants([one], (single,)) == []


def test_one_row_may_grant_two_bonuses() -> None:
    # `+{% Accuracy and Defence` is two bonuses and belongs on two pages. Judged
    # per row rather than per pairing, the two topics would read as two routes
    # contradicting each other about what the row is called.
    accuracy = BonusTopic(
        id="accuracy", name="Accuracy", group="Combat", keys=(), phrases=("accuracy",),
        reason="says accuracy",
    )
    defence = BonusTopic(
        id="defence", name="Defence", group="Combat", keys=(), phrases=("defence",),
        reason="says defence",
    )
    one = _statement("+{% Accuracy and Defence")
    found = grants([one], (accuracy, defence))
    assert sorted(grant.topic for grant in found) == ["accuracy", "defence"]
    assert all(grant.binds for grant in found)


def test_no_topic_is_written_that_nothing_can_reach() -> None:
    for topic in bonus_topics():
        assert topic.keys or topic.phrases, f"{topic.id} can be reached by nothing"
        assert topic.reason.strip(), f"{topic.id} states no reason"


def test_two_topics_may_not_share_an_id() -> None:
    ids = [topic.id for topic in bonus_topics()]
    assert len(ids) == len(set(ids))


def test_a_topic_phrase_is_written_in_lower_case_or_it_matches_nothing() -> None:
    # The haystack is lower-cased before the test, so an upper-case phrase can
    # never fire -- and would fail silently, as a bonus with no rows.
    for topic in bonus_topics():
        for phrase in topic.phrases:
            assert phrase == phrase.lower(), f"{topic.id}: {phrase!r}"


@pytest.mark.parametrize("route", list(BonusRoute))
def test_every_route_has_a_value_typescript_can_read(route: BonusRoute) -> None:
    assert isinstance(route.value, str)
    assert route.value.islower()

"""An event box's leaves sorted before folding: opening conditions, a replacing
prize, a once-per-account bonus, an override roll, spawns, and dead branches."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.subjects.events.box_rules import _rare, classify
from idleonwikibot.models.misc.event_box_outcome import BoxRarePrize, EventBoxOutcome


class Names:
    """The two names a classification asks for."""

    def enemy_name(self, internal: str) -> str:
        return {"sheepB": "Floofie", "snakeY": "Shell Snake"}.get(internal, internal)


def leaf(index: int, item: str | None, chance: float, **fields: Any) -> EventBoxOutcome:
    return EventBoxOutcome.model_validate(
        {
            "index": index,
            "box": "Quest42",
            "trigger": "EasterEgg",
            "opens_with": "_customEvent_OpenEventBox",
            "item": item,
            "chance": chance,
            "ranges": [
                {"draw_low": 1, "draw_high": 100, "whole": False, "start": 1, "stop": 48}
            ],
            **fields,
        }
    )


EARS = BoxRarePrize(
    item="EquipmentHats56",
    every=5,
    below=1000,
    one_in=3000,
    hits=19,
    base=500,
    step=3,
    floor=1,
    adds=1000,
)
CHANCE = "20>h.randomInt(1,0|Math.max(500-3*(c.asNumber(z)),1))"


def test_a_replacing_prizes_leaves_fold_back_to_one_row_at_the_whole_range() -> None:
    # Easter 2022's Egg Capsule: the flag `L` (every 5th egg) and the 1 in 3,000
    # pick are branches; the range's whole chance is the flag-off side.
    rows = [
        leaf(0, "EquipmentHats56", 0.47475, states=["L", CHANCE], rare=EARS),
        leaf(1, "Quest43", 0.47475, states=["L", f"!({CHANCE})"], rare=EARS),
        leaf(
            2,
            "EquipmentHats56",
            0.00016,
            states=["!(L)", CHANCE],
            picks=["1==h.randomInt(1,3e3)"],
            rare=EARS,
        ),
        leaf(
            3,
            "Quest43",
            0.00016,
            states=["!(L)", f"!({CHANCE})"],
            picks=["1==h.randomInt(1,3e3)"],
            rare=EARS,
        ),
        leaf(
            4,
            "Quest43",
            0.47443,
            states=["!(L)"],
            picks=["!(1==h.randomInt(1,3e3))"],
            rare=EARS,
        ),
    ]
    sorted_out = classify(rows, Names(), None)  # type: ignore[arg-type]
    assert [(one.item, round(float(one.chance or 0), 5)) for one in sorted_out.rows] == [
        ("Quest43", 0.47475)
    ]
    assert sorted_out.rows[0].states == [] and sorted_out.rows[0].picks == []
    assert sorted_out.rare is not None and sorted_out.rare["item"] == "EquipmentHats56"


def test_the_replacing_prizes_chance_at_real_counts() -> None:
    rare = _rare(EARS)
    assert [(at["count"], round(at["chance"], 4)) for at in rare["at"]] == [
        (5, 0.0392),
        (50, 0.0543),
        (100, 0.095),
        (150, 0.38),
        (165, 1.0),
    ]
    assert rare["certainFrom"] == 165
    # Won once, the count is 1,000 more: only the 1 in 3,000 is left, and certain.
    assert rare["afterWon"] == 1 / 3000


def test_an_unconditional_override_is_a_line_and_the_rows_keep_their_chances() -> None:
    rows = [
        leaf(0, "Quest91", 0.0019, picks=[".99<c.randomFloat()"]),
        leaf(1, "PremiumGem", 0.1881, picks=["!(.99<c.randomFloat())"]),
    ]
    sorted_out = classify(rows, Names(), None)  # type: ignore[arg-type]
    assert sorted_out.override == {"item": "Quest91", "one_in": 100}
    assert [(one.item, one.chance) for one in sorted_out.rows] == [("PremiumGem", 0.1881)]


def test_an_override_at_some_counts_only_stays_in_the_table() -> None:
    # The 2024 Summer Cooler's Golden Oyster comes below 1,400 coolers only.
    below = {"account_tests": [{"slot": 25, "comparison": "<", "value": 1400}]}
    rows = [
        leaf(0, "Quest88", 0.0019, picks=[".99<c.randomFloat()"], **below),
        leaf(1, "PremiumGem", 0.19, picks=["!(.99<c.randomFloat())"], **below),
    ]
    sorted_out = classify(rows, Names(), None)  # type: ignore[arg-type]
    assert sorted_out.override is None
    assert [one.item for one in sorted_out.rows] == ["Quest88", "PremiumGem"]


def test_spawns_and_dead_branches_and_opening_conditions() -> None:
    guard = '-1==h.getCurrentSceneName().indexOf("Colosseum")'
    rows = [
        leaf(
            0,
            None,
            0.37,
            monster="sheepB",
            spawns=True,
            states=[guard, "1<=(c.asNumber(Ie))"],
        ),
        leaf(
            1,
            None,
            0.63,
            monster="snakeY",
            spawns=True,
            states=[guard, "1<=(c.asNumber(Ie))"],
        ),
        leaf(2, "Quest50", 0.0, states=[guard]),
    ]
    sorted_out = classify(rows, Names(), None)  # type: ignore[arg-type]
    assert sorted_out.opening == ["in the Colosseum"]
    assert [one.monster for one in sorted_out.spawns] == ["sheepB", "snakeY"]
    assert sorted_out.rows == []


def test_a_mask_built_from_a_number_is_its_family() -> None:
    rows = [
        leaf(
            0,
            None,
            0.003,
            item_computed='"EquipmentHats"+Math.round(86+c.randomInt(0,2))',
        )
    ]
    [one] = classify(rows, Names(), None).rows  # type: ignore[arg-type]
    assert (one.family, one.family_low, one.family_high, one.item_computed) == (
        "EquipmentHats",
        86,
        88,
        None,
    )


def _oyster(pearl_chances: dict[str, float]) -> list[EventBoxOutcome]:
    """The 2021 Beach Oyster's leaves: count x monster x pearl, each a leaf."""
    counts = {1: 63 / 99, 2: 26 / 99, 3: 10 / 99}
    monsters = {"sheepB": 0.37, "snakeY": 0.63}
    rows = []
    for count, by_count in counts.items():
        for monster, by_monster in monsters.items():
            for pearl, by_pearl in pearl_chances.items():
                rows.append(
                    leaf(
                        len(rows),
                        pearl,
                        by_count * by_monster * by_pearl,
                        monster=monster,
                        spawns=True,
                        spawn_count=count,
                        states=['-1==h.getCurrentSceneName().indexOf("Colosseum")'],
                    )
                )
    return rows


def test_a_box_that_spawns_and_gives_is_three_tables() -> None:
    sorted_out = classify(_oyster({"Pearl4": 5 / 99, "Pearl1": 94 / 99}), Names(), None)  # type: ignore[arg-type]
    assert sorted_out.tangled is None
    assert sorted_out.opening == ["in the Colosseum"]
    assert [(one.item, round(float(one.chance or 0), 6)) for one in sorted_out.rows] == [
        ("Pearl4", round(5 / 99, 6)),
        ("Pearl1", round(94 / 99, 6)),
    ]
    assert [(one.monster, round(float(one.chance or 0), 6)) for one in sorted_out.spawns] == [
        ("sheepB", 0.37),
        ("snakeY", 0.63),
    ]
    assert [(one["count"], round(one["chance"], 6)) for one in sorted_out.spawn_counts] == [
        (1, round(63 / 99, 6)),
        (2, round(26 / 99, 6)),
        (3, round(10 / 99, 6)),
    ]


def test_a_box_whose_rolls_depend_on_each_other_is_refused() -> None:
    rows = _oyster({"Pearl4": 5 / 99, "Pearl1": 94 / 99})
    # The first monster's leaves with one pearl take chance from the other's.
    rows[0] = rows[0].model_copy(update={"chance": float(rows[0].chance or 0) + 0.01})
    rows[1] = rows[1].model_copy(update={"chance": float(rows[1].chance or 0) - 0.01})
    assert classify(rows, Names(), None).tangled is not None  # type: ignore[arg-type]

"""Tests for the model base: column mapping, Meta, and the field types."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from idleonwikibot.models._core.base import Model, RowWidthError
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, Flag, Numeric


class Upgrade(Model):
    name: DisplayText = column(0)
    cost: Count = column(1)
    bonus: DisplayText = column(6)

    class Meta:
        width = 7
        match_on = "name"


ROW = [
    "Quick_Ref_Access",
    "500",
    "1",
    "0",
    "filler",
    "filler",
    "Adds_the_Sneaking_skill!",
]


class TestColumns:
    def test_maps_by_declared_index_not_field_order(self) -> None:
        upgrade = Upgrade.from_row(ROW)
        assert upgrade.name == "Quick Ref Access"
        assert upgrade.cost == 500
        assert upgrade.bonus == "Adds the Sneaking skill!"

    def test_undeclared_columns_are_simply_dropped(self) -> None:
        # Declaring them as filler1/filler2 carries them into the exported
        # JSON.
        assert set(Upgrade.model_fields) == {"name", "cost", "bonus"}

    def test_columns_are_harvested_onto_the_class(self) -> None:
        assert Upgrade.columns == {"name": 0, "cost": 1, "bonus": 6}

    def test_column_indices_do_not_leak_into_the_json_schema(self) -> None:
        # The TypeScript emitter reads this schema; our bookkeeping is not part
        # of the data's shape.
        assert "column" not in str(Upgrade.model_json_schema())

    def test_negative_index_is_rejected_at_definition_time(self) -> None:
        with pytest.raises(ValueError, match="must not be negative"):
            column(-1)


class TestWidth:
    def test_short_row_raises_with_the_row_in_the_message(self) -> None:
        with pytest.raises(RowWidthError) as caught:
            Upgrade.from_row(["only", "three", "wide"])
        assert "expects a row of at least 7" in str(caught.value)
        assert "only" in str(caught.value)

    def test_extra_columns_are_tolerated(self) -> None:
        assert Upgrade.from_row([*ROW, "surprise"]).name == "Quick Ref Access"

    def test_width_defaults_to_the_highest_declared_column(self) -> None:
        class Narrow(Model):
            a: str = column(0)
            b: str = column(2)

        assert Narrow.expected_width() == 3

    def test_a_column_a_later_build_added_may_be_absent(self) -> None:
        # `CompanionDB` is eight columns in 1.19 and twelve in 1.20. Requiring
        # the wider row read nothing at all from 1.19 -- 170 rows refused, no
        # file exported -- and the comparison then reported all 174 as new,
        # which is this project's model published as the game's news.
        class Widened(Model):
            a: str = column(0)
            b: str | None = column(1, late=True)

        assert Widened.expected_width() == 1
        assert Widened.late_columns == frozenset({"b"})
        assert Widened.from_row(["only"]).b is None
        assert Widened.from_row(["only", "and"]).b == "and"

    def test_a_row_short_of_a_column_that_is_not_late_still_raises(self) -> None:
        # A row that *lost* a column is the fault the width check exists for,
        # and marking one column late must not turn the check off.
        class Widened(Model):
            a: str = column(0)
            b: str = column(1)
            c: str | None = column(2, late=True)

        with pytest.raises(RowWidthError, match="at least 2"):
            Widened.from_row(["only"])

    def test_from_row_on_a_keyed_model_is_a_type_error(self) -> None:
        class Keyed(Model):
            name: str

        with pytest.raises(TypeError, match="no column"):
            Keyed.from_row(["x"])


class TestMeta:
    def test_defaults(self) -> None:
        class Plain(Model):
            name: str

        assert Plain.match_on() is None
        assert Plain.expected_width() == 0

    def test_partial_meta_still_reads_missing_keys(self) -> None:
        class Partial(Model):
            item: str

            class Meta:
                width = 3

        assert Partial.expected_width() == 3
        assert Partial.match_on() is None

    def test_a_model_may_not_declare_itself_a_leaf(self) -> None:
        # `leaf` meant "render me as one value" and nothing ever read it, while
        # 27 models declared it. Accepting the key again would let the next
        # model declare it, measure nothing, and believe it worked. A model
        # says itself in one sentence only through `core.diff.subjects.SAID`.
        with pytest.raises(TypeError, match="unknown key"):

            class Leafy(Model):
                item: str

                class Meta:
                    leaf = True

    def test_identity_returns_the_match_on_value(self) -> None:
        assert Upgrade.from_row(ROW).identity() == "Quick Ref Access"

    def test_identity_is_none_without_match_on(self) -> None:
        class Plain(Model):
            name: str

        assert Plain(name="x").identity() is None


class TestAliases:
    def test_snake_case_in_python_camel_case_in_json(self) -> None:
        class Bonus(Model):
            lvl_up_text: str
            sell_price: int

        bonus = Bonus(lvl_up_text="+1 Dmg", sell_price=3)
        assert bonus.model_dump(by_alias=True) == {
            "lvlUpText": "+1 Dmg",
            "sellPrice": 3,
        }

    def test_construction_by_alias_also_works(self) -> None:
        class Bonus(Model):
            lvl_up_text: str

        assert Bonus.model_validate({"lvlUpText": "+1 Dmg"}).lvl_up_text == "+1 Dmg"


class TestFieldTypes:
    def test_display_text_replaces_underscores(self) -> None:
        class M(Model):
            text: DisplayText

        assert M(text="Copper_Ore").text == "Copper Ore"

    def test_display_text_keeps_a_leading_pipe(self) -> None:
        # Some description fields use a leading | as a deliberate line break.
        class M(Model):
            text: DisplayText

        assert M(text="|Boosts_EXP_gain").text == "|Boosts EXP gain"

    def test_numeric_accepts_game_strings(self) -> None:
        class M(Model):
            value: Numeric

        assert M.model_validate({"value": "0.008"}).value == 0.008
        assert M.model_validate({"value": "1e3"}).value == 1000

    def test_count_accepts_game_strings(self) -> None:
        class M(Model):
            value: Count

        assert M.model_validate({"value": "0"}).value == 0

    def test_bad_number_raises_rather_than_becoming_minus_one(self) -> None:
        # A numeric type returning -1 for anything unparseable turns bad data
        # into a plausible-looking value, silently.
        class M(Model):
            value: Count

        with pytest.raises(ValidationError):
            M.model_validate({"value": "DUNGEON"})

    def test_flag_reads_the_games_zero_and_one(self) -> None:
        class M(Model):
            on: Flag

        assert M.model_validate({"on": "1"}).on is True
        assert M.model_validate({"on": "0"}).on is False

    def test_unrecognised_flag_raises(self) -> None:
        # Treating anything other than "1" as False swallows a malformed
        # value.
        class M(Model):
            on: Flag

        with pytest.raises(ValidationError):
            M.model_validate({"on": "probably"})

    def test_unknown_fields_are_rejected(self) -> None:
        class M(Model):
            name: str

        with pytest.raises(ValidationError):
            M.model_validate({"name": "a", "surprise": 1})

"""The census of names this project gave to positions in the game's data."""

from __future__ import annotations

from idleonwikibot.core.tools.reports import named_columns
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models.items.stamp_item import StampData


class _Measured(Model):
    #: The game's own function divides the level by this in both cost branches.
    interval: str = column(0)
    inherited: str = column(1)
    x2: str = column(2)


def test_a_field_with_an_evidence_line_is_told_from_one_without() -> None:
    # The whole point. `material_cost_exponent` sat on a column the game uses as
    # the base of a power, in a file whose docstring said nobody had worked four
    # of these out, and it read exactly like a name somebody had checked.
    said = named_columns._comments(_Measured)
    assert "interval" in said
    assert "inherited" not in said
    assert "divides the level" in said["interval"]


def test_a_placeholder_makes_no_claim_and_is_not_censused() -> None:
    # `x2` says only where it sits. The question about it belongs to the
    # developer's list, not to this one.
    assert "x2" not in named_columns._comments(_Measured)
    assert all(one.field != "x2" for one in named_columns.gather())


def test_the_census_covers_a_model_packed_into_one_value() -> None:
    # `StampData` unpacks a comma-separated description line, so it declares no
    # `column(n)` and nothing derives it -- and it is the model that made this
    # census necessary. A model that escapes the count is one whose names nobody
    # is counting.
    assert StampData in named_columns.PACKED
    fields = {one.field for one in named_columns.gather() if one.model == "StampData"}
    assert "material_cost_growth" in fields


def test_a_packed_field_is_given_no_column_number() -> None:
    # Its fields do not stand one to a value -- a `Scaling` is one field over
    # three of them -- so numbering them off would print a column the game has
    # not got.
    packed = [one for one in named_columns.gather() if one.model == "StampData"]
    assert packed
    assert all(one.column is None for one in packed)


def test_every_stamp_column_now_says_what_reads_it() -> None:
    # All thirteen values are read by `_customBlock_StampCostss` or
    # `_customBlock_StampDetails`, so none of them is inherited any more. One
    # falling out of this is a name that has lost its evidence.
    stamp = [one for one in named_columns.gather() if one.model == "StampData"]
    assert stamp
    unbacked = [one.field for one in stamp if not one.backed]
    assert unbacked == [], unbacked


def test_a_name_with_an_author_behind_it_is_told_from_one_we_worked_out() -> None:
    # Both are evidence and they are not the same evidence. Before the game's
    # author sent their notes there was only one kind, so the census counted
    # one; a reader who cannot tell them apart cannot weigh either.
    census = named_columns.gather()
    authored = [one for one in census if one.authored]
    assert authored
    assert all(named_columns.AUTHORED in one.evidence for one in authored)
    ours = [one for one in census if one.backed and not one.authored]
    assert ours, "the game's own code and the wiki still name columns too"


def test_each_upgrade_table_answers_its_own_column_three() -> None:
    # `ArcaneUpg` column 3 is a cost type and `UpgradeVault` column 3 is filler,
    # on the author's own word, and `GrimoireUpg` is not covered at all. A
    # census that reported one answer for the three would be wrong twice.
    by_model = {
        (one.model, one.field): one
        for one in named_columns.gather()
        if one.column == 3
    }
    assert by_model[("TesseractUpgrade", "cost_type")].authored
    assert by_model[("VaultUpgrade", "filler_1")].authored
    assert ("GrimoireUpgrade", "x1") not in by_model

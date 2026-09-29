"""Reading the two exports' rows against each other, by key and by value."""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.tools.port import ts_values


def data(root: Path, name: str, body: str) -> Path:
    """One ``data/<name>.ts`` under a fresh export tree."""
    path = root / "data" / f"{name}.ts"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    return root


def repository(name: str, *rows: str) -> str:
    """A data file holding the given constructor calls."""
    calls = ",\n        ".join(rows)
    return f"export const init{name} = () => {{\n    return [\n        {calls}\n    ]\n}}\n"


def verdict(ours: list[ts_values.Row], theirs: list[ts_values.Row]) -> ts_values.Verdict:
    how, pairs = ts_values.join(ours, theirs)
    return ts_values.compare(how, pairs)


def rows_of(tmp_path: Path, side: str, name: str, body: str) -> list[ts_values.Row]:
    return ts_values.read_rows(data(tmp_path / side, name, body) / "data" / f"{name}.ts")


def test_rows_are_matched_by_key_not_position(tmp_path: Path) -> None:
    # The two exports need not emit their rows in the same order. Pairing the
    # nth of one against the nth of the other reports every field of every row
    # as changed, which buries the fields that really did change.
    ours = rows_of(
        tmp_path,
        "ours",
        "ItemRepo",
        repository(
            "ItemRepo",
            'new ItemBase("Iron", <ItemModel>{"sellPrice": 5})',
            'new ItemBase("Copper", <ItemModel>{"sellPrice": 3})',
            'new ItemBase("Gold", <ItemModel>{"sellPrice": 9})',
        ),
    )
    theirs = rows_of(
        tmp_path,
        "theirs",
        "ItemRepo",
        repository(
            "ItemRepo",
            'new ItemBase("Copper", <ItemModel>{"sellPrice": 3})',
            'new ItemBase("Gold", <ItemModel>{"sellPrice": 9})',
            'new ItemBase("Iron", <ItemModel>{"sellPrice": 5})',
        ),
    )
    found = verdict(ours, theirs)
    assert found.how == "key=key"
    assert found.kept == ["sellPrice"]
    assert found.changed == []


def test_a_row_named_by_a_field_on_one_side_and_the_constructor_on_the_other(
    tmp_path: Path,
) -> None:
    # We key `ItemRepo` by row number and the fork keys it by item name, so a
    # comparison that only looks at the constructor argument pairs nothing at
    # all and reports two whole repositories as unrelated.
    ours = rows_of(
        tmp_path,
        "ours",
        "ItemRepo",
        repository(
            "ItemRepo",
            'new ItemBase(0, <ItemModel>{"internalName": "Copper", "sellPrice": 3})',
            'new ItemBase(1, <ItemModel>{"internalName": "Iron", "sellPrice": 5})',
        ),
    )
    theirs = rows_of(
        tmp_path,
        "theirs",
        "ItemRepo",
        repository(
            "ItemRepo",
            'new ItemBase("Copper", <ItemModel>{"sellPrice": 3})',
            'new ItemBase("Iron", <ItemModel>{"sellPrice": 5})',
        ),
    )
    found = verdict(ours, theirs)
    assert found.how == "internalName=key"
    assert found.rows == 2


def test_a_column_of_two_values_is_not_taken_as_evidence_of_a_rename(
    tmp_path: Path,
) -> None:
    # `bronzeNode` and `x7` carry nothing but zeroes and ones, so they match
    # every other such column. Publishing that as a rename is decision 24's
    # size coincidence with different arithmetic.
    ours = rows_of(
        tmp_path,
        "ours",
        "ColosseumRepo",
        repository(
            "ColosseumRepo",
            'new ColosseumBase("a", <ColosseumModel>{"x7": 0})',
            'new ColosseumBase("b", <ColosseumModel>{"x7": 1})',
            'new ColosseumBase("c", <ColosseumModel>{"x7": 0})',
        ),
    )
    theirs = rows_of(
        tmp_path,
        "theirs",
        "ColosseumRepo",
        repository(
            "ColosseumRepo",
            'new ColosseumBase("a", <ColosseumModel>{"bronzeNode": 0})',
            'new ColosseumBase("b", <ColosseumModel>{"bronzeNode": 1})',
            'new ColosseumBase("c", <ColosseumModel>{"bronzeNode": 0})',
        ),
    )
    found = verdict(ours, theirs)
    assert found.renamed == []
    assert found.rejected == [("bronzeNode", "x7", 2)]
    assert found.gone == []


def test_a_column_of_many_values_under_a_new_name_is_a_rename(tmp_path: Path) -> None:
    ours = rows_of(
        tmp_path,
        "ours",
        "R",
        repository(
            "R",
            *[
                f'new RBase("r{one}", <RModel>{{"maxLevel": {one}}})'
                for one in range(6)
            ],
        ),
    )
    theirs = rows_of(
        tmp_path,
        "theirs",
        "R",
        repository(
            "R",
            *[f'new RBase("r{one}", <RModel>{{"maxLvl": {one}}})' for one in range(6)],
        ),
    )
    found = verdict(ours, theirs)
    assert found.renamed == [("maxLvl", "maxLevel")]
    assert found.gone == []


def test_a_number_the_game_wrote_as_a_string_reads_as_the_same_column_renamed(
    tmp_path: Path,
) -> None:
    # Reporting this as a field lost and a field gained hides the one fact a
    # consumer needs, which is that the column is the same column.
    ours = rows_of(
        tmp_path,
        "ours",
        "R",
        repository(
            "R",
            *[
                f'new RBase("r{one}", <RModel>{{"costIncrement": {one + 2}}})'
                for one in range(6)
            ],
        ),
    )
    theirs = rows_of(
        tmp_path,
        "theirs",
        "R",
        repository(
            "R",
            *[
                f'new RBase("r{one}", <RModel>{{"costInc": "{one + 2}"}})'
                for one in range(6)
            ],
        ),
    )
    found = verdict(ours, theirs)
    assert found.renamed == []
    assert found.loose == [("costInc", "costIncrement")]


def test_a_field_that_kept_its_name_and_changed_carries_its_row_count(
    tmp_path: Path,
) -> None:
    ours = rows_of(
        tmp_path,
        "ours",
        "ConstructionBuildingRepo",
        repository(
            "ConstructionBuildingRepo",
            'new BuildingBase("a", <ConstructionBuildingModel>{"bonus": ""})',
            'new BuildingBase("b", <ConstructionBuildingModel>{"bonus": ""})',
        ),
    )
    theirs = rows_of(
        tmp_path,
        "theirs",
        "ConstructionBuildingRepo",
        repository(
            "ConstructionBuildingRepo",
            'new BuildingBase("a", <ConstructionBuildingModel>{"bonus": " $ Slots"})',
            'new BuildingBase("b", <ConstructionBuildingModel>{"bonus": " +{% Speed"})',
        ),
    )
    found = verdict(ours, theirs)
    assert found.changed == ["bonus"]
    assert found.differing["bonus"] == 2
    assert found.samples["bonus"] == ('" $ Slots"', '""')


def test_two_repositories_that_hold_different_things_are_not_paired(
    tmp_path: Path,
) -> None:
    # The fork nests its bubbles under six cauldrons and we emit 244 flat rows.
    # Pairing them anyway would report a structural difference as a field
    # comparison, which is the one thing this must not do.
    ours = rows_of(
        tmp_path,
        "ours",
        "AlchemyBubbleRepo",
        repository(
            "AlchemyBubbleRepo",
            'new BubbleBase(0, <AlchemyBubbleModel>{"name": "ROID RAGIN"})',
            'new BubbleBase(1, <AlchemyBubbleModel>{"name": "WARRIORS RAGE"})',
            'new BubbleBase(2, <AlchemyBubbleModel>{"name": "HEALTHY BUBBLE"})',
        ),
    )
    theirs = rows_of(
        tmp_path,
        "theirs",
        "AlchemyBubbleRepo",
        repository(
            "AlchemyBubbleRepo",
            'new BubbleBase("Power Cauldron", <CauldronModel>{"bubbles": []})',
        ),
    )
    found = verdict(ours, theirs)
    assert found.how == "none"
    assert found.rows == 0


def test_an_enum_member_reads_as_the_string_it_stands_for(tmp_path: Path) -> None:
    # We write `ComponentKindEnum.Item` where the fork writes nothing at all,
    # and a reader that cannot resolve the member drops the whole row.
    ours = rows_of(
        tmp_path,
        "ours",
        "R",
        repository(
            "R",
            'new RBase("a", <RModel>{"kind": ComponentKindEnum.Meal, "n": 1})',
        ),
    )
    assert ours[0].fields == {"kind": "Meal", "n": 1}


def test_a_quote_inside_a_value_does_not_end_the_row(tmp_path: Path) -> None:
    # An escaped quote read as the end of the string leaves every bracket after
    # it unbalanced, and the file stops parsing at that row rather than at the
    # end -- so a repository silently loses most of its rows.
    ours = rows_of(
        tmp_path,
        "ours",
        "R",
        repository(
            "R",
            'new RBase("a", <RModel>{"desc": "Grandfrog\\"s (Backyard)"})',
            'new RBase("b", <RModel>{"desc": "plain"})',
        ),
    )
    assert [one.key for one in ours] == ["a", "b"]
    assert ours[0].fields["desc"] == 'Grandfrog"s (Backyard)'


def test_a_tree_with_no_data_folder_is_empty_rather_than_an_error(
    tmp_path: Path,
) -> None:
    assert ts_values.read_side(tmp_path) == {}

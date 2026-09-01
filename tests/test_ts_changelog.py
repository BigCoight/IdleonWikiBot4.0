"""Reading our TypeScript export against the 3.0 bot's."""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.tools.port.ts_changelog import Source, measure, render
from idleonwikibot.core.tools.port.ts_declarations import inherited, read

OURS = {
    "model/cardModel.ts": (
        "export interface CardModel {\n"
        "    monster: string,\n"
        "    baseValue: number\n"
        "}\n"
    ),
    "enum/classTypeEnum.ts": 'export enum ClassTypeEnum {\n    Mage = "Mage"\n}\n',
    "data/CardRepo.ts": (
        "export const initCardRepo = () => {\n"
        "    return [\n"
        "        new CardBase(0, <CardModel>{}),\n"
        "        new CardBase(1, <CardModel>{}),\n"
        "    ]\n}\n"
    ),
}

THEIRS = {
    "model/cardModel.ts": (
        "export interface CardModel {\n"
        "    monster: string,\n"
        "    baseVal: number\n"
        "}\n"
    ),
    "model/statItemModel.ts": (
        "export interface StatItemModel {\n    power: number\n}\n"
    ),
    "model/armourItemModel.ts": (
        "export interface ArmourItemModel extends StatItemModel {\n"
        "    skill: string\n"
        "}\n"
    ),
    "enum/classTypeEnum.ts": 'export enum ClassTypeEnum {\n    Mage = "Mage"\n}\n',
    "enum/afkTypeEnum.ts": 'export enum AFKTypeEnum {\n    Mining = "Mining"\n}\n',
    "data/CardRepo.ts": "new CardBase(0, <CardModel>{}),\n",
}


def tree(root: Path, files: dict[str, str]) -> Path:
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return root


def test_an_interface_that_extends_another_is_still_read(tmp_path: Path) -> None:
    # The fork writes `export interface X extends Y {`, and a pattern that wants
    # a brace straight after the name does not lose a field -- it loses the
    # whole interface. 50 of their 202 read as absent that way.
    side = read(tree(tmp_path / "theirs", THEIRS), "3.0")
    assert "ArmourItemModel" in side.models
    assert side.models["ArmourItemModel"].parents == ("StatItemModel",)


def test_a_consumer_receives_the_parents_fields_too(tmp_path: Path) -> None:
    # Their models inherit and ours are flat, so comparing what each file states
    # would report every inherited field as missing from their side.
    side = read(tree(tmp_path / "theirs", THEIRS), "3.0")
    assert sorted(inherited("ArmourItemModel", side.models)) == ["power", "skill"]


def test_rows_are_counted_per_repository(tmp_path: Path) -> None:
    side = read(tree(tmp_path / "ours", OURS), "4.0")
    assert side.repos == {"CardRepo": 2}


def test_a_field_that_left_and_one_that_arrived_is_offered_as_a_rename(
    tmp_path: Path,
) -> None:
    # `baseVal` to `baseValue`, same type, same interface. Offered rather than
    # asserted: two unrelated changes in one interface look identical, so it is
    # also listed as an addition and a removal.
    page = page_for(tmp_path)
    assert "| `CardModel` | `baseVal` | `baseValue` | `number` |" in page


def test_what_only_one_side_has_is_named_on_both_sides(tmp_path: Path) -> None:
    page = page_for(tmp_path)
    assert "`AFKTypeEnum`" in page
    assert "`StatItemModel`" in page


def test_a_directory_that_is_not_an_export_says_so(tmp_path: Path) -> None:
    # Reporting an export of nothing would read as a bot that emits nothing.
    empty = tmp_path / "nothing"
    empty.mkdir()
    try:
        read(empty, "x")
    except FileNotFoundError as error:
        assert "not a TypeScript export" in str(error)
    else:
        raise AssertionError("a directory with no export should be refused")


def page_for(tmp_path: Path) -> str:
    """The whole report over the two fixture trees."""
    ours, theirs = tree(tmp_path / "ours", OURS), tree(tmp_path / "theirs", THEIRS)
    return render(
        read(ours, "4.0"),
        read(theirs, "3.0"),
        measure(ours, theirs),
        "1.20d",
        Source(root=theirs, label="3.0"),
    )

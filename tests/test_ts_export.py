"""Tests for the TypeScript exporter."""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from enum import StrEnum
from pathlib import Path
from typing import Literal

import pytest
from pydantic import Field

from idleonwikibot.core.export.ts_export import (
    UnsupportedType,
    data_source,
    enum_source,
    export_typescript,
    interface,
    lower_camel,
    model_source,
    row_models,
    union_name,
)
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, ItemId, MaybeNumeric
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.version import Version


class Rarity(StrEnum):
    Common = "Common"
    Rare = "Rare"


class Part(Model):
    item: str
    quantity: Count


class Gadget(Model):
    name: DisplayText = column(0)
    cost: Count = column(1)
    rarity: Rarity = column(2)
    tuning: MaybeNumeric = column(3)
    parts: list[Part] = Field(default_factory=list)
    labels: dict[str, str] = Field(default_factory=dict)

    class Meta:
        width = 4


class GadgetRepo(Repository[Gadget]):
    sections = ("Gadgets",)
    category = "Test"

    def build(self) -> None:
        for row in self.section():
            gadget = Gadget.from_row(row)
            self.add(gadget.name, gadget)


class FancyGadget(Gadget):
    """A gadget with a field the base does not have."""

    sparkle: Count = 0


class MixedGadgetRepo(Repository[Gadget]):
    """A repository whose rows are of two different models.

    `SpecificItemRepo` is the real one, with twenty.
    """

    sections = ("Gadgets",)
    category = "Test"
    ts_keyed = True

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            gadget: Gadget = Gadget.from_row(row)
            if index:
                # Built through validation rather than from_row: a subclass does
                # not inherit its parent's column() bindings, because the parent
                # consumed them at class creation. Nothing in the tree needs it
                # to, and the item models are all built from named values.
                gadget = FancyGadget.model_validate(
                    {**gadget.model_dump(), "sparkle": 3}
                )
            self.add(gadget.name, gadget)


class KeyedGadgetRepo(Repository[Gadget]):
    sections = ("Gadgets",)
    category = "Test"
    ts_keyed = True

    def build(self) -> None:
        for row in self.section():
            gadget = Gadget.from_row(row)
            self.add(gadget.name, gadget)


@pytest.fixture
def version(tmp_path: Path) -> Version:
    directory = tmp_path / "1.19"
    directory.mkdir(parents=True)
    (directory / "Gadgets.json").write_text(
        json.dumps([["Widget_One", "5", "Rare", "1.5"], ["Two", "7", "Common", "filler"]]),
        encoding="utf-8",
    )
    return Version("1.19", tmp_path)


class TestInterface:
    def test_uses_the_exported_field_names(self) -> None:
        source, _ = interface(Part)
        assert "quantity: number" in source

    def test_scalars(self) -> None:
        source, _ = interface(Gadget)
        assert "name: GameText" in source
        assert "cost: number" in source

    def test_enums_become_a_named_enum_with_an_import(self) -> None:
        source, imports = interface(Gadget)
        assert "rarity: RarityEnum" in source
        assert "enum/RarityEnum" in imports
        assert "import { RarityEnum } from '../enum/rarityEnum';" in source

    def test_nested_models_import_from_the_same_directory(self) -> None:
        source, _ = interface(Gadget)
        assert "parts?: PartModel[]" in source
        assert "import { PartModel } from './partModel';" in source

    def test_dicts_become_records(self) -> None:
        source, _ = interface(Gadget)
        assert "labels?: Record<string, string>" in source

    def test_optionals_are_marked(self) -> None:
        source, _ = interface(Gadget)
        assert "tuning?: number" in source

    def test_literals_become_unions_of_their_values(self) -> None:
        class Bounded(Model):
            bound: Literal["min", "max"]

        source, _ = interface(Bounded)
        assert 'bound: "min" | "max"' in source

    def test_an_item_id_is_a_string(self) -> None:
        class Held(Model):
            item: ItemId

        source, _ = interface(Held)
        assert "item: string" in source

    def test_an_unknown_annotation_raises_rather_than_becoming_any(self) -> None:
        class Odd(Model):
            when: complex

        with pytest.raises(UnsupportedType, match="Odd.when"):
            interface(Odd)


class TestEnum:
    def test_members_keep_their_values(self) -> None:
        source = enum_source(Rarity)
        assert source.startswith("export enum RarityEnum {")
        assert '    Common = "Common"' in source


class TestData:
    def test_indexed_by_default(self, version: Version) -> None:
        source = data_source(GadgetRepo.load(version))
        assert "constructor(public index: number" in source
        assert "new GadgetBase(0, <GadgetModel>{" in source

    def test_keyed_when_declared(self, version: Version) -> None:
        source = data_source(KeyedGadgetRepo.load(version))
        assert "constructor(public id: string" in source
        assert 'new GadgetBase("Widget One", <GadgetModel>{' in source

    def test_enum_values_are_written_as_members(self, version: Version) -> None:
        # TypeScript rejects a bare string where a string enum is declared.
        source = data_source(GadgetRepo.load(version))
        assert '"rarity": RarityEnum.Rare' in source
        assert '"rarity": "Rare"' not in source

    def test_the_enum_import_is_present(self, version: Version) -> None:
        source = data_source(GadgetRepo.load(version))
        assert "import { RarityEnum } from '../enum/rarityEnum';" in source

    def test_none_becomes_undefined(self, version: Version) -> None:
        source = data_source(GadgetRepo.load(version))
        assert '"tuning": undefined' in source

    def test_init_function_is_named_after_the_repository(
        self, version: Version
    ) -> None:
        assert "export const initGadgetRepo = () =>" in data_source(
            GadgetRepo.load(version)
        )


class TestWriteAll:
    def test_writes_models_enums_and_data(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "out"
        export_typescript([GadgetRepo.load(version)], root)
        assert (root / "ts/model/gadgetModel.ts").is_file()
        assert (root / "ts/model/partModel.ts").is_file(), "nested model not emitted"
        assert (root / "ts/enum/rarityEnum.ts").is_file()
        assert (root / "ts/data/GadgetRepo.ts").is_file()

    def test_lower_camel(self) -> None:
        assert lower_camel("JadeUpgrade") == "jadeUpgrade"


class TestAgainstRealData:
    def test_the_item_enum_reaches_the_typescript(
        self, cut: Callable[..., Version]
    ) -> None:
        from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo

        source = data_source(ItemDetailRepo.load(cut()))
        assert "TypeGenEnum.bOre" in source
        assert "import { TypeGenEnum } from '../enum/typeGenEnum';" in source


class TestMixedRows:
    """A repository that builds more than one kind of row."""

    def test_a_single_model_repository_gets_no_union(self, version: Version) -> None:
        assert row_models(GadgetRepo.load(version)) == [Gadget]
        assert "export type" not in model_source(Gadget)

    def test_the_union_names_every_model_present(self, version: Version) -> None:
        members = row_models(MixedGadgetRepo.load(version))
        source = model_source(Gadget, members)
        assert f"export type {union_name(Gadget)} = " in source
        assert "GadgetModel | FancyGadgetModel;" in source

    def test_the_unions_imports_sit_with_the_interfaces(
        self, version: Version
    ) -> None:
        # TypeScript hoists imports, so a block after the interface still
        # compiles -- but nobody reads a file that way.
        source = model_source(Gadget, row_models(MixedGadgetRepo.load(version)))
        assert source.index("import { FancyGadgetModel }") < source.index(
            "export interface"
        )

    def test_each_row_is_asserted_as_its_own_model(self, version: Version) -> None:
        # Asserting a FancyGadget as GadgetModel would make `sparkle` an excess
        # property and tsc would reject the file, which is the whole reason the
        # union exists.
        source = data_source(MixedGadgetRepo.load(version))
        assert "<GadgetModel>" in source
        assert "<FancyGadgetModel>" in source
        assert f"public data: {union_name(Gadget)}" in source

    def test_every_member_interface_is_written(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "out"
        export_typescript([MixedGadgetRepo.load(version)], root)
        assert (root / "ts/model/fancyGadgetModel.ts").is_file()
        base = (root / "ts/model/gadgetModel.ts").read_text(encoding="utf-8")
        assert union_name(Gadget) in base


class TestGameText:
    """Text reaches the consumer in both forms, with the rule that relates them."""

    def test_a_two_form_field_is_declared_as_the_class_not_as_a_string(self) -> None:
        # `GameText` is a `str` subclass and pydantic keeps a field's marker in
        # its metadata rather than its annotation, so a renderer asking only the
        # annotation sees `str`, answers `string`, and publishes half the value.
        source, _ = interface(Gadget)
        assert "name: GameText" in source
        assert "import { GameText } from './gameText';" in source

    def test_the_raw_form_is_what_the_data_carries(self, version: Version) -> None:
        # The class derives the readable form from the raw one. Writing the
        # readable form would hand it text whose underscores are already gone,
        # and `.raw` would then be a lie.
        source = data_source(GadgetRepo.load(version))
        assert 'new GameText("Widget_One")' in source
        assert '"name": "Widget One"' not in source

    def test_the_class_ships_with_every_export(
        self, version: Version, tmp_path: Path
    ) -> None:
        root = tmp_path / "out"
        export_typescript([GadgetRepo.load(version)], root)
        text = (root / "ts/model/gameText.ts").read_text(encoding="utf-8")
        assert "export class GameText extends String" in text
        assert "readonly raw: string" in text

    def test_the_json_export_still_holds_the_readable_form(
        self, version: Version
    ) -> None:
        # The keyed and ordered exports were plain strings before this type and
        # stay plain strings after it: a JSON consumer sees no change at all.
        row = GadgetRepo.load(version).as_list[0]
        assert row.model_dump(mode="json")["name"] == "Widget One"


def test_no_column_reaches_the_typescript_as_a_position() -> None:
    # `x1` in an interface is a column nobody named, handed to a consumer as
    # though it were an answer. Every column carries a name that says what the
    # game does with it, or, where the game never reads it, that it is unread.
    # A curve's two arguments are the one exception: their meaning depends on
    # the function beside them, and `x1` / `x2` are the names the wiki uses.
    # That holds for the game's `Scaling` and for `LevelCurve`, which states a
    # number as the curve it lies on with the same arguments by its `kind`.
    from idleonwikibot.core.export.ts_export import _referenced_types, interface
    from idleonwikibot.core.tools.reports.unnamed_columns import row_models
    from idleonwikibot.models._core.base import Model
    from idleonwikibot.models._core.common.level_curve import LevelCurve
    from idleonwikibot.models._core.common.scaling import Scaling
    from idleonwikibot.repos._core.registry import all_repositories

    seen: dict[str, type[Model]] = {}
    pending = [one for repo in all_repositories() for one in row_models(repo.model_class())]
    while pending:
        model = pending.pop()
        if model.__name__ in seen:
            continue
        seen[model.__name__] = model
        for field in model.model_fields.values():
            pending += [
                one for one in _referenced_types(field.annotation) if issubclass(one, Model)
            ]
    placeholder = re.compile(r"^\s+(x\d+)\??:", re.MULTILINE)
    found = {
        f"{name}.{field}"
        for name, model in seen.items()
        if model not in (Scaling, LevelCurve)
        for field in placeholder.findall(interface(model)[0])
    }
    assert not found, f"placeholder fields in the TypeScript: {sorted(found)}"

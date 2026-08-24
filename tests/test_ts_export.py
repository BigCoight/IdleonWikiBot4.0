"""Tests for the TypeScript exporter."""

from __future__ import annotations

import json
from enum import StrEnum
from pathlib import Path

import pytest
from pydantic import Field

from export.ts_export import (
    UnsupportedType,
    data_source,
    enum_source,
    export_typescript,
    interface,
    lower_camel,
)
from models.base import Model, column
from models.types import Count, DisplayText, MaybeNumeric
from repos.base import Repository
from repos.version import Version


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
        assert "name: string" in source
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
    def test_the_item_enum_reaches_the_typescript(self) -> None:
        from repos.item.item_detail_repo import ItemDetailRepo

        source = data_source(ItemDetailRepo.load(Version("1.19")))
        assert "TypeGenEnum.bOre" in source
        assert "import { TypeGenEnum } from '../enum/typeGenEnum';" in source

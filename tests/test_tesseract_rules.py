"""The Tesseract's code-held rules and the currencies Grimoire and Tesseract upgrades cost.

The reader is checked on a snippet written the way the minified bundle writes
it; the data pages on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest
from tree_sitter import Node

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.tesseract_rules import read_tesseract_rules
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects import tesseract
from idleonwikibot.subjects.grimoire import Grimoire
from idleonwikibot.subjects.tesseract import Tesseract

AT = 'm._customBlock_ArcaneType("ArcaneUpgBonus"'


def arcane(charge: str) -> bytes:
    branches = (
        f'"PrismaBubDropChance"==e?1/(1e3*Math.pow(1.27,N))*2'
        f':"PrismaBonusMult"==e?Math.min(4,2+{AT},45,0))'
        f':"CrystalChargeReq"==e?{charge}'
        f':"TenteyeclePCT"==e?Math.min({AT},7,0),k._customBlock_GetTalentNumber(1,483)):0'
    )
    screen = f'x=Math.round(100*(1.1+{AT},40,0)/100))/100'
    return f"function _customBlock_ArcaneType(e,t,i){{return {branches}}}function draw(){{{screen}}}".encode()


def body(source: bytes) -> Node:
    """The body of the snippet's `_customBlock_ArcaneType`, which the reader is given."""
    found = parse(source).root_node.children[0].child_by_field_name("body")
    assert found is not None
    return found


def test_the_rules_are_read() -> None:
    source = arcane(f"Math.ceil(Math.max(50,200-(Math.min(100,{AT},13,0))+1)))")
    assert read_tesseract_rules(body(source), source) == {
        "prisma_base": 1000.0,
        "prisma_growth": 1.27,
        "prisma_mult_cap": 4.0,
        "prisma_mult_base": 2.0,
        "charge_floor": 50.0,
        "charge_start": 200.0,
        "charge_bonus_cap": 100.0,
        "tenteyecle_talent": 483,
        "cosmos_base": 1.1,
    }


def test_a_charge_rule_of_another_shape_is_refused() -> None:
    source = arcane(f"200-{AT},13,0)")
    with pytest.raises(FactNotFound):
        read_tesseract_rules(body(source), source)


def test_build_122_names_each_upgrades_currency(extracted: Callable[[str], Version]) -> None:
    source = Source.for_version(extracted("1.22"))
    arcane = json.loads(Tesseract(source, "1.22").page().text)["_tables"]["upgrades"]["rows"]
    assert arcane[0]["cost_name"] == "Singulon"
    # Slots the game holds for unwritten upgrades are left out; the rest keep their
    # index, their picture's number.
    assert all(one["text"] != tesseract.PLACEHOLDER for one in arcane)
    assert [one["image_file"] for one in arcane] == [f"ArcaneUpg{at}.png" for at in range(len(arcane))]
    assert arcane[7]["dollar_after"] == " (at most the Tenteyecle talent's chance)"
    bones = json.loads(Grimoire(source, "1.22").page().text)["_tables"]["upgrades"]["rows"]
    assert {one["cost_name"] for one in bones} == {"Femur", "Ribcage", "Cranium", "Bovinae"}

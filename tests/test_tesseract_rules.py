"""The Tesseract's code-held rules and the currencies Grimoire and Tesseract upgrades cost.

The reader is checked on a snippet written the way the minified bundle writes
it; the data pages on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_6.tesseract.tesseract_rules import TESSERACT_RULES
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_6.grimoire.grimoire import Grimoire
from idleonwikibot.subjects.world_6.tesseract import tesseract
from idleonwikibot.subjects.world_6.tesseract.tesseract import Tesseract

AT = 'm._customBlock_ArcaneType("ArcaneUpgBonus"'


def arcane(charge: str) -> bytes:
    branches = (
        f'"PrismaBubDropChance"==e?1/(1e3*Math.pow(1.27,N))*2'
        f':"PrismaBonusMult"==e?Math.min(4,2+({AT},45,0)+x)/100)'
        f':"CrystalChargeReq"==e?{charge}'
        f':"TenteyeclePCT"==e?Math.min({AT},7,0),k._customBlock_GetTalentNumber(1,483)):0'
    )
    # The screen is found by its own "Arcane_" text, as on 1.22.
    screen = f'y="Arcane_";x=Math.round(100*(1.1+{AT},40,0)/100))/100'
    return f"function _customBlock_ArcaneType(e,t,i){{return {branches}}}function draw(){{{screen}}}".encode()


def read(source: bytes) -> object:
    return TESSERACT_RULES.read(parse(source).root_node, source)


def test_the_rules_are_read() -> None:
    source = arcane(f"Math.ceil(Math.max(50,200-(Math.min(100,{AT},13,0))+1)))")
    assert read(source) == {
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
        read(source)


def test_names_each_upgrades_currency(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut())
    arcane = json.loads(Tesseract(source, source.version.version).page().text)["_tables"]["upgrades"]["rows"]
    assert arcane[0]["cost_name"] == "Singulon"
    # Slots the game holds for unwritten upgrades are left out; the rest keep their
    # index, their picture's number.
    assert all(one["text"] != tesseract.PLACEHOLDER for one in arcane)
    assert [one["image_file"] for one in arcane] == [f"ArcaneUpg{at}.png" for at in range(len(arcane))]
    assert arcane[7]["dollar_after"] == " (at most the Tenteyecle talent's chance)"
    bones = json.loads(Grimoire(source, source.version.version).page().text)["_tables"]["upgrades"]["rows"]
    assert {one["cost_name"] for one in bones} == {"Femur", "Ribcage", "Cranium", "Bovinae"}

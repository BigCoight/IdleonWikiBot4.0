"""``Module:SkeletonKey/data.json`` on build 1.22, and the stepped amount the roll reader reads."""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rolls.values import stepped_draw
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.stepped_draw import SteppedDraw
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.items.skeleton_key import SkeletonKey


def _read(code: str) -> dict[str, float] | None:
    """What the roll reader reads of one expression as a stepped amount."""
    source = code.encode()
    return stepped_draw(parse(source).root_node.named_children[0].named_children[0], source)


def test_the_reader_reads_a_stepped_amount_and_nothing_else() -> None:
    assert _read("125*Math.pow(2,Math.floor(9.65*Math.pow(c.randomFloat(),5)))") == {
        "base": 125, "ratio": 2, "scale": 9.65, "power": 5}
    assert _read("125*Math.pow(2,Math.floor(9.65*Math.pow(c.randomInt(1,5),5)))") is None
    assert _read("c.randomInt(1,5)") is None


def test_a_stepped_amount_is_each_step_with_its_chance() -> None:
    steps = SteppedDraw(base=125, ratio=2, scale=9.65, power=5).amounts()
    assert [amount for amount, _ in steps] == [125 * 2**n for n in range(10)]
    assert sum(chance for _, chance in steps) == pytest.approx(1)
    assert steps[0][1] == pytest.approx((1 / 9.65) ** 0.2)


def test_the_key_s_prizes_fill_its_use(cut: Callable[..., Version]) -> None:
    page = json.loads(SkeletonKey(Source.for_version(build := cut()), build.version).page().text)
    rows = page["_tables"]["prizes"]["rows"]
    assert [(one["prize"], one["quantity"]) for one in rows[:3]] == [
        ("Prisma Bubbles", 1), ("Cosmic Balls", 1), ("Gold Balls", 125)]
    assert (rows[0]["chance"], rows[1]["chance"]) == (0.22, pytest.approx(0.1248))
    assert (rows[-1]["quantity"], rows[-1]["chance"]) == (64000, pytest.approx(0.6552 * (1 - (9 / 9.65) ** 0.2)))
    assert sum(one["chance"] for one in rows) == pytest.approx(1)

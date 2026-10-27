"""``Module:SkeletonKey/data.json`` on build 1.22, and the stepped amount it expands."""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.items.skeleton_key import SkeletonKey, Unstepped, stepped


def test_a_stepped_amount_is_each_step_with_its_chance() -> None:
    steps = stepped("125*Math.pow(2,Math.floor(9.65*Math.pow(c.randomFloat(),5)))")
    assert [amount for amount, _ in steps] == [125 * 2**n for n in range(10)]
    assert sum(chance for _, chance in steps) == pytest.approx(1)
    assert steps[0][1] == pytest.approx((1 / 9.65) ** 0.2)
    with pytest.raises(Unstepped):
        stepped("c.randomInt(1,5)")


def test_the_key_s_prizes_fill_its_use(cut: Callable[..., Version]) -> None:
    page = json.loads(SkeletonKey(Source.for_version(build := cut()), build.version).page().text)
    rows = page["_tables"]["prizes"]["rows"]
    assert [(one["prize"], one["quantity"]) for one in rows[:3]] == [
        ("Prisma Bubbles", 1), ("Cosmic Balls", 1), ("Gold Balls", 125)]
    assert (rows[0]["chance"], rows[1]["chance"]) == (0.22, pytest.approx(0.1248))
    assert (rows[-1]["quantity"], rows[-1]["chance"]) == (64000, pytest.approx(0.6552 * (1 - (9 / 9.65) ** 0.2)))
    assert sum(one["chance"] for one in rows) == pytest.approx(1)

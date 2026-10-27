"""Values a changelog compares whole: a model declaring ``Meta.whole`` has one
sentence in ``SAID``, and a curve-, range- or growth-shaped model declares it."""

from __future__ import annotations

import importlib
import pkgutil
import re

from idleonwikibot import models
from idleonwikibot.core.diff.subjects import SAID, UNRESOLVED, said_of
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve

#: A model named as a curve, a scaling, a range or a growth is one value.
SHAPED = re.compile(r"(Curve|Scaling|Range|Growth)$")


def _models() -> list[type[Model]]:
    for info in pkgutil.walk_packages(models.__path__, prefix=f"{models.__name__}."):
        importlib.import_module(info.name)
    found: list[type[Model]] = []
    pending = list(Model.__subclasses__())
    while pending:
        one = pending.pop()
        # A code fact's record (`facts/`) is never published, so never compared.
        if one.__module__.startswith(f"{models.__name__}."):
            found.append(one)
        pending += one.__subclasses__()
    return found


def test_a_model_is_whole_exactly_where_it_has_a_sentence() -> None:
    declared = {one for one in _models() if one.meta("whole", False)}
    assert declared == set(SAID)


def test_a_curve_range_or_growth_shaped_model_is_compared_whole() -> None:
    shaped = [one.__name__ for one in _models() if SHAPED.search(one.__name__) and not one.meta("whole", False)]
    assert shaped == []


def test_a_curve_reads_in_the_per_level_notation() -> None:
    def said(**curve: object) -> str | None:
        found = said_of(LevelCurve, curve, UNRESOLVED)
        return found.said if found else None

    assert said(kind="add", per=2, base=0) == "{2 per level}"
    assert said(kind="decay", x1=60, x2=100) == "{60 × level ÷ (100 + level)}"
    assert said(kind="constant", base=5) == "5"

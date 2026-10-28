"""What Minau's measurements multiply by: the reader on a snippet written the
way the minified bundle writes it, and the measurement rows on build 1.22."""

from __future__ import annotations

import math
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_5.the_caverns.measurements.measurement_rules import (
    MEASUREMENT_RULES,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_5.the_caverns.camp import measurement_rows

Q = 'c.asNumber(a.engine.getGameAttribute("DNSM").h.HoleozDNm)'
H = 'a.engine.getGameAttribute("DNSM").h.HoleozDNm'
LOG = "k._customBlock_getLOG=function(e){return Math.log(Math.max(e,1))/2.30259};"
QTY = (f'q._customBlock_Holes=function(e,t,i){{if("MeasurementQTYfound"==e){{if(0==t)return e=1,99==i?k._customBlock_getLOG({Q}):{H};'
       f'if(1==t)return e=1,99==i?{Q}/14:{H};if(5==t)return 0;'
       f'return 10==t?(e=1,99==i?Math.max(0,k._customBlock_getLOG({Q})-2):{H}):0}}')
MULTI = ('if("MeasurementMulti"==e)return 5>m._customBlock_Holes("MeasurementQTYfound",t,99)?'
         '1+18*m._customBlock_Holes("MeasurementQTYfound",t,99)/100:1+(18*m._customBlock_Holes("MeasurementQTYfound",t,99)'
         '+8*(m._customBlock_Holes("MeasurementQTYfound",t,99)-5))/100;return 0};')


def test_the_rules_are_read() -> None:
    source = (LOG + QTY + MULTI).encode()
    record = table(MEASUREMENT_RULES.read(parse(source).root_node, source))
    assert record["types"] == {"0": "(log(max(L, 1)) / 2.30259)", "1": "L/14", "5": None,
                               "10": "max(0,(log(max(L, 1)) / 2.30259)-2)"}
    assert (record["below"], record["low"], record["high"], record["per"]) == (5, 18, 8, 100)


def test_another_multiplier_is_refused() -> None:
    source = (LOG + QTY + 'if("MeasurementMulti"==e)return 2;return 0};').encode()
    with pytest.raises(FactNotFound):
        MEASUREMENT_RULES.read(parse(source).root_node, source)


def multiplier(formula: str, quantity: float) -> float:
    return float(eval(formula.replace("L", repr(quantity)), {"max": max, "log": math.log}))  # noqa: S307


def test_multipliers(cut: Callable[..., Version]) -> None:
    rows = measurement_rows(Source.for_version(cut()))
    assert all("multiFormula" in row for row in rows)
    tome = rows[0]["multiFormula"]  # Tome Score: x = score / 2500
    assert multiplier(tome, 2500 * 4) == pytest.approx(1 + 0.18 * 4)
    assert multiplier(tome, 2500 * 7) == pytest.approx(1 + 0.18 * 7 + 0.08 * 2)

"""What Minau's measurements multiply by: the reader on a snippet written the way the minified bundle writes
it."""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.facts.world_5.the_caverns.measurements.measurement_rules import (
    MEASUREMENT_RULES,
)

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

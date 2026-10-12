"""The most an alchemy bubble's bonus counts for, read where the game uses it.

The reader is checked on a snippet written the way the minified bundle writes
it; the bubbles on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world2.bubble_caps import read_bubble_caps
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.alchemy import cauldrons

BUBBLES = 'a.engine.getGameAttribute("DNSM").h.AlchBubbles.h.'
VIALS = 'a.engine.getGameAttribute("DNSM").h.AlchVials.h.'


def read(body: str) -> dict[str, object]:
    source = f"function f(){{{body}}}".encode()
    return dict(read_bubble_caps(parse(source).root_node, source))


def test_each_capped_read() -> None:
    record = read(f"x=Math.min(20,c.asNumber({BUBBLES}Y13));y=Math.min(.35,c.asNumber({BUBBLES}Y4)/100);"
                  f"z=Math.max(.05,1-(c.asNumber({VIALS}AlchBubbleCost)+c.asNumber({BUBBLES}BubbleCost))/100);"
                  f"w=c.asNumber({BUBBLES}Free);")
    caps = {one["key"]: one for one in record["caps"]}  # type: ignore[attr-defined]
    assert (caps["Y13"]["most"], caps["Y4"]["most"]) == (20, 35)
    assert caps["BubbleCost"] == {"key": "BubbleCost", "most": 95, "sharedWith": ["AlchVials.AlchBubbleCost"]}
    assert "Free" not in caps


def test_the_kazam_bubbles_carry_their_caps(extracted: Callable[[str], Version]) -> None:
    rows = {row["name"]: row for row in cauldrons(Source.for_version(extracted("1.22")))["Kazam Cauldron"]}
    assert (rows["STARTUE EXP"]["cap"], rows["GIFTS ABOUND"]["cap"], rows["CODFREY RULZ OK"]["cap"]) == (50, 35, 20)
    assert rows["UNDEVELOPED COSTS"]["capSharedWithVial"] is True

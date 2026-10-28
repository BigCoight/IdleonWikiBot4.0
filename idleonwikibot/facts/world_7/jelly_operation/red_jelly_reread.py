"""How the Red Jellyfish re-reads the Spelunking pages it keeps.

Using it (its READ button) walks the chapters it holds a page total for::

    Menagerie[0][6] > 0 && for each chapter with Menagerie[4][chapter] > 0:
        o = 0 | Math.min(Math.ceil(MenagerieStuff("RedJellyReadingMulti", 0, 0) / 3 + random(0, 3)), 7)
        o times, for each bonus of the chapter from the last:
            if (random() < Math.min(.5, (l + .5) / 4) && total >= the bonus's page requirement || it is the first)
                { Spelunk[8][bonus] += RedJellyReadingMulti * PageReadingLVgains(total); break }
    Menagerie[0][6] = 0

so each chapter is re-read a few times, each re-read tries the chapter's bonuses
from the last, and the first one a draw raises gains levels. The days kept
(``Menagerie[0][6]``) grow by one each day while the jellyfish is out
(``1 == SideJellyUnlocked(2) && (Menagerie[0][6] += 1)``) and give the
re-reading multiplier, ``floor(max(1, days^0.74))``. No table holds the numbers.

**The pieces are read together, and every one must match**: the day counter, the screen's
test, the rule's and the reset are one slot, and the whole loop's shape is a piece, so a
change to how a try ends or what it gains refuses the fact, and the Menagerie page's
prose of it is not left stale.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.values import dug
from idleonwikibot.models.world_7.jelly_operation.red_jelly_reread import RedJellyReread
from idleonwikibot.repos._core.places import Place

CHAPTERS = "CustomLists.h.SpelunkChapters"

#: The try: a draw, the chapter's total against the bonus's page requirement, or the chapter's first
#: bonus; a raised bonus gains levels and ends the re-read.
TRY = f"""if (min($cap, ($_ + $offset) / $over) > random.randomFloat() && $_ >= {CHAPTERS}[$_][round({CHAPTERS}[$_].length - ($_ + 1))][$column] || round({CHAPTERS}[$_].length - ($_ + 1)) == 0) {{
  Spelunk[8][round($_ * $_ + round({CHAPTERS}[$_].length - ($_ + 1)))] = MenagerieStuff("RedJellyReadingMulti", 0, 0) * Spelunk("PageReadingLVgains", $_, 0) + Spelunk[8][$_];
  PopupType = $_;
  DummyText2 = "SpelunkRead";
  DummyNumber2 = $_;
  DummyNumber3 = $_;
  engine.createRecycledActor($_, $_, $_, 0);
  break;
}}"""


def _record(holes: dict[str, Json]) -> Record:
    slots = {dug(holes, int, name) for name in ("days", "reset", "rule_days", "tick_days")}
    if holes["keeps"] != holes["jelly"]:
        raise FactNotFound(f"side jelly {holes['jelly']} keeps days and side jelly {holes['keeps']} keeps page totals")
    if len(slots) != 1:
        raise FactNotFound(
            f"the days kept are in slot {holes['tick_days']} when they grow, {holes['days']} on the button, "
            f"{holes['rule_days']} in the multiplier and {holes['reset']} on the reset"
        )
    kept = ("divisor", "spread", "most", "cap", "offset", "over", "column", "power", "jelly", "days")
    return {name: holes[name] for name in kept}


RED_JELLY_REREAD = Fact(
    name="red_jelly_reread",
    at=WHOLE_FILE,
    about="how the Red Jellyfish keeps days and re-reads the page totals it keeps",
    read=Pieces(
        anchor=(Literal("RedJellyReadingMulti"), Literal("BloodcellDaily"), Literal("PageReadingLVgains")),
        pieces=(
            "0 | min(ceil(MenagerieStuff(\"RedJellyReadingMulti\", 0, 0) / $divisor"
            " + random.randomFloatBetween(0, $spread)), $most)",
            Same(TRY),
            Same("this._PersonalNUM == 3 && IsXYmouseWithinBounds($_, $_, $_, $_) == 1 && Menagerie[0][$days] > 0"),
            Same("Menagerie[4][$_] > 0"),
            "Menagerie[0][$reset] = 0",
            "floor(max(1, pow(Menagerie[0][$rule_days], $power)))",
            "1 == MenagerieStuff(\"SideJellyUnlocked\", $jelly, 0)"
            " && (Menagerie[0][$tick_days] = round(Menagerie[0][$tick_days] + 1))",
            Same("1 == MenagerieStuff(\"SideJellyUnlocked\", $keeps, 0)"
                 " && (Menagerie[4][$_] = Menagerie[4][$_] + ItemQuantity[$_])"),
        ),
        holes={
            "divisor": Number(),
            "spread": Number(),
            "most": Int(),
            "cap": Number(),
            "offset": Number(),
            "over": Number(),
            "column": Int(),
            "days": Int(),
            "reset": Int(0, 10),
            "rule_days": Int(),
            "power": Number(),
            "jelly": Int(),
            "keeps": Int(),
            "tick_days": Int(),
        },
        record=_record,
    ),
    gives=RedJellyReread,
    place=Place("Jelly Operation"),
)

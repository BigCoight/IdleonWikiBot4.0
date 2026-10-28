"""What the code checks before it hands a talent book over: a chat phrase, a kill, an island.

Three handlers give books whose source the grant alone does not say:

- **Chat**: ``if ("PHRASE" == this._ChatBubbleText) if (-1 == SkillLevelsMAX[t])``:
  typing the phrase unlocks talent ``t``. The phrase is kept as the game
  compares it in mixed case, where it compares an upper-case copy too.
- **Kills**: ``("m1" == this._MonsterType || "m2" == this._MonsterType) && 0 < Tasks[2][s][r]
  && (...) && K * (1 + P * Tasks[2][s][r] / 100) > randomFloat() && (.5 < randomFloat()
  ? DropSomething("TalentBook1", "CODE" + ...) : DropSomething("TalentBook1", "CODE" + ...))``:
  killing one of the monsters with merit row ``r`` of shop ``s`` bought drops a
  book at ``K``, times ``1 + P%`` per purchase, one of the books by an even split.
- **Islands**: ``if (N == this._GenINFO[1]) ... DropSomething("TalentBook1", CODE, ...)``:
  island ``N``'s shop sells the book, at chance ``F`` where ``F > randomFloat()`` guards it.

The handlers are found from the phrase's field and the book's name; each test
is read by a pattern on its canonical tree.
"""

from __future__ import annotations

from typing import TypedDict

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.composite import Entry, OneOf
from idleonwikibot.facts.shapes.gathered import Parts
from idleonwikibot.facts.shapes.holes import Int, Number, Raw, Text
from idleonwikibot.facts.shapes.inside import Every
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class ChatRow(TypedDict):
    """One of ``TalentBookConditionsRecord.chat``."""

    talent: int
    phrase: str


class KillRow(TypedDict):
    """One of ``TalentBookConditionsRecord.kills``."""

    codes: list[str]
    monsters: list[str]
    shop: int
    row: int
    chance: int | float
    per_purchase: int


class IslandRow(TypedDict):
    """One of ``TalentBookConditionsRecord.islands``."""

    code: str
    island: int
    chance: int | float | None

class TalentBookConditionsRecord(Model):
    """The ``talent_book_conditions`` record."""

    #: Each phrase and the talent it unlocks.
    chat: list[ChatRow]
    #: Each kill drop: its books' codes, the monsters, the merit row, the chance and its growth per purchase.
    kills: list[KillRow]
    #: Each island book: its code, the island's index and the chance guarding it.
    islands: list[IslandRow]


BOOK = Literal("TalentBook1")
#: A chat phrase unlocking a talent: the phrase as typed, beside its upper-cased copy or alone,
#: where the talent is not yet unlocked.
UNLOCKED = "{ if (SkillLevelsMAX[$talent] == -1) { $$$ } else { $$$ } $$$ } else { $$$ }"
CHAT = Collect(
    (
        f"if ($_._ChatBubbleText.toUpperCase() == $_ || $phrase == $_._ChatBubbleText) {UNLOCKED}",
        f"if ($phrase == $_._ChatBubbleText || $_) {UNLOCKED}",
        f"if ($phrase == $_._ChatBubbleText) {UNLOCKED}",
    ),
    {"talent": Int(), "phrase": Text()},
    anchor=Name("_ChatBubbleText"),
    least=0,
    order=("talent", "phrase"),
)
#: A kill drop: the monsters tested (or every monster but those), a merit row
#: bought, a chance grown per purchase, and two books split evenly.
DROPS = (
    "Tasks[2][$shop][$row] > 0 && $$$ && $chance * (1 + $per_purchase * Tasks[2][$_][$_] / 100) > random.randomFloat()"
    " && $codes"
)
KILLS = Collect(
    (f"$monsters && {DROPS}", f"$monsters || ($$$, {DROPS})"),
    {
        "codes": Every('DropSomething("TalentBook1", $code + $_, $$$)', {"code": Text()}, flat=True, least=2),
        "monsters": Entry(OneOf((
            ("tested", "$monsters", {"monsters": Parts("$_._MonsterType == $monster", {"monster": Text()})}),
            ("all but", "$monsters", {"monsters": Parts("$_._MonsterType != $monster", {"monster": Text()}, joined="&&")}),
        ), key=None), "monsters"),
        "shop": Int(), "row": Int(), "chance": Number(), "per_purchase": Int(),
    },
    anchor=BOOK,
    least=0,
    order=("codes", "monsters", "shop", "row", "chance", "per_purchase"),
)
#: An island's shop: the book in the branch testing the island, behind a chance or not.
ISLANDS = Collect(
    'DropSomething("TalentBook1", $code, $$$)',
    {"code": Raw()},
    anchor=BOOK,
    tests=(("$island == $_._GenINFO[1]", {"island": Int()}),),
    optional=(("$chance > random.randomFloat()", {"chance": Number()}),),
    least=0,
    order=("code", "island", "chance"),
)

#: What the code checks before it hands a talent book over.
TALENT_BOOK_CONDITIONS = Fact(
    name="talent_book_conditions",
    at=WHOLE_FILE,
    about="what the code checks before it hands a talent book over: a chat phrase, a kill, an island",
    read=Join(
        {"chat": CHAT, "kills": KILLS, "islands": ISLANDS},
        some="no chat phrase, kill or island hands a talent book over",
    ),
    gives=TalentBookConditionsRecord,
    place=Place("Talent Book Library"),
)

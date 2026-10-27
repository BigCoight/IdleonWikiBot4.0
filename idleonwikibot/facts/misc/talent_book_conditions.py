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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.talent_books import TalentBookConditions
from idleonwikibot.models._core.base import Model


class TalentBookConditionsRecord(Model):
    """The ``talent_book_conditions`` record."""

    #: Each phrase and the talent it unlocks.
    chat: list[dict[str, object]]
    #: Each kill drop: its books' codes, the monsters, the merit row, the chance and its growth per purchase.
    kills: list[dict[str, object]]
    #: Each island book: its code, the island's index and the chance guarding it.
    islands: list[dict[str, object]]


#: What the code checks before it hands a talent book over.
TALENT_BOOK_CONDITIONS = Fact(
    name="talent_book_conditions",
    at=WHOLE_FILE,
    about="what the code checks before it hands a talent book over: a chat phrase, a kill, an island",
    read=TalentBookConditions(),
    gives=TalentBookConditionsRecord,
)

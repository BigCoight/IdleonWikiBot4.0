"""The lines the game's code hands its dialogue box, with who says them.

Most of what a boss or a scene character says is in no data section: it is the
text argument of a call to the dialogue box, ``_customBlock_DialogueETC(speaker,
text, x, y)``, or a line an actor pushes onto a list of its own
(``_DeadDialogue``, King Doot's ``_KingDootSays``) and later says at random.
This reads both.

**A line is grouped by where the code says it**, as ``<behaviour>.<event>``
(``SceneEvents_136._customEvent_AttackBoss``); a call in a logic function rather
than a behaviour is grouped by the function. The headings a reader would give
these groups ("Attacks", "Defeat") are not the game's and are not invented here.

**A list's speaker is proved by use**: the dialogue call in the same behaviour
whose text reads the list (``this._DeadDialogue[...]``, or the same list through
a captured ``this``). A list is one only where every push to it is a literal
string; ``_DeadDialogue`` pushed and never spoken is refused.

**A line whose text is computed is counted, not published.** A call whose text
or speaker is anything but literals has no text to read, so it is recorded by
speaker and place in ``computed``, and the lines the code does write out are
published beside it. A text joined from literals and named terms alone --
``"Yo_"+UserInfo[0]+",_IdleOn_is_now..."`` -- is also kept as its parts, under
``spliced``: each part a literal or ``{"term": <name>}`` (as
:func:`core.logic.run_rule.term_name` names it), for a repository that knows
what a term stands for.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.dialogue import DialogueLines
from idleonwikibot.models._core.base import Model


class Line(Model):
    """One of ``DialogueRecord.lines``."""

    speaker: str
    group: str
    text: str


class Computed(Model):
    """One of ``DialogueRecord.computed``."""

    speaker: str | None
    group: str


class Part(Model):
    """One of ``Spliced.parts``."""

    term: str


class Spliced(Model):
    """One of ``DialogueRecord.spliced``."""

    speaker: str
    group: str
    parts: list[str | Part]


class DialogueRecord(Model):
    """The ``dialogue`` record."""

    lines: list[Line]
    computed: list[Computed]
    spliced: list[Spliced] | None = None


DIALOGUE_LINES = Fact(
    name="dialogue",
    at=WHOLE_FILE,
    about="every line the code hands the dialogue box, by speaker and place",
    read=DialogueLines(),
    gives=DialogueRecord,
)

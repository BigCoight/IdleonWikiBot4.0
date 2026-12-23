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
:func:`core.logic.term_names.term_name` names it), for a repository that knows
what a term stands for.
"""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.composite import MemberOf
from idleonwikibot.facts.shapes.holes import Code
from idleonwikibot.facts.shapes.inside import Readings
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.payouts import CodePlace
from idleonwikibot.facts.shapes.sites import CallSites
from idleonwikibot.facts.shapes.texts import Folded, Joined, MemberNames
from idleonwikibot.facts.shapes.values import dug, entries, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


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


#: The list an actor keeps its random last words in.
LAST_WORDS = "_DeadDialogue"


def _lists(pushes: Sequence[dict[str, Json]]) -> set[tuple[str, str]]:
    """By behaviour, the lists it fills with literal strings and nothing else."""
    texts: dict[tuple[str, str], bool] = {}
    for one in pushes:
        texts[_where(one)] = texts.get(_where(one), True) and dug(one, str, "line", "line").startswith('"')             and isinstance(dug(one, dict, "line")["text"], str)
    return {where for where, only_text in texts.items() if only_text}


def _where(push: dict[str, Json]) -> tuple[str, str]:
    return dug(push, str, "receiver", "group").split(".")[0], dug(push, str, "receiver", "list")


def _record(parts: dict[str, Json]) -> Record:
    """The lines said, and each list's lines said by the call that reads it.

    Raises:
        FactNotFound: If there is no dialogue call, or a behaviour keeps last
            words no call of it speaks.
    """
    calls = rows(parts, "calls")
    pushes = [one for one in rows(parts, "pushes") if dug(one, str, "receiver", "list").startswith("_")]
    if not calls:
        raise FactNotFound("no call to the dialogue box")
    lists = _lists(pushes)
    lines: list[Json] = []
    computed: list[Json] = []
    spliced: list[Json] = []
    speakers: dict[tuple[str, str], str] = {}
    for one in calls:
        speaker, group, said = dug(one, dict, "speaker")["speaker"], dug(one, str, "speaker", "group"), table(one["text"])
        read = {(group.split(".")[0], dug(name, str)) for name in entries(said, "lists")} & lists
        if isinstance(speaker, str) and read:
            speakers.update(dict.fromkeys(read, speaker))
        elif isinstance(speaker, str) and isinstance(said["text"], str):
            lines.append({"speaker": speaker, "group": group, "text": said["text"]})
        else:
            computed.append({"speaker": speaker if isinstance(speaker, str) else None, "group": group})
            if isinstance(speaker, str) and said["parts"] is not None:
                spliced.append({"speaker": speaker, "group": group, "parts": said["parts"]})
    for where in lists - set(speakers):
        if where[1] == LAST_WORDS:
            raise FactNotFound(f"{where[0]} keeps {LAST_WORDS} and no call of it speaks them")
    lines += [{"speaker": speakers[_where(one)], "group": ".".join(_where(one)), "text": dug(one, dict, "line")["text"]}
              for one in pushes if _where(one) in lists and _where(one) in speakers]
    return {"lines": list(lines), "computed": list(computed), "spliced": list(spliced)}


DIALOGUE_LINES = Fact(
    name="dialogue",
    at=WHOLE_FILE,
    about="every line the code hands the dialogue box, by speaker and place",
    read=Join(
        {
            "calls": CallSites("_customBlock_DialogueETC", ("speaker", "text"), {
                "speaker": Readings({"speaker": Folded(), "group": CodePlace()}),
                "text": Readings({"text": Folded(), "lists": MemberNames("_"), "parts": Joined()}),
            }),
            # The lists the behaviours fill: one a call's text reads is spoken by it.
            "pushes": CallSites("push", ("line",), {"line": Readings({"text": Folded(), "line": Code()})},
                                receiver=Readings({"list": MemberOf(of="this"), "group": CodePlace()})),
        },
        record=_record,
    ),
    gives=DialogueRecord,
    place=Place("NPCs"),
)

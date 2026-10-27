"""Kills that hand time to another screen, and what that screen spends it on.

``MonsterKill`` holds a clause per talent whose enhancement turns kills into
time elsewhere::

    GetTalentNumber(1, 362) > .5 && TalentEnh(362) > .5 && .5 > random.randomFloat() && AFKcode("Pets", 3)

``AFKcode(key, t)`` adds ``t`` to one behaviour's elapsed counter
(``"Pets"``: ``ActorEvents_548._GenINFO[35]``), and that behaviour spends the
counter: each assignment whose value reads it is a place the time advances
(``OptionsListAccount[87] = this._GenINFO[35] + OptionsListAccount[87]``).
``callers`` says where a kill reaches ``MonsterKill`` at all.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    function_body,
    place_of,
)
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.models.world_4.breeding.kill_time import KillTime
from idleonwikibot.repos._core.places import Place

SKIP = (
    "GetTalentNumber(1, $talent) > $_ && TalentEnh($enhanced) > $_ && $chance > random.randomFloat()"
    " && AFKcode($afk, $seconds)",
    {"talent": Int(0, 10**4), "enhanced": Int(0, 10**4), "chance": Number(0, 1), "afk": Text(),
     "seconds": Number(0, 10**6)},
)
BRANCH = ("$_ == $afk", {"afk": Text()})
COUNTER = (
    "PixelHelperActor[$_].behaviors.getBehavior($behaviour)._GenINFO[$slot] = $_",
    {"behaviour": Text(), "slot": Int(0, 10**4)},
)
CALL = b"_customBlock_MonsterKill("


def _skips(root: Node, source: bytes) -> list[dict[str, Any]]:
    found = []
    for node in canonical_of(function_body(root, source, "MonsterKill")).walk():
        read = read_on(SKIP[0], node, SKIP[1])
        if read is not None and read["talent"] == read["enhanced"]:
            found.append({key: read[key] for key in ("talent", "chance", "afk", "seconds")})
    if not found:
        raise FactNotFound("kill_time: MonsterKill holds no enhanced talent's AFKcode clause")
    return found


def _counter(root: Node, source: bytes, afk: str) -> tuple[str, int]:
    """The behaviour and ``_GenINFO`` slot ``AFKcode(afk, t)`` adds ``t`` to."""
    for node in canonical_of(function_body(root, source, "AFKcode")).walk():
        if node.kind != "ternary" or len(node.children) < 2:  # noqa: PLR2004 -- a test and a branch
            continue
        test = read_on(BRANCH[0], node.children[0], BRANCH[1])
        if test is None or test["afk"] != afk:
            continue
        counter = read_on(COUNTER[0], node.children[1], COUNTER[1])
        if counter is None:
            raise FactNotFound(f"kill_time: AFKcode's {afk!r} branch adds to no behaviour's counter")
        return str(counter["behaviour"]), int(counter["slot"])
    raise FactNotFound(f"kill_time: AFKcode has no {afk!r} branch")


def _reads(node: Canon, wanted: str) -> bool:
    return any(text(one) == wanted for one in node.walk())


def _spends(prototype: Node, slot: int) -> list[str]:
    """Each target the behaviour adds its counter to, as the code writes it, in the code's order."""
    counter = f"this._GenINFO[{slot}]"
    found: list[str] = []
    for node in sorted(canonical_of(prototype).walk(), key=lambda one: one.start):
        if node.kind != "assign" or len(node.children) != 2:  # noqa: PLR2004 -- a target and a value
            continue
        target = text(node.children[0])
        if target != counter and _reads(node.children[1], counter) and target not in found:
            found.append(target)
    return found


def _callers(root: Node, source: bytes, prototypes: dict[str, Node]) -> list[str]:
    """Where ``MonsterKill`` is called; its definition (``_customBlock_MonsterKill=function``) is not a call."""
    found: set[str] = set()
    at = source.find(CALL)
    while at != -1:
        node = root.descendant_for_byte_range(at, at + len(CALL) - 1)
        member = node.parent if node is not None else None
        if member is not None and member.type == "member_expression" and member.parent is not None \
                and member.parent.type == "call_expression":
            found.add(place_of(prototypes, member, source))
        at = source.find(CALL, at + 1)
    return sorted(found)


def read_kill_time(root: Node, source: bytes) -> Record:
    """The clauses, each key's spends and the callers.

    Raises:
        FactNotFound: If no clause is found, or a clause's key reaches no counter that is spent.
    """
    skips = _skips(root, source)
    prototypes = behaviour_prototypes(root, source)
    spends: dict[str, list[str]] = {}
    for afk in sorted({one["afk"] for one in skips}):
        behaviour, slot = _counter(root, source, afk)
        prototype = prototypes.get(f"scripts.{behaviour}")
        if prototype is None:
            raise FactNotFound(f"kill_time: {behaviour} has no prototype")
        spends[afk] = _spends(prototype, slot)
        if not spends[afk]:
            raise FactNotFound(f"kill_time: {behaviour} never spends _GenINFO[{slot}]")
    return {"skips": skips, "spends": spends, "callers": _callers(root, source, prototypes)}


KILL_TIME = Fact(
    name="kill_time",
    at=WHOLE_FILE,
    about="kills that hand time to another screen through an enhanced talent, and what that screen spends it on",
    read=read_kill_time,
    gives=KillTime,
    publish=OneRow("kills", place=Place("Breeding")),
)

"""When a save was taken, and which builds could have been running.

A save and a rule have to come from the same build or a disagreement between
them means nothing, and it looks exactly like a defect. The brief for this work
said the pairing was unproven and had to be established before anything rested
on it. It can be, and from evidence rather than filenames.

**The save says when it was taken.** ``TimeAway.GlobalTime`` is the moment the
game last wrote it. Two of the four files under ``outside_data/saves/`` are named
for a different day than their own clock gives, so the filename is not used for
anything.

**The save says what the server was serving.** The game has no version number of
its own -- it reads one from the server (decision 27) -- and the save keeps the
server's whole variable table, ``GameVERSION`` among it.

**The bundle says which of those it will run against.** ``_event_PLAY`` refuses
to start unless the server agrees::

    if (136 == getServerVarLoad("GameVERSION") || 137 == getServerVarLoad("GameVERSION"))

So a build states the versions it accepts, and a save states the version it was
served. Intersecting the two narrows a save to the builds that could have been
running it. Measured across all 49 archived builds, the accepted numbers rise
strictly with the hand-assigned labels -- 1.00 accepts 111 and 112, 1.20b accepts
136 and 137 -- which is an independent check on labels nobody could otherwise
verify.

**What this does not claim.** A build accepts two numbers and nothing in the
bundle says which of the two is its own. Both readings order the 49 builds
identically, so the ambiguity costs nothing here and is not resolved by
guessing: this returns the *set* a build accepts, and a save is paired with
every build that accepts its number. Narrowing further is the caller's job, and
``tools/save_pairing.py`` does it with the second, independent signal of which
keys a build's serialiser writes.
"""

from __future__ import annotations

import datetime as dt
import json
from typing import Any

from tree_sitter import Node, Tree

#: The engine's accessor for a server variable. Its single string argument names
#: the variable.
SERVER_VAR = "getServerVarLoad"

#: The variable the launch check compares.
GAME_VERSION = "GameVERSION"

#: Not a build number. The server serves 9999 while it is down, and every build
#: tests for it in the same place to raise a different popup. Counting it would
#: put one impossible version in all 49 accepted sets.
MAINTENANCE = 9999


def _text(node: Node) -> str:
    raw = node.text
    return raw.decode("utf-8", errors="replace") if raw is not None else ""


def _reads_game_version(node: Node) -> bool:
    """True when this node is a ``getServerVarLoad("GameVERSION")`` call."""
    if node.type != "call_expression":
        return False
    function = node.child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return False
    prop = function.child_by_field_name("property")
    if prop is None or _text(prop) != SERVER_VAR:
        return False
    arguments = node.child_by_field_name("arguments")
    if arguments is None:
        return False
    named = [one for one in arguments.named_children if one.type != "comment"]
    return len(named) == 1 and _text(named[0]).strip("\"'") == GAME_VERSION


def accepted_versions(tree: Tree) -> frozenset[int]:
    """Every ``GameVERSION`` this build will start against.

    Read off the AST rather than the text: the minified alias in front of
    ``getServerVarLoad`` is a different letter in different builds, and a
    pattern written around one of them silently returns nothing for the rest.
    """
    found: set[int] = set()
    stack = [tree.root_node]
    while stack:
        node = stack.pop()
        stack.extend(node.children)
        if node.type != "binary_expression":
            continue
        operator = node.child_by_field_name("operator")
        left = node.child_by_field_name("left")
        right = node.child_by_field_name("right")
        if operator is None or left is None or right is None:
            continue
        if _text(operator) not in ("==", "==="):
            continue
        for number, call in ((left, right), (right, left)):
            if number.type == "number" and _reads_game_version(call):
                found.add(int(_text(number)))
    return frozenset(found - {MAINTENANCE})


def taken_at(raw: dict[str, Any]) -> dt.datetime | None:
    """When the game last wrote this save, in UTC.

    ``None`` when the save has no ``TimeAway`` -- which no real save lacks, but a
    hand-written fixture does, and a fixture is allowed to be undated rather than
    to raise.
    """
    away = raw.get("TimeAway")
    if isinstance(away, str):
        away = json.loads(away)
    if not isinstance(away, dict):
        return None
    stamp = away.get("GlobalTime")
    if not isinstance(stamp, (int, float)):
        return None
    return dt.datetime.fromtimestamp(float(stamp), tz=dt.UTC)


def served_version(raw: dict[str, Any]) -> int | None:
    """The ``GameVERSION`` the server was serving when this save was written.

    ``servervars`` is not an engine attribute and never passes through the save
    key table -- the server writes it and nothing in the bundle does -- so it is
    read straight off the file.
    """
    variables = raw.get("servervars")
    if isinstance(variables, str):
        variables = json.loads(variables)
    if not isinstance(variables, dict):
        return None
    version = variables.get(GAME_VERSION)
    return int(version) if isinstance(version, (int, float)) else None

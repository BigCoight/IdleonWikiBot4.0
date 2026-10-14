"""What the game's code does with a talent's bonuses beyond its formula: bounds, buff times and casts.

Three kinds of rule, each read wherever the bundle writes it:

- **Bounds**: a bonus read inside ``Math.min(n, ...)`` or ``Math.max(n, ...)``, alone or as a
  multiplier ``1 + bonus / 100``::

      Math.min(4, GetTalentNumber(2, 483))                       # bonus 2 at most 4
      Math.min(1.012, 1 + GetTalentNumber(1, 59) / 100)           # bonus 1 at most 1.2

  A bound is kept only where every read of that bonus carries the same one (a read only compared,
  ``0 < bonus``, takes no value and is not counted); a bonus read bare somewhere else is not
  bounded there, and is listed in ``partial``.
- **Buff times**: ``AddBuffType(t, seconds)``, a fixed number of seconds, the talent's own bonus,
  or a number raised by another talent's bonus in percent (a talent started with different times
  in different places is listed in ``mixed_buffs``)::

      AddBuffType(318, 360)
      AddBuffType(302, Math.ceil(30 * (1 + GetTalentNumber(1, 424) / 100)))

- **Casts**: a talent whose cast picks another talent's attack by chance, in ``if (t == e)``::

      .45 > c.randomFloat() ? CastAttackofID1(451) : .6 > c.randomFloat() ? CastAttackofID1(466)
          : CastAttackofID1(467)

  read as each attack and the chance it is picked (0.45, 0.55 x 0.6, the rest).
"""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: A read of a talent's bonus: ``GetTalentNumber(k, t)`` or, across the account, ``getbonus2(k, t, -1)``.
READ = re.compile(r"^\w+\._customBlock_(?:GetTalentNumber\((\d+),\s*(\d+)\)|getbonus2\((\d+),\s*(\d+),\s*-1\))$")
#: A call of the block that starts a buff, and of the one that casts a talent's attack.
BUFF = re.compile(r"_customBlock_AddBuffType$")
CAST = re.compile(r"^\w+\._customBlock_CastAttackofID1\((\d+)\)$")
#: The draw a cast's chance is compared with.
DRAW = re.compile(r"^c\.randomFloat\(\)$")
CALLS = "(call_expression function: (_) @function arguments: (arguments) @arguments) @call"
IFS = "(if_statement condition: (parenthesized_expression (binary_expression) @test) consequence: (_) @then) @if"


def _number(node: Node, source: bytes) -> float | None:
    node = unwrapped(node)
    if node.type == "number":
        return float(text_of(node, source))
    if node.type == "unary_expression" and text_of(node, source).startswith("-"):
        inner = _number(node.named_children[0], source)
        return None if inner is None else -inner
    return None


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


def _up(node: Node) -> Node | None:
    """The node's parent, past brackets."""
    parent = node.parent
    while parent is not None and parent.type == "parenthesized_expression":
        parent = parent.parent
    return parent


def _bound(read: Node, source: bytes) -> tuple[str, float] | None:
    """The bound a read of a bonus is held to, as ``("most" | "least", value of the bonus)``."""
    node, percent = read, False
    parent = _up(node)
    if parent is not None and parent.type == "binary_expression" and text_of(_field(parent, "operator"), source) == "/" \
            and _number(_field(parent, "right"), source) == 100:
        grand = _up(parent)
        if grand is not None and grand.type == "binary_expression" \
                and text_of(_field(grand, "operator"), source) == "+" \
                and 1 in (_number(_field(grand, "left"), source), _number(_field(grand, "right"), source)):
            node, percent = grand, True
            parent = _up(node)
    if parent is None or parent.type != "arguments":
        return None
    call = parent.parent
    function = text_of(_field(call, "function"), source) if call is not None else ""
    if function not in ("Math.min", "Math.max") or len(parent.named_children) != 2:
        return None
    other = next(one for one in parent.named_children if one.id != node.id and unwrapped(one).id != node.id)
    value = _number(other, source)
    if value is None:
        return None
    return ("most" if function == "Math.min" else "least", round((value - 1) * 100, 6) if percent else value)


def _tested(read: Node, source: bytes) -> bool:
    """Whether a read is only compared with something."""
    parent = _up(read)
    return parent is not None and parent.type == "binary_expression"         and text_of(_field(parent, "operator"), source) in ("<", ">", "<=", ">=", "==", "!=")


def _reads(root: Node, source: bytes) -> dict[tuple[int, int], list[Node]]:
    found: dict[tuple[int, int], list[Node]] = defaultdict(list)
    for one in matches(root, CALLS):
        m = READ.match(text_of(one["call"], source))
        if m is not None:
            bonus, talent = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
            found[(int(talent), int(bonus))].append(one["call"])
    return found


def _bounds(root: Node, source: bytes) -> tuple[dict[str, list[Record]], list[str]]:
    kept: dict[str, list[Record]] = defaultdict(list)
    partial: list[str] = []
    for (talent, bonus), reads in sorted(_reads(root, source).items()):
        # A read only tested (``0 < bonus``) takes no value, so it neither bounds nor frees the bonus.
        bounds = {_bound(one, source) for one in reads if not _tested(one, source)}
        if not bounds:
            continue
        if bounds == {None}:
            continue
        if len(bounds) == 1:
            kind, value = next(iter(bounds))  # type: ignore[misc]
            kept[str(talent)].append({"bonus": bonus, kind: value})
        else:
            partial.append(f"{talent}:{bonus}")
    return dict(kept), partial


def _buffs(root: Node, source: bytes) -> tuple[dict[str, Record], list[str]]:
    found: dict[str, list[Record]] = defaultdict(list)
    for one in matches(root, CALLS):
        if not BUFF.search(text_of(one["function"], source)):
            continue
        args = one["arguments"].named_children
        talent = _number(args[0], source) if len(args) == 2 else None
        if talent is None:
            continue
        said = re.sub(r"\s+", "", text_of(args[1], source))
        seconds = _number(args[1], source)
        if seconds is not None:
            read: Record = {"seconds": seconds}
        elif (m := READ.match(said)) is not None and (m.group(2) or m.group(4)) == str(int(talent)):
            read = {"bonus": int(m.group(1) or m.group(3))}
        elif (m := re.match(r"^Math\.ceil\(([\d.]+)\*\(1\+\w+\._customBlock_GetTalentNumber\((\d+),(\d+)\)/100\)\)$",
                            said)) is not None:
            read = {"seconds": float(m.group(1)), "raised_by": int(m.group(3)), "raised_bonus": int(m.group(2))}
        else:
            continue
        if read not in found[str(int(talent))]:
            found[str(int(talent))].append(read)
    return ({key: reads[0] for key, reads in found.items() if len(reads) == 1},
            sorted(key for key, reads in found.items() if len(reads) > 1))


def _chain(node: Node, source: bytes) -> list[Record] | None:
    """A chain of ``p > c.randomFloat() ? Cast(a) : ...`` as each attack and its chance."""
    out: list[Record] = []
    left = 1.0
    node = unwrapped(node)
    while node.type == "ternary_expression":
        test = unwrapped(_field(node, "condition"))
        if test.type != "binary_expression" or text_of(_field(test, "operator"), source) != ">" \
                or not DRAW.match(text_of(_field(test, "right"), source)):
            return None
        chance = _number(_field(test, "left"), source)
        cast = _cast(_field(node, "consequence"), source)
        if chance is None or cast is None:
            return None
        out.append({"talent": cast, "chance": round(left * chance, 6)})
        left *= 1 - chance
        node = unwrapped(_field(node, "alternative"))
    cast = _cast(node, source)
    if cast is None or not out:
        return None
    out.append({"talent": cast, "chance": round(left, 6)})
    return out


def _cast(node: Node | None, source: bytes) -> int | None:
    if node is None:
        return None
    for one in matches(node, CALLS):
        m = CAST.match(text_of(one["call"], source))
        if m is not None:
            return int(m.group(1))
    return None


def _casts(root: Node, source: bytes) -> dict[str, list[Record]]:
    found: dict[str, list[Record]] = {}
    for one in matches(root, IFS):
        test = one["test"]
        if text_of(_field(test, "operator"), source) != "==":
            continue
        talent = _number(_field(test, "left"), source)
        then = one["then"]
        body = then.named_children[0] if then.type == "expression_statement" and then.named_children else then
        # The pick is the first of a comma sequence when its result is used after it.
        while body.type == "sequence_expression" and body.named_children:
            body = body.named_children[0]
        chain = _chain(body, source) if talent is not None else None
        if chain:
            found[str(int(talent))] = chain  # type: ignore[arg-type]
    return found


def read_talent_bonus_rules(root: Node, source: bytes) -> Record:
    """The bounds, buff times and casts.

    Raises:
        FactNotFound: If one kind of rule is found nowhere.
    """
    bounds, partial = _bounds(root, source)
    buffs, mixed = _buffs(root, source)
    casts = _casts(root, source)
    if not bounds or not buffs or not casts:
        raise FactNotFound(f"bounds {len(bounds)}, buffs {len(buffs)}, casts {len(casts)}: one kind is missing")
    return {"bounds": bounds, "partial": partial, "buffs": buffs, "mixed_buffs": mixed, "casts": casts}


class TalentBonusRulesRecord(Model):
    """The ``talent_bonus_rules`` record, each part keyed by the talent's id."""

    bounds: dict[str, list[dict[str, Any]]]
    #: Bonuses bounded in some reads and not in others, as ``talent:bonus``.
    partial: list[str]
    buffs: dict[str, dict[str, Any]]
    #: Talents whose buff is started with different times in different places.
    mixed_buffs: list[str]
    casts: dict[str, list[dict[str, Any]]]


TALENT_BONUS_RULES = Fact(
    name="talent_bonus_rules",
    at=WHOLE_FILE,
    about="the bounds the code puts on talents' bonuses, their buffs' times and the attacks a cast picks",
    read=read_talent_bonus_rules,
    gives=TalentBonusRulesRecord,
)

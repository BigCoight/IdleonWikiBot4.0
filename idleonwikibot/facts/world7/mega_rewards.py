"""The rewards Orion's and Poppy's final resets give: Megafeathers and Megafish.

Each screen keeps its rewards as two strings pushed onto the actor's own list,
the names joined by commas and the descriptions by ``|``::

    this._GenINFO.push(-1),
    this._GenINFO.push("Maple,Amethyst,Frostraven,..."),
    this._GenINFO.push("Multiplies_all_Feather_generation_by_10x...|Boosts_all_of_Orion's..."),

and draws a reward's name as the entry of the names list plus its kind::

    this._DT1=(""+h.string(this._GenINFO[6])).split(",")[0|c.asNumber(this._GenINFO[5])]+"_Megafeather"

so the names list is the one the ``"_Megafeather"`` drawing splits, found by
counting the method's ``this._GenINFO.push`` calls, and the descriptions are the
entry pushed after it, which the same behaviour splits by ``|`` into as many.

The last reward repeats. Its description's ``{`` is filled from the number of
final resets made, in an account slot::

    this._DT1=y.replace(this._DT1,"{",""+Math.round(10*(6+.5*(c.asNumber(OptionsListAccount[262])-10)))/10)

so it is ``first`` at ``from`` resets and ``step`` more for each reset after.
"""

from __future__ import annotations

from pydantic import Field, RootModel
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    behaviour_prototypes,
    enclosing_behaviour,
    literal,
    matches,
    strings_equal_to,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The word each screen draws after a reward's name, and the record it is filed under.
KINDS = {"_Megafeather": "orion", "_Megafish": "poppy"}


def read_mega_rewards(root: Node, source: bytes) -> Record:
    """Each screen's rewards: ``{"orion": {"kind", "names", "descriptions"}, "poppy": {...}}``.

    Raises:
        FactNotFound: If a kind is drawn by no behaviour or by more than one, its
            drawing does not split one ``_GenINFO`` entry by commas, or the
            entry after it is not split by ``|`` into as many descriptions.
    """
    prototypes = behaviour_prototypes(root, source)
    out: dict[str, dict[str, object]] = {}
    for suffix, owner in KINDS.items():
        drawn = strings_equal_to(root, suffix)
        behaviours = {enclosing_behaviour(prototypes, one) for one in drawn}
        if len(behaviours) != 1:
            raise FactNotFound(f"{suffix} is drawn by {len(behaviours)} behaviours")
        prototype = prototypes[behaviours.pop()]
        pushed = _pushed(prototype, source)
        names_at = _split_entries(prototype, source, ",", near=drawn)
        if len(names_at) != 1:
            raise FactNotFound(f"{suffix}: the drawing splits _GenINFO entries {sorted(names_at)} by commas")
        at = names_at.pop()
        names = _entry(pushed, at, suffix).split(",")
        descriptions = _entry(pushed, at + 1, suffix).split("|")
        if at + 1 not in _split_entries(prototype, source, "|") or len(descriptions) != len(names):
            raise FactNotFound(
                f"{suffix}: _GenINFO[{at + 1}] is not {len(names)} descriptions split by |"
            )
        out[owner] = {
            "kind": suffix.strip("_"),
            "names": names,
            "descriptions": descriptions,
            "repeat": _repeat(prototype, source, suffix, _split_at(prototype, source, at + 1)),
        }
    return out


def _split_at(prototype: Node, source: bytes, at: int) -> int:
    """Where the descriptions list, ``this._GenINFO[at]``, is split by ``|`` to be drawn."""
    for split in matches(
        prototype,
        "((call_expression function: (member_expression object: (_) @split_on"
        " property: (property_identifier) @method) arguments: (arguments (string) @by)) @call"
        ' (#eq? @method "split"))',
    ):
        if literal(split["by"], source) != "|":
            continue
        for entry in matches(
            split["split_on"],
            "((subscript_expression object: (member_expression object: (this) property: (property_identifier) @list)"
            ' index: (number) @at) (#eq? @list "_GenINFO"))',
        ):
            if literal(entry["at"], source) == at:
                return int(split["call"].start_byte)
    raise FactNotFound(f"_GenINFO[{at}] is never split by |")


def _repeat(prototype: Node, source: bytes, suffix: str, after: int) -> dict[str, object]:
    """``{"first", "step", "from", "slot"}`` of the first ``replace(text, "{", ...)`` after the descriptions' split.

    Raises:
        FactNotFound: If no ``{`` is filled after the split, or the first fill is
            not ``first + step * (slot - from)``.
    """
    fills = sorted(
        (
            call
            for call in matches(
                prototype,
                "((call_expression function: (member_expression property: (property_identifier) @f)"
                ' arguments: (arguments (_) (string) @mark (_) @value)) @call (#eq? @f "replace"))',
            )
            if literal(call["mark"], source) == "{" and call["call"].start_byte > after
        ),
        key=lambda call: call["call"].start_byte,
    )
    found: list[dict[str, object]] = []
    for call in fills[:1]:
        for sum_ in matches(call["value"], "((binary_expression left: (number) @first right: (_) @rest) @sum)"):
            added = _operands(sum_["sum"], "+", source)
            product = _operands(added[1], "*", source) if added is not None else None
            span = _operands(product[1], "-", source) if product is not None else None
            if product is None or span is None or product[0].type != "number" or span[1].type != "number":
                continue
            reads = span[0]
            if reads.type == "call_expression":
                arguments = reads.child_by_field_name("arguments")
                if arguments is not None and len(arguments.named_children) == 1:
                    reads = arguments.named_children[0]
            slot = account_slot(reads, source)
            if slot is None:
                continue
            found.append(
                {
                    "first": float(literal(sum_["first"], source)),
                    "step": float(literal(product[0], source)),
                    "from": literal(span[1], source),
                    "slot": slot,
                }
            )
    if len(found) != 1:
        raise FactNotFound(f"{suffix}: the last reward's {{ is not filled as first + step * (slot - from)")
    return found[0]


def _operands(node: Node, operator: str, source: bytes) -> tuple[Node, Node] | None:
    """``(left, right)`` of ``node`` where it is a binary ``operator``, both unwrapped."""
    node = unwrapped(node)
    if node.type != "binary_expression":
        return None
    said, left, right = (node.child_by_field_name(field) for field in ("operator", "left", "right"))
    if said is None or left is None or right is None or text_of(said, source) != operator:
        return None
    return unwrapped(left), unwrapped(right)


def _pushed(prototype: Node, source: bytes) -> list[object]:
    """``this._GenINFO.push(value)`` values of the method pushing most, in order: the list's entries by index."""
    pushes = matches(
        prototype,
        "((call_expression function: (member_expression object: (member_expression object: (this)"
        " property: (property_identifier) @list) property: (property_identifier) @method)"
        ' arguments: (arguments) @args) @call (#eq? @list "_GenINFO") (#eq? @method "push"))',
    )
    by_method: dict[int, list[tuple[int, Node]]] = {}
    for push in pushes:
        method = _method(prototype, push["call"])
        by_method.setdefault(method, []).append((push["call"].start_byte, push["args"]))
    if not by_method:
        raise FactNotFound("nothing is pushed onto _GenINFO")
    chosen = max(by_method.values(), key=len)
    values: list[object] = []
    for _at, args in sorted(chosen, key=lambda pair: pair[0]):
        arguments = args.named_children
        if len(arguments) != 1:
            raise FactNotFound(f"a push onto _GenINFO with {len(arguments)} arguments")
        try:
            values.append(literal(arguments[0], source))
        except ValueError:
            values.append(None)
    return values


def _method(prototype: Node, node: Node) -> int:
    """The start of the prototype's pair (method) holding ``node``."""
    for pair in prototype.named_children:
        if pair.start_byte <= node.start_byte and node.end_byte <= pair.end_byte:
            return pair.start_byte
    return -1


def _split_entries(prototype: Node, source: bytes, separator: str, near: list[Node] | None = None) -> set[int]:
    """``n`` of every ``this._GenINFO[n]`` split by ``separator``; with ``near``, only splits in the same expression."""
    splits = matches(
        prototype,
        "((call_expression function: (member_expression object: (_) @split_on"
        " property: (property_identifier) @method) arguments: (arguments (string) @by)) @call"
        ' (#eq? @method "split"))',
    )
    out: set[int] = set()
    for split in splits:
        if literal(split["by"], source) != separator:
            continue
        if near is not None and not any(_added_to(split["call"], one) for one in near):
            continue
        for entry in matches(
            split["split_on"],
            "((subscript_expression object: (member_expression object: (this) property: (property_identifier) @list)"
            ' index: (number) @at) (#eq? @list "_GenINFO"))',
        ):
            at = literal(entry["at"], source)
            if isinstance(at, int):
                out.add(at)
    return out


def _added_to(split: Node, suffix: Node) -> bool:
    """Whether ``split`` is the left of a ``+`` whose right holds ``suffix``: the name the suffix is drawn after."""
    node: Node | None = suffix
    while node is not None and node.type != "assignment_expression":
        parent = node.parent
        if parent is not None and parent.type == "binary_expression":
            left = parent.child_by_field_name("left")
            if left is not None and left != node and left.start_byte <= split.start_byte and split.end_byte <= left.end_byte:
                return True
        node = parent
    return False


def _entry(pushed: list[object], at: int, suffix: str) -> str:
    if at >= len(pushed) or not isinstance(pushed[at], str):
        raise FactNotFound(f"{suffix}: _GenINFO[{at}] is not a pushed string")
    return str(pushed[at])


class MegaRepeat(Model):
    """How the last reward repeats: from ``first``, every ``step``, counted in ``slot``."""

    first: int | float
    step: int | float
    from_: int = Field(alias="from")
    slot: int


class MegaScreen(Model):
    """One owner's rewards: their names and descriptions, in order."""

    kind: str
    names: list[str]
    descriptions: list[str]
    repeat: MegaRepeat | None = None


class MegaRewardsRecord(RootModel[dict[str, MegaScreen]]):
    """The ``mega_rewards`` record: each owner's screen, by owner."""


MEGA_REWARDS = Fact(
    name="mega_rewards",
    at=WHOLE_FILE,
    about="the Megafeathers and Megafish the final resets give, with their descriptions",
    read=read_mega_rewards,
    gives=MegaRewardsRecord,
)

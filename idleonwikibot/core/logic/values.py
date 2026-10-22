"""Name a value the rule works out over and over.

:func:`logic.simplify._name_repeats` names a long **read** the rule spells
repeatedly. This names a repeated *computation*, which is a different thing and
the larger one. ``Sailing.BoatUpgCostQty`` writes

    return if (5 + 4 * cache.DNSM.SailzDN2) * pow(1.17 - 0.12 * … , …)
              * cache.DNSM.SailzCR < 1000000
           then floor((5 + 4 * cache.DNSM.SailzDN2) * pow(… ) * cache.DNSM.SailzCR)
           else (5 + 4 * cache.DNSM.SailzDN2) * pow(… ) * cache.DNSM.SailzCR

-- one number, spelled three times in one line, and the rule does that in each
of its three branches. Named once per branch it is `if cost < 1000000 then
floor(cost) else cost`, and the arithmetic is stated where a reader can check
it instead of compared by eye across 470 characters.

**Every candidate is a complete operand at some level of the expression**, never
a run inside one. That is the whole of why this cannot change what a rule
computes: `a - b - c` has no sub-run that can be lifted out without changing the
sum, and taking only whole operands means the question never arises. Bracket
groups are opened and each level split at its loosest operator in turn, so what
comes out is `A` from `A < 1000000`, from `floor(A)` and from the `else` arm --
the same text, three times.

**A value that could change between its spellings is refused.** Two guards do
that, and both are about position rather than about the expression:

* a name the rule assigns anywhere -- a counter, a local, a temporary -- makes
  every spelling a different value, and the expression is left alone;
* a container the rule writes into is allowed only where **every** write to it
  is a plain statement at the top of the rule and happens before the first
  spelling. `cache.DNSM.SailzDN2` is set once on line one and read below it
  forever after; `cache.DNSM.SailzArtiBonusL[index]` is written inside a loop
  and is a different value each time round.

**The name goes in the narrowest block that holds every use.** A value spelled
three times inside one branch belongs in that branch, not above the `if` where
it would be worked out on the paths that never want it.
"""

from __future__ import annotations

import re
from functools import cache

from idleonwikibot.core.logic.blocks import (
    Block,
    Leaf,
    Statement,
    _render,
    _split_top,
)

#: How many times a value has to be spelled before naming it is a pattern. The
#: same bar the read pass uses, and for the same reason: twice is not yet
#: something a reader has to hold in their head.
_REPEATS = 3

#: The shortest value worth a name. Below this the name is most of the value
#: and a reader has swapped arithmetic they can check for one they cannot.
_SHORTEST = 30

#: Operators by how loosely they bind, loosest first. Splitting a level yields
#: complete operands of that level, which is what makes every candidate safe to
#: lift. `if`/`then`/`else` are the rewriter's spelling of the ternary.
_LEVELS = (
    (" then ", " else "),
    (" or ",),
    (" and ",),
    (" == ", " != ", " <= ", " >= ", " < ", " > ", " in "),
    (" + ", " - "),
    (" * ", " / ", " % "),
)

#: A standalone identifier in this project's own rendered text.
_NAMES = re.compile(r"(?<![\w.])([A-Za-z_]\w*)")

#: The head of a path into one of the game's four containers, or into the
#: behaviour's own fields. Unlike the read pass's own pattern this does not
#: require a subscript: `cache.DNSM.SailzCR` is a value the game keeps and this
#: pass has to know it is read. `this._DN2` is kept the same way: a handler
#: writes its fields as freely as a rule writes the cache.
_CONTAINER = re.compile(r"\b(?:save|cache|CustomLists|CustomMaps|this)(?:\.\w+)+")

#: The last named segment of a container path, which is what a name is taken
#: from when the value has one.
_SEGMENT = re.compile(r"\.(\w+)")

#: What a named value is called when nothing in it offers a name.
_FALLBACK = "value"

#: How many values one rule may name. `Labb.Dist` takes all three and is the
#: most any rule wants; a fourth name in one rule is a reader holding more
#: than the rule saved them.
_MOST_NAMES = 3

#: Calls that say nothing about what a value *is*. `min(1.5, ...)` named
#: `min_value` is worse than `value`, which at least does not mislead.
_PLAIN_CALLS = frozenset(
    {"min", "max", "floor", "ceil", "round", "abs", "pow", "sqrt", "log",
     "str", "len", "randomFloat", "randomInt"}
)

#: A call in this project's own rendered text: a name followed by an open
#: bracket.
_CALL = re.compile(r"(?<![\w.])([A-Za-z_]\w*)\(")

#: A definition this pass has already written, so the next one goes under it.
_DEFINITION = re.compile(r"^\w*_?value\d* = ")

#: What introduces a line rather than being part of its expression.
_KEYWORDS = ("return ", "elif ", "if ", "while ")


def name_repeated_values(statements: list[Statement]) -> list[Statement]:
    """Name every repeated value this rule can safely name.

    Returns the statements with each chosen value replaced by its name and the
    definition placed in the narrowest block that holds all of its uses. A rule
    with nothing to name comes back unchanged.
    """
    if _is_one_expression(statements):
        return statements
    assigned = _assigned_names(statements)
    written = _written_containers(statements)
    frozen = _frozen_containers(statements)
    acting = _calls_for_effect(statements)
    taken: set[str] = set()
    for _round in range(_MOST_NAMES):
        chosen = _next_value(statements, assigned, written, frozen, taken, acting)
        if chosen is None:
            break
        name = _value_name(chosen, taken)
        taken.add(name)
        statements = _place(statements, chosen, name)
    return statements


def _calls_for_effect(statements: list[Statement]) -> bool:
    """Whether any statement here is a call made for what it does.

    `makeRandom(seed)` on a line of its own changes what the next call reads,
    and nothing in the text says which calls it reaches. Where a rule or a
    handler has one, a value holding a call is not known to be one value, so
    it is not named.
    """
    for statement in statements:
        if isinstance(statement, Block):
            if _calls_for_effect(statement.body):
                return True
            continue
        text = statement.text.strip()
        if text.startswith(("return ", "break", "continue")):
            continue
        if _MUTATION.match(text):
            continue
        if len(_split_top(text, " = ")) == 1 and _calls_something(text):
            return True
    return False


#: A statement that changes a container through one of its own methods:
#: `cache.DNSM.AFKfoodTimesDum2.push(...)`. It writes that container and
#: nothing else, so it is a write, not a call whose reach is unknown.
_MUTATION = re.compile(
    r"((?:save|cache|CustomLists|CustomMaps|this)(?:\.\w+)+(?:\[[^\]]*\])*)"
    r"\.(?:push|splice|sort|reverse|unshift|shift|pop)\("
)


def _calls_something(text: str) -> bool:
    """Whether this text calls anything but the plain arithmetic helpers."""
    return any(one not in _PLAIN_CALLS for one in _CALL.findall(text))


def _is_one_expression(statements: list[Statement]) -> bool:
    """Whether the rule is a single `return`, which is left alone.

    **A name costs this rule its strongest check.**
    :mod:`core.tools.checks.against_bare_values` evaluates a one-line rule
    against the bundle's own expression, and a rule that is two lines instead
    goes to the statement runner, which cannot run every one of them. Tidier
    output is not worth moving a rule into the set that nothing checks -- which
    is the set this whole task exists to shrink.
    """
    return (
        len(statements) == 1
        and isinstance(statements[0], Leaf)
        and statements[0].text.startswith("return ")
    )


def _next_value(
    statements: list[Statement],
    assigned: set[str],
    written: set[str],
    frozen: dict[str, int],
    taken: set[str],
    acting: bool = False,
) -> str | None:
    """The most worthwhile value left, or ``None`` when there is none.

    **Two values worth the same are separated by their own text, and that rule
    belongs here.** :func:`_candidates` answers with a set, because what it
    collects is every operand at every level and the same operand is reached
    many ways over. A set has no order, and the order CPython does yield
    depends on how its strings hash, which is seeded afresh in every process --
    so an unordered scan keeping whichever equally-worthwhile candidate it met
    first renders one rule two ways from one bundle. The archive stores the
    deciphered logic as text, so the next comparison reports that as the game
    changing it.

    Sorted, the pick is a pure function of the rule: of two values a reader is
    equally well served by, the one that sorts first takes the plain name.
    """
    lines = _render(statements)
    text = "\n".join(lines)
    best: tuple[int, str] | None = None
    for candidate in sorted(_candidates(lines)):
        count = _times(text, candidate)
        if count < _REPEATS:
            continue
        if not _stable(candidate, lines, assigned, written, frozen):
            continue
        if acting and _calls_something(candidate):
            continue
        saved = _saved(candidate, count, _value_name(candidate, taken))
        if saved <= 0:
            continue
        if best is None or saved > best[0]:
            best = (saved, candidate)
    return None if best is None else best[1]


def _times(text: str, value: str) -> int:
    """How often this value is spelled here, as a value and not as a prefix."""
    return len(_operands_spelled(text, value))


def _holds(text: str, value: str) -> bool:
    """Whether this text spells the value at all."""
    return bool(_operands_spelled(text, value))


def _pattern(value: str) -> re.Pattern[str]:
    """The value, matched only where it starts and ends.

    `== 1000` is the front of `== 1000000`, and a plain substring search counts
    the second as the first -- which would both overstate what a name buys and
    replace a number nobody wrote.
    """
    body = re.escape(value)
    return re.compile(rf"(?<![\w.]){body}(?![\w.([])")


def _operands_spelled(text: str, value: str) -> list[re.Match[str]]:
    """Every place this text spells the value **as a whole operand**.

    Matching the characters is not enough. `len(ChipDesc) - 10` is spelled at
    the front of `len(ChipDesc) - 10 * (1 - d)`, where `10` belongs to the `*`
    and the value is not an operand at all; naming it there printed
    `(len - 10) * (1 - d)` for `len - 10 * (1 - d)` in the Lab's chip rotation.
    So a place counts only where no operator that binds tighter than the
    value's own loosest one reaches into it from either side, and none of the
    same strength reaches in from the left -- `z - x + y` is `(z - x) + y`,
    and `x + y` is not an operand of it.
    """
    level = _level_of(value)
    return [
        found
        for found in _pattern(value).finditer(text)
        if _whole_operand(text[: found.start()], text[found.end() :], level)
    ]


@cache
def _level_of(value: str) -> int:
    """The index in `_LEVELS` of the loosest operator outside every bracket."""
    for at, level in enumerate(_LEVELS):
        if len(_split_level(value, level)) > 1:
            return at
    return len(_LEVELS)


def _whole_operand(before: str, after: str, level: int) -> bool:
    """Whether a value of this binding strength stands whole between these."""
    tighter_after = tuple(op for ops in _LEVELS[level + 1 :] for op in ops)
    if after.startswith(tighter_after):
        return False
    held_before = tuple(op.rstrip() for ops in _LEVELS[level:] for op in ops)
    if before.endswith(" ") and before.rstrip().endswith(held_before):
        return False
    # A sign or a `not` is the rewriter's spelling of `-x` and `!x`, and binds
    # tighter than any operator a value can have at its top.
    compound = level < len(_LEVELS)
    return not (compound and (before.endswith("-") or before.endswith("not ")))


def _saved(value: str, count: int, name: str) -> int:
    """Characters a reader is spared, less the ones the name costs them.

    The same accounting the read pass uses: the value's own length less the
    name's, over every place it is spelled, less the line the definition adds
    -- and then the name's length again, because a reader who has to carry
    `SailzDN2_value` around should get more back than it cost them to read.
    """
    return (
        count * (len(value) - len(name))
        - (len(name) + len(" = ") + len(value))
        - len(name)
    )


def _candidates(lines: list[str]) -> set[str]:
    """Every complete operand, at every level, of every line.

    A line's leading keyword comes off first. `elif X == 1000:` carries an
    expression and the word that introduces it, and taking the word along
    would name something no other line can contain.

    A set, because the same operand is reached many ways over and this is where
    that is collapsed. **The caller puts them in an order**; there is none here.
    """
    found: set[str] = set()
    for line in lines:
        text = line.strip().rstrip(":")
        for keyword in _KEYWORDS:
            text = text.removeprefix(keyword)
        # What an assignment stores, never the assignment. Taking the whole
        # line named `this._DN2 = floor(1000 * getRandom())` in the Lab's chip
        # rotation and left each of its lines a bare `value`.
        text = _split_top(text, " = ")[-1]
        _operands(text, found)
    return {one for one in found if _worth_naming(one) and not _acts(one)}


#: What makes a spelling do something rather than stand for a value: an
#: assignment, a step, or a draw from the random stream. Each spelling of one
#: of these is a separate act, so no two of them are the same value.
_ACTS = re.compile(r"(?<![=!<>]) = |\+\+|--|\brandom\w*\(|\bgetRandom\(")


def _acts(candidate: str) -> bool:
    """Whether spelling this value does something, so naming it would merge acts."""
    return _ACTS.search(candidate) is not None


def _operands(text: str, found: set[str]) -> None:
    """Add this expression and every complete operand inside it."""
    text = text.strip()
    if not text or len(text) > 4000:
        return
    if text in found:
        return
    found.add(text)
    for level in _LEVELS:
        parts = _split_level(text, level)
        if len(parts) > 1:
            for part in parts:
                _operands(part, found)
            return
    inside = _bracketed(text)
    if inside is not None:
        _operands(inside, found)


def _split_level(text: str, operators: tuple[str, ...]) -> list[str]:
    """Split on whichever of these operators sit outside every bracket."""
    parts = [text]
    for operator in operators:
        split: list[str] = []
        for part in parts:
            split.extend(_split_top(part, operator))
        parts = split
    return parts


def _bracketed(text: str) -> str | None:
    """What is inside `f(...)` or `(...)`, when the whole of it is one group.

    A group carrying a top-level comma is an argument list and not a value, so
    it yields nothing: naming `(0, floor(x))` would name two things at once.
    """
    if not text.endswith(")"):
        return None
    opened = text.find("(")
    if opened < 0 or _split_top(text[:opened], " ") != [text[:opened]]:
        return None
    inside = text[opened + 1 : -1]
    if len(_split_top(inside, ", ")) > 1 or len(_split_top(inside, ",")) > 1:
        return None
    return inside


def _worth_naming(candidate: str) -> bool:
    """Whether this is a computation long enough that a name helps.

    A bare read is the other pass's subject and is passed over here; so is
    anything without an operator in it, which is a name or a call the reader
    can already take in at a glance.
    """
    if len(candidate) < _SHORTEST or "\n" in candidate:
        return False
    if candidate.endswith(",") or candidate.startswith(","):
        return False
    stripped = candidate
    while True:
        inside = _bracketed(stripped)
        if inside is None:
            break
        stripped = inside
    return any(
        operator in stripped
        for level in _LEVELS
        for operator in level
    )


def _stable(
    candidate: str,
    lines: list[str],
    assigned: set[str],
    written: set[str],
    frozen: dict[str, int],
) -> bool:
    """Whether this value is the same value everywhere it is spelled."""
    if set(_NAMES.findall(candidate)) & assigned:
        return False
    first = next(
        (at for at, line in enumerate(lines) if _holds(line, candidate)), len(lines)
    )
    for container in set(_CONTAINER.findall(candidate)):
        touched = {one for one in written if _touches(container, one)}
        if not touched:
            continue
        if any(one not in frozen for one in touched):
            return False
        if any(frozen[one] >= first for one in touched):
            return False
    return True


def _touches(read: str, target: str) -> bool:
    """Whether writing ``target`` changes what ``read`` reads.

    A write at or above the read's own path is what matters. `save.Thing` and
    `save.Thing.x` both make the read before the write and the read after it
    two different values; `save.Other` says nothing about either.
    """
    return read.startswith(target) or target.startswith(read)


def _place(statements: list[Statement], value: str, name: str) -> list[Statement]:
    """Replace the value with its name and define it where every use can see it."""
    scope = _narrowest(statements, value)
    return _rewrite(statements, scope, value, name)


def _narrowest(statements: list[Statement], value: str) -> list[int]:
    """The path to the innermost block whose subtree holds every use."""
    path: list[int] = []
    current = statements
    while True:
        holders = [
            at
            for at, one in enumerate(current)
            if isinstance(one, Block) and value in "\n".join(_render([one]))
        ]
        outside = any(
            isinstance(one, Leaf) and _holds(one.text, value) for one in current
        ) or any(
            isinstance(one, Block) and _holds(one.header, value) for one in current
        )
        if len(holders) != 1 or outside:
            return path
        path.append(holders[0])
        block = current[holders[0]]
        assert isinstance(block, Block)
        current = block.body


def _rewrite(
    statements: list[Statement], scope: list[int], value: str, name: str
) -> list[Statement]:
    """Substitute inside ``scope`` and put the definition at its head."""
    if scope:
        at = scope[0]
        out = list(statements)
        block = out[at]
        assert isinstance(block, Block)
        out[at] = Block(block.header, _rewrite(block.body, scope[1:], value, name))
        return out
    body = _substituted(statements, value, name)
    at = _after_writes(statements, value)
    # Past any name this pass has already put here. A value chosen later can
    # be written in terms of one chosen earlier -- `Labb.Dist` names three and
    # the third contains the second -- so it has to be defined below it.
    while at < len(body) and isinstance(body[at], Leaf) and _DEFINITION.match(
        body[at].text  # type: ignore[union-attr]
    ):
        at += 1
    return body[:at] + [Leaf(f"{name} = {value}")] + body[at:]


def _after_writes(statements: list[Statement], value: str) -> int:
    """Where the definition goes: past the last plain write the value reads.

    `cache.DNSM.SailzDN2` is set on the rule's first line and read below it
    forever after, so the name belongs under that line and not above it.
    """
    containers = set(_CONTAINER.findall(value))
    at = 0
    for index, statement in enumerate(statements):
        # Past a block, not stopping at one. `CauldronStats.LiquidCap` sets
        # `cache.DNSM.CauldStatDNh20` below two `if`s and reads it in every
        # branch after that; stopping at the first block put the name above
        # the write, where it stood for the value the rule had not yet
        # computed.
        if not isinstance(statement, Leaf):
            continue
        parts = _split_top(statement.text, " = ")
        if len(parts) < 2:
            continue
        target = parts[0].strip()
        if any(_touches(one, target) for one in containers):
            at = index + 1
    return at


def _substituted(
    statements: list[Statement], value: str, name: str
) -> list[Statement]:
    return [
        Block(_swap(one.header, value, name), _substituted(one.body, value, name))
        if isinstance(one, Block)
        else Leaf(_swap(one.text, value, name))
        for one in statements
    ]


def _swap(text: str, value: str, name: str) -> str:
    """The value replaced by its name, taking a bracket round it with it.

    `(A) * B` with `A` named would otherwise read `(value) * B`, and a bracket
    round a single name is noise the reader has to look past.

    **Only a bracket that is not a call's own.** `floor(A)` is `floor` applied
    to `A`; taking its brackets away leaves `floorvalue`, which is not a
    rendering of anything.

    **And only where the value ends.** `== 1000` is the front of `== 1000000`,
    and replacing it there leaves a number nobody wrote.
    """
    body = re.escape(value)
    text = re.sub(rf"(?<![\w.])\({body}\)(?![\w.([])", lambda _m: name, text)
    for found in reversed(_operands_spelled(text, value)):
        text = text[: found.start()] + name + text[found.end() :]
    return text


def _assigned_names(statements: list[Statement]) -> set[str]:
    """Every bare name this rule writes, counters and loop variables included."""
    names: set[str] = set()
    for statement in statements:
        if isinstance(statement, Block):
            found = re.match(r"for (\w+) in ", statement.header)
            if found is not None:
                names.add(found.group(1))
            names |= _assigned_names(statement.body)
            continue
        for part in _split_top(statement.text, ", "):
            parts = _split_top(part, " = ")
            if len(parts) < 2:
                continue
            target = parts[0].strip().removeprefix("if ").removeprefix("while ")
            if target.isidentifier():
                names.add(target)
    return names


def _written_containers(statements: list[Statement]) -> set[str]:
    """Every container path this rule assigns into, at any depth."""
    written: set[str] = set()
    for statement in statements:
        if isinstance(statement, Block):
            written |= _written_containers(statement.body)
            continue
        mutated = _MUTATION.match(statement.text.strip())
        if mutated is not None:
            found = _CONTAINER.match(mutated.group(1))
            if found is not None:
                written.add(found.group(0))
            continue
        parts = _split_top(statement.text, " = ")
        if len(parts) < 2:
            continue
        found = _CONTAINER.match(parts[0].strip())
        if found is not None:
            written.add(found.group(0))
    return written


def _frozen_containers(statements: list[Statement]) -> dict[str, int]:
    """Containers written only by plain statements at the top of the rule.

    The value is the line the last such write is on. A container written
    anywhere else -- inside a loop, inside a branch -- is not here at all, and
    a value reading it is refused whatever the line numbers say.
    """
    lines = _render(statements)
    frozen: dict[str, int] = {}
    disqualified: set[str] = set()
    for at, statement in enumerate(statements):
        if isinstance(statement, Block):
            for path in _written_containers(statement.body):
                disqualified.add(path)
            for path in set(_CONTAINER.findall(statement.header)):
                if _writes_to(statement.header, path):
                    disqualified.add(path)
            continue
        parts = _split_top(statement.text, " = ")
        if len(parts) < 2:
            continue
        found = _CONTAINER.match(parts[0].strip())
        if found is not None:
            frozen[found.group(0)] = at
    for path in disqualified:
        frozen.pop(path, None)
    return {path: at for path, at in frozen.items() if at < len(lines)}


def _writes_to(header: str, path: str) -> bool:
    """Whether a block header assigns to this container path."""
    for part in _split_top(header, ", "):
        parts = _split_top(part, " = ")
        if len(parts) > 1 and parts[0].strip().endswith(path):
            return True
    return False


def _value_name(value: str, taken: set[str]) -> str:
    """What the named value is called.

    **Read out of the value, never invented.** The last segment of the first
    container path it mentions is the one name the text actually offers --
    `cache.DNSM.SailzDN2` gives `SailzDN2_value`. A value mentioning no
    container is called `value`, which says the one true thing about it.
    """
    base = _FALLBACK
    found = _CONTAINER.search(value)
    if found is not None:
        segments = _SEGMENT.findall(found.group(0))
        if segments:
            base = f"{segments[-1]}_value"
    else:
        called = [
            one for one in _CALL.findall(value) if one not in _PLAIN_CALLS
        ]
        if called:
            base = f"{called[0]}_value"
    name, suffix = base, 2
    while name in taken:
        name, suffix = f"{base}{suffix}", suffix + 1
    return name

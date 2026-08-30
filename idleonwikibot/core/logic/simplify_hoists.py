"""Give a long read the rule spells out over and over a name of its own.

``WeeklyBoss.TaskQTY`` asks 26 questions and answers 17 of them with 87
characters of identical prefix, where the only thing that differs -- and the
only thing a reader is there to find -- is one index. Named once at the top,
each branch is short enough to read.

**Only a read that cannot change between its uses.** Two guards carry the whole
pass: nothing is lifted across a write to its container, and nothing is lifted
across an assignment to any name it mentions. A name that stood for two
different values would be worse than the 87 characters, because it would look
like an answer.

**A name goes to the top of the scope where the read is the same read**, which
is not always the top of the rule. A read subscripted by a loop counter is a
different slot every time round the loop, so it is named inside the body, where
the counter is fixed, and not above it.

Runs after the passes in :mod:`logic.simplify_scaffolding`, which is what puts a
loop's real bound into its header and leaves the reads in their final spelling.
"""

from __future__ import annotations

import re

from idleonwikibot.core.logic.blocks import (
    Block,
    Leaf,
    Statement,
    _render,
    _split_top,
)
from idleonwikibot.core.logic.simplify_scaffolding import (
    _NAMES,
    _RANGE_LOOP,
    PURE_CALLS,
    _range_counter,
)

#: How many times a read has to appear before naming it is a pattern rather
#: than a coincidence. A read spelled twice is not yet something a reader has
#: to hold.
_REPEATS = 3

#: The head of a container read -- one of the game's four roots, a dotted path,
#: then a subscript. Anything else is a call or a bare name and is not a read
#: this can name.
_READ_HEAD = re.compile(r"\b(?:save|cache|CustomLists|CustomMaps)(?:\.\w+)+\[")

#: The last named segment of a container path, which is what the hoisted line
#: is named after.
_LAST_SEGMENT = re.compile(r"(\w+)\[")


def _name_repeats(
    statements: list[Statement], written: set[str] | None = None
) -> list[Statement]:
    """Name a long read the rule spells out over and over.

    `WeeklyBoss.TaskQTY` asks 26 questions and answers 17 of them with
    `save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(save.OptionsListAccount[185])])].Lv0[N]`
    -- 87 characters of identical prefix on every branch, where the only thing
    that differs, and the only thing a reader is there to find, is `N`. Named
    once at the top, each branch is `return PlayerDATABASE_entry.Lv0[1]`.

    **Only a read that cannot change between its uses**, and the two guards
    that make that true are what the whole pass rests on: nothing is lifted
    across a write to its container, and nothing is lifted across an
    assignment to any name it mentions.

    **A name goes to the top of the scope where the read is the same read,
    which is not always the top of the rule.**
    `save.Sailing[3][floor(cache.DNSM.SailzDN + index)]` is a different slot
    every time round the loop, so a name above the loop would be one value
    standing for many. Inside the body it is one value: `index` is fixed for
    the iteration and the read is the same read every time it is spelled. So
    the pass runs at the top of the rule first and then again inside each
    block, and the second guard is asked **about the body**, where the
    enclosing counter is a constant and anything the body itself assigns is
    not.

    Args:
        written: Every container the whole rule writes into. Passed down
            rather than recomputed per block: a write anywhere in the rule
            makes the read before it and the read after it two different
            values, and a block that could only see its own writes would miss
            one made after the loop.
    """
    if written is None:
        written = _written_prefixes(statements)
    out = statements
    taken: set[str] = set()
    chosen: list[tuple[str, str]] = []
    for path in _repeated_reads(out):
        if _overwritten_path(path, written) or _varies(path, out):
            continue
        # Re-counted against what is left, not against the original. Naming the
        # 87-character path in `WeeklyBoss.TaskQTY` takes the 61-character path
        # inside it out of the body at the same time, and hoisting that one too
        # would put a line at the top that nothing below reads.
        count = _times(out, path)
        if count < _REPEATS or not _worth_naming(path, count):
            continue
        name = _entry_name(path, taken)
        taken.add(name)
        chosen.append((name, path))
        out = _replace_read(out, path, name)
    return _definitions(chosen) + _hoist_into_blocks(out, written)


def _definitions(chosen: list[tuple[str, str]]) -> list[Statement]:
    """The hoisted lines themselves, innermost read first.

    Two reads can be one inside the other -- `AFKcode.AnvilPA` names both
    `floor(save.AnvilPAselect[index])` and the
    `CustomLists.AnvilProductionInfo[...]` read that subscripts it -- and the
    outer one is taken first because the pass works longest-first. Written in
    that order, the outer definition spells out a read the line below it
    names, and uses a name before it exists.

    So the definitions come back reversed, and each is written in terms of the
    ones already emitted. The body was substituted as the pass went; this is
    the same substitution applied to the hoisted lines, which the body's pass
    never reaches.
    """
    lines: list[Statement] = []
    emitted: list[tuple[str, str]] = []
    for name, path in reversed(chosen):
        text = path
        for prior_name, prior_path in emitted:
            text = text.replace(prior_path, prior_name)
        lines.append(Leaf(f"{name} = {text}"))
        emitted.append((name, path))
    return lines


def _hoist_into_blocks(
    statements: list[Statement], written: set[str]
) -> list[Statement]:
    """Run the naming pass again inside each block, for what this scope refused.

    **This scope first, then inwards.** A name belongs as high as the guards
    allow: a read the top of the rule can take, it should take, or the same
    read gets a name once per branch that spells it. What is left when the
    outer pass has finished is exactly what it had to refuse -- reads
    mentioning a name this scope assigns -- and a loop counter is fixed inside
    the body that declares it.
    """
    return [
        Block(one.header, _name_repeats(one.body, written))
        if isinstance(one, Block)
        else one
        for one in statements
    ]


def _worth_naming(path: str, count: int) -> bool:
    """Whether naming this read leaves the rule shorter to *read*.

    **The question is characters saved, not how long the read is.** A length
    threshold is true of one occurrence and false of forty-seven:
    `save.UserInfo[0]` is 17 characters and `ArbitraryCode.AddChatMessage`
    spends 799 of them on it. It is wrong the other way too --
    `save.AnvilPAstats[2]` is spelled 25 times and `AnvilPAstats_entry` is
    almost as long as the read, so naming it saves nine characters and costs
    a reader a name to hold.

    Saved is the read's own length less the name's, over every place it is
    spelled, less the line the hoist adds.

    **A hoist has to save more than the name it introduces is long.** The bar
    is the name and never the read: scaling it with the read's length would
    ask a hundred-character read for more repeats than a forty-character one,
    when a long read spelled three times is the case this exists for. Scaled
    to the name, it says the one thing that is actually true of every hoist --
    a reader who has to carry `MonsterDefinitionsGET_entry` around should get
    more back than the name cost them to read.

    Measured on 1.20c, this is the line between the hoists that help and the
    ones that only look like they do: `save.AnvilPAstats[2]` is spelled 25
    times and clears nine characters, `save.DummyList[2]` twenty-three times
    and clears eleven, and both are refused -- while `save.DummyList[2]`
    spelled **thirty-nine** times clears 43 and is taken.
    """
    name = len(_entry_name(path, set()))
    return count * (len(path) - name) - (name + len(" = ") + len(path)) >= name


def _repeated_reads(statements: list[Statement]) -> list[str]:
    """The reads spelled often enough to be worth naming, longest first.

    Longest first so that naming the outer read removes the inner one with it:
    `WeeklyBoss.TaskQTY` repeats both the 87-character path and the
    61-character path inside it, and they are the same repetition counted
    twice.

    Counted over this scope's own statements only. A block's body counts what
    its body spells, so a read appearing twice in a loop and once outside it
    is not three of anything.
    """
    text = "\n".join(_render(statements))
    counted: dict[str, int] = {}
    for one in _units(text):
        counted[one] = counted.get(one, 0) + 1
    found = [
        one
        for one, count in counted.items()
        if count >= _REPEATS and _worth_naming(one, count)
    ]
    return sorted(found, key=len, reverse=True)


def _times(statements: list[Statement], path: str) -> int:
    """How often this exact read is still spelled out in these statements."""
    return "\n".join(_render(statements)).count(path)


def _container_reads(text: str) -> list[str]:
    """Every `root.path[...]` read, with its subscripts balanced."""
    found: list[str] = []
    for match in _READ_HEAD.finditer(text):
        end = _read_end(text, match.end() - 1)
        if end > match.start():
            found.append(text[match.start() : end])
    return found


#: A pure call sitting immediately in front of a read, so the unit can take it
#: in. `AFKcode.AnvilPA` spells `floor(save.AnvilPAselect[index])` sixteen
#: times: naming the read alone hoists the inner 24 characters and leaves
#: `floor(...)` written out sixteen times over.
_WRAPPING_CALL = re.compile(r"([A-Za-z_]\w*)\($")


def _units(text: str) -> list[str]:
    """Every read that could be named, widened over a pure call around it.

    Only the calls in :data:`PURE_CALLS`. `floor`, `round` and `str` return a
    value and touch nothing, so the wrapped read is the same value every time
    it is spelled; the game's own `_customBlock_` functions write to its cache,
    and a name standing for one of those would stand for a write.

    Exactly one call deep. Two would be a rule about how much of an
    expression counts as a read, and this is a rule about a read.
    """
    found: list[str] = []
    for match in _READ_HEAD.finditer(text):
        end = _read_end(text, match.end() - 1)
        if end <= match.start():
            continue
        start = match.start()
        call = _WRAPPING_CALL.search(text[:start])
        if (
            call is not None
            and call.group(1) in PURE_CALLS
            and end < len(text)
            and text[end] == ")"
        ):
            start, end = call.start(1), end + 1
        found.append(text[start:end])
    return found


def _read_end(text: str, opened: int) -> int:
    """Where the subscript chain opening at ``opened`` finishes."""
    position, depth = opened, 0
    while position < len(text):
        if text[position] in "([":
            depth += 1
        elif text[position] in ")]":
            depth -= 1
            if depth == 0:
                position += 1
                if position < len(text) and text[position] == "[":
                    continue
                return position
        position += 1
    return -1


def _prefix(path: str) -> str:
    """The container a read starts from -- `save.PlayerDATABASE`."""
    return path.split("[", 1)[0]


def _written_prefixes(statements: list[Statement]) -> set[str]:
    """Every container this rule assigns into, at any depth."""
    written: set[str] = set()
    for statement in statements:
        if isinstance(statement, Block):
            written |= _written_prefixes(statement.body)
            continue
        parts = _split_top(statement.text, " = ")
        if len(parts) < 2:
            continue
        written.add(_prefix(parts[0].strip()))
    return written


def _overwritten_path(path: str, written: set[str]) -> bool:
    """Whether the rule writes anywhere inside, or above, this read.

    Compared as paths rather than as roots. A rule writing `save.DummyList`
    says nothing about `save.PlayerDATABASE`, and treating every `save.` write
    as touching every `save.` read refused 14 of the 15 reads worth naming.
    A write at or above the read's own container is what matters: `save.Thing`
    and `save.Thing[0].x` both make the read before the write and the read
    after it two different values.
    """
    return any(
        _same_branch(container, target)
        for container in _containers(path)
        for target in written
    )


def _same_branch(read: str, target: str) -> bool:
    """Whether writing ``target`` changes what ``read`` reads.

    **Compared segment by segment, never as raw text.** `save.AnvilPA` and
    `save.AnvilPAselect` are two containers and one is not inside the other,
    but the first is a prefix of the second as a string -- and `AFKcode.AnvilPA`
    writes one and reads the other, so a text comparison refused a name it
    should have taken.
    """
    here, there = read.split("."), target.split(".")
    shorter = min(len(here), len(there))
    return here[:shorter] == there[:shorter]


#: Every path into one of the game's four containers, wherever it sits in a
#: read -- the head of it and everything its subscripts consult on the way.
_CONTAINERS = re.compile(
    r"(?<![\w.])(?:save|cache|CustomLists|CustomMaps)(?:\.\w+)+"
)


def _containers(path: str) -> list[str]:
    """Every container this read consults, subscripts included.

    **A read is not only its head.** `save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)]`
    is a different slot every time the rule writes `RNGdropIDdn2`, and
    `DungeonCalc.RNGdropID` writes it eleven times -- so a name for it, lifted
    to the top, gave the page `while DungUpg_entry == -1`, a loop whose test
    can never change where the game's re-reads a fresh slot each pass.
    """
    return [_prefix(path), *_CONTAINERS.findall(path)]


def _varies(path: str, statements: list[Statement]) -> bool:
    """Whether any name the read mentions is assigned anywhere in the rule.

    A loop counter is an assignment like any other, which is what keeps
    `save.Sailing[3][floor(cache.DNSM.SailzDN + index)]` where it is.
    """
    mentioned = set(_NAMES.findall(path))
    return bool(mentioned & _assigned_names(statements))


def _assigned_names(statements: list[Statement]) -> set[str]:
    """Every bare name this rule writes, counters included."""
    names: set[str] = set()
    for statement in statements:
        if isinstance(statement, Block):
            counter = _range_counter(statement.header)
            if counter is not None:
                names.add(counter)
            found = _RANGE_LOOP.match(statement.header.strip())
            if found is not None:
                names.add(found.group(1))
            names |= _assigned_names(statement.body)
            continue
        parts = _split_top(statement.text, " = ")
        if len(parts) < 2:
            continue
        # Bare names only -- a local, a counter, a temporary. A write to
        # `save.Thing` is a container write and `_overwritten_path` is the
        # guard for those; counting its root here would make every read of
        # anything under `save.` look as though it changed.
        target = parts[0].strip()
        if target.isidentifier():
            names.add(target)
    return names


#: A slot the atlas confirmed, written into the read itself -- the `54` and
#: the name of `CustomLists.RANDOlist[54 = BaseBreedChance]`.
_CONFIRMED_SLOT = re.compile(r"\[\s*\d+\s*=\s*([^\]]+?)\s*\]")

#: A slot nobody has confirmed -- `[362 ?Compass]`. The same shape as a
#: confirmed one and marked `?` instead of `=`.
#:
#: **A slot, and never a bare `?name`.** `floor(?ninja)` is a proposed name for
#: the rule's *input*, not for the slot being read: it is the subscript, and
#: naming a read after its subscript is naming it after the container the
#: subscript consults on the way. It is also the same word for every read in
#: the rule -- `Ninja.ItemStat` has four -- so it names none of them apart,
#: where `NjEQ` and `Ninja` do.
_PROPOSED_SLOT = re.compile(r"\[\s*\d+\s*\?\s*([^\]]+?)\s*\]")


def _entry_name(path: str, taken: set[str]) -> str:
    """What the hoisted line is called.

    **A name already written in the line being hoisted is read, not guessed
    at.** `CustomLists.RANDOlist[54 = BaseBreedChance]` says what slot 54 is,
    so the local is `BaseBreedChance_entry` rather than `RANDOlist_entry`,
    which names the container and throws the better name away.

    **A proposed name keeps its `?`.** Under ``--with-proposals`` the read
    reads `CustomLists.DreamUpg[floor(?dreamUpg)]`, and the local is
    `?dreamUpg_entry`. Spelling it `dreamUpg_entry` would launder a proposal
    into something indistinguishable from the two the atlas confirmed; the `?`
    is the entire marking that says nobody has agreed to the name, and this
    is where it goes. It is not a valid identifier, and neither is `?player`,
    which that mode already writes in the same rules.

    Otherwise the container the read starts from. The **first** segment, not
    the last: `save.PlayerDATABASE[str(save.GetPlayersUsernames[...])]` is an
    entry of `PlayerDATABASE`, and `OptionsListAccount` is a container the
    subscript happens to consult on the way.
    """
    base = f"{_named_by(path)}_entry"
    name, suffix = base, 2
    while name in taken:
        name, suffix = f"{base}{suffix}", suffix + 1
    return name


def _named_by(path: str) -> str:
    """The best name the read's own text offers.

    **The first name in the read, not the best one anywhere in it.** The same
    reasoning that takes the first container segment: the read is an entry of
    the thing it starts from, and a name further in belongs to a container the
    subscript consults on the way.
    """
    confirmed = _CONFIRMED_SLOT.search(path)
    proposed = _PROPOSED_SLOT.search(path)
    if confirmed is not None and (
        proposed is None or confirmed.start() < proposed.start()
    ):
        return _one_word(confirmed.group(1))
    if proposed is not None:
        return f"?{_one_word(proposed.group(1))}"
    # A container this pass already named is not a container. Two reads can be
    # one inside the other, and the outer one is written in terms of the inner
    # by the time it is named -- `CustomMaps.NjEQ[ninja_entry3][5]` would come
    # out as `ninja_entry3_entry`, which names a local rather than anything the
    # game has.
    segments = [one for one in _LAST_SEGMENT.findall(path) if not _is_local(one)]
    return segments[0] if segments else "entry"


def _is_local(name: str) -> bool:
    """Whether this is a name this pass invented rather than one the game has."""
    return name.rstrip("0123456789").endswith("_entry")


def _one_word(name: str) -> str:
    """A slot name as one word, the way the game's own container names read.

    `Dungeon item levels` becomes `DungeonItemLevels` and not
    `Dungeonitemlevels`: the spaces have to go, and dropping them without
    raising the words leaves a run-on nobody can read back. A name that is
    already one word -- `BaseBreedChance`, which is how the atlas writes a
    confirmed one -- is untouched, capital letters included.
    """
    words = name.split()
    if len(words) == 1:
        return words[0]
    return "".join(word[:1].upper() + word[1:] for word in words)


def _replace_read(statements: list[Statement], path: str, name: str) -> list[Statement]:
    return [
        Block(one.header.replace(path, name), _replace_read(one.body, path, name))
        if isinstance(one, Block)
        else Leaf(one.text.replace(path, name))
        for one in statements
    ]

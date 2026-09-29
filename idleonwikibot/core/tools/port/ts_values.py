"""What the two exports' rows say, joined by key and matched by value.

`ts_changelog` compares *declarations* -- which interfaces exist and which
fields they name. That misses the difference a consumer actually gets hurt by:
a field that keeps its name and changes what it holds. No compiler and no test
on either side catches one, and `ConstructionBuildingRepo.bonus` was an empty string in all
27 rows for exactly as long as nobody looked.

So this reads the emitted rows themselves and asks three questions of every
field, in this order:

**renamed** -- the values reappear under another name, so a consumer codemods
one identifier. **changed** -- the name survives and the values do not, which is
the dangerous case. **gone** -- the values are nowhere on this project's side.

Two ways of getting this wrong are worth naming, because both produce a
plausible answer that is entirely wrong.

**Rows are joined by the key each side declares them with, never by position.**
`new ItemBase("Copper", ...)` names its row; the two exports need not emit
their rows in the same order, and pairing the *n*th of one against the *n*th of
the other reports every field of every row as changed. A name beats a number:
where both sides declare rows by number the index is the key, but a column of
unique integers matching another column of unique integers is arithmetic rather
than identity, so a text key is always preferred.

**A column of two distinct values matches every other column of two distinct
values.** Value-matching proposed `bronzeNode -> x7` and `x1 -> x3` on columns
carrying nothing but zeroes and ones. Those are counted and reported as the
edge of the measurement rather than published as renames: some of them are real
and none of them are evidenced.

Parsed with regular expressions, deliberately -- the rule against them is about
the game's minified JavaScript. These files are generated from templates, one
declaration per line, which is the shape a regular expression is for.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

#: ``new AchievementBase(0, <AchievementModel>{`` -- one per row.
ROW = re.compile(r"new\s+\w+Base\s*\(")

#: ``<ComponentModel>{`` before an object or an array.
CAST = re.compile(r"<\s*\w+\s*>\s*(?=[{\[])")

#: ``ComponentKindEnum.Item``, which is a name in TypeScript and a string in the
#: JSON the fork emits for the same column.
MEMBER = re.compile(r"\b\w+Enum\.(\w+)")

#: A cast at the end of the constructor's first argument, as in
#: ``new BaseItemBase("Copper", <OreItemModel>``.
TRAILING_CAST = re.compile(r"<\s*\w+\s*>\s*$")

#: ``new GameText("Quick_Ref_Access")``. This export wraps every text field this
#: way so a consumer gets both forms; the fork writes a bare string. The wrapper
#: is unwrapped to the text it holds, which is the game's own -- underscores and
#: all -- so the two sides are compared on the same footing.
WRAPPED = re.compile(r'new\s+GameText\(\s*("(?:[^"\\]|\\.)*")\s*\)')

#: How many distinct values a column needs before two of them matching is taken
#: as evidence that one was renamed to the other. Three or fewer is a
#: coincidence waiting to be published as a finding.
MIN_DISTINCT = 4

#: The share of a column's values that must be distinct before it can name the
#: rows. Not all of them: a repository may ship a duplicate id, and either side
#: may carry padding rows the other drops.
DISTINCT_ENOUGH = 0.8

#: A share of the smaller side's rows that a join has to reach before it is
#: believed. Below it the two repositories are not the same table and saying so
#: is better than pairing a third of their rows.
MIN_OVERLAP = 0.5

#: What the fork writes into a cell to mean "nothing here", and what this
#: project writes instead. A field that matches only once these are levelled is the same
#: column renamed, not a column lost.
SENTINELS = frozenset({"", "Blank", "N/A", "-1", "_", "0"})

Fields = dict[str, object]


@dataclass(frozen=True)
class Row:
    """One row of a repository, as the export declares it."""

    #: The constructor's first argument -- an item name, or a row number.
    key: object
    fields: Fields


@dataclass
class Verdict:
    """What became of one repository's fields between the two exports.

    Every field of theirs lands in exactly one of :attr:`kept`,
    :attr:`changed`, :attr:`renamed`, :attr:`loose`, :attr:`rejected` and
    :attr:`gone`, so the four counts add up to what they emit and a field
    cannot go missing from the accounting by falling between two buckets.
    """

    #: How the rows were paired, as ``ours=theirs``, or ``position``.
    how: str
    #: Rows the join actually paired.
    rows: int = 0
    #: How many rows each side brought, before pairing. **A field verdict is
    #: only worth as much as the pairing under it**: where the two sides hold
    #: the same thing in different shapes nothing pairs, every field falls out
    #: of the accounting, and the repository goes unchecked without saying so.
    #: These two are what let a caller notice.
    ours_rows: int = 0
    theirs_rows: int = 0
    #: Same name, same values.
    kept: list[str] = field(default_factory=list)
    #: Same name, different values. The dangerous bucket.
    changed: list[str] = field(default_factory=list)
    #: Same name, and the same text once the game's underscores are read as
    #: spaces. Not a change: this export carries both forms and the fork
    #: carries whichever one it happened to store, so a consumer reaches either.
    reformatted: list[str] = field(default_factory=list)
    #: ``(theirs, ours)`` -- the same column under a new name.
    renamed: list[tuple[str, str]] = field(default_factory=list)
    #: ``(theirs, ours)`` -- the same column under a new name and with a
    #: difference this project made on purpose, such as a number the game wrote
    #: as a string.
    loose: list[tuple[str, str]] = field(default_factory=list)
    #: ``(theirs, ours, distinct)`` -- a value match on too few distinct values
    #: to be evidence.
    rejected: list[tuple[str, str, int]] = field(default_factory=list)
    #: Theirs, with no counterpart in this project's rows.
    gone: list[str] = field(default_factory=list)
    #: Ours, with no counterpart in theirs.
    only_ours: list[str] = field(default_factory=list)
    #: For each changed field, how many of the paired rows disagree. A field
    #: that differs on 1 row of 2,458 and one that differs on all of them need
    #: different answers, and the count is what tells them apart.
    differing: dict[str, int] = field(default_factory=dict)
    #: For each changed field, the first disagreeing row as ``(theirs, ours)``.
    #: One example is what makes a difference readable; the whole column is
    #: what makes a report unreadable.
    samples: dict[str, tuple[str, str]] = field(default_factory=dict)


def read_rows(path: Path) -> list[Row]:
    """Every row one ``data/*.ts`` file declares.

    A row whose object literal will not parse is skipped rather than raised on:
    one unreadable row in a repository of 2,400 must not cost the comparison
    the other 2,399, and a row that never arrives shows up as a smaller join.
    """
    text = path.read_text(encoding="utf-8")
    found: list[Row] = []
    for match in ROW.finditer(text):
        arguments = _balanced(text, match.end() - 1, "(", ")")[1:-1]
        brace = arguments.find("{")
        if brace == -1:
            continue
        head = TRAILING_CAST.sub("", arguments[:brace].rstrip()).rstrip().rstrip(",")
        try:
            fields = json.loads(_plain(_balanced(arguments, brace, "{", "}")))
        except json.JSONDecodeError:
            continue
        found.append(Row(key=_scalar(head.rstrip()), fields=fields))
    return found


def read_side(root: Path) -> dict[str, list[Row]]:
    """Every repository in one export's ``data/`` folder, by name."""
    folder = root / "data"
    if not folder.is_dir():
        return {}
    return {path.stem: read_rows(path) for path in sorted(folder.glob("*.ts"))}


def _plain(body: str) -> str:
    """A TypeScript object literal as the JSON it otherwise already is."""
    body = CAST.sub("", body)
    body = MEMBER.sub(lambda one: json.dumps(one.group(1)), body)
    body = WRAPPED.sub(lambda one: one.group(1), body)
    return re.sub(r"\bundefined\b", "null", body)


def _scalar(text: str) -> object:
    """A constructor argument as the value it stands for."""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return text


def _balanced(text: str, start: int, opener: str, closer: str) -> str:
    """The bracketed span beginning at `start`, ignoring brackets in strings.

    Raises:
        ValueError: If the span never closes, which means the file is not the
            generated TypeScript this reads and saying so beats returning the
            rest of it.
    """
    depth, index, quoted, escaped = 0, start, False, False
    while index < len(text):
        character = text[index]
        if quoted:
            if escaped:
                escaped = False
            elif character == "\\":
                escaped = True
            elif character == '"':
                quoted = False
        elif character == '"':
            quoted = True
        elif character == opener:
            depth += 1
        elif character == closer:
            depth -= 1
            if depth == 0:
                return text[start : index + 1]
        index += 1
    raise ValueError(f"Unclosed {opener} at {start}.")


def _flat(value: object) -> str:
    """A value rendered so two of them compare as the export writes them."""
    return json.dumps(value, sort_keys=True, default=str)


def _shown(value: object) -> object:
    """A value with the game's underscores read as spaces, and nothing else.

    Narrower than :func:`_levelled` on purpose. It settles whether two sides
    hold the same text in different forms; it must not also level away case,
    which is a real difference -- the fork title-cases three tables for the
    wiki's benefit and that is a decision, not a formatting artefact.
    """
    if isinstance(value, str):
        return value.replace("_", " ").replace("|", " ").strip()
    if isinstance(value, list):
        return [_shown(one) for one in value]
    if isinstance(value, dict):
        return {key: _shown(one) for key, one in value.items()}
    return value


def _same_text(mine: list[object], yours: list[object]) -> bool:
    """Whether two columns hold the same text in different forms."""
    return any(isinstance(one, str) for one in mine + yours) and [
        _shown(one) for one in mine
    ] == [_shown(one) for one in yours]


def _levelled(value: object) -> str:
    """A value with the differences this project made on purpose taken out.

    A number the game wrote as a string, a sentinel standing in for a blank,
    the game's underscores, and the `{`/`}` the fork strips out of display text
    are all differences one side or the other made on purpose. Two columns that
    agree only once those are levelled away are one column renamed -- reported
    as such rather than as a column lost and another gained, which is what the
    strict comparison alone would say.

    Deliberately wider than :func:`_shown`, and used only to match a rename.
    What it levels away still shows up in the report, because a field the two
    sides both name is compared with the narrower rule.
    """
    if isinstance(value, bool):
        return repr(value)
    if isinstance(value, str):
        text = value.strip()
        if text in SENTINELS:
            return "<blank>"
        try:
            return _levelled(float(text))
        except ValueError:
            for one in ("_", "|", "{", "}"):
                text = text.replace(one, " " if one in "_|" else "")
            return " ".join(text.split()).casefold()
    if isinstance(value, (int, float)):
        return "<blank>" if value in (0, -1) else repr(float(value))
    if value is None:
        return "<blank>"
    if isinstance(value, list):
        return "[" + ",".join(_levelled(one) for one in value) + "]"
    if isinstance(value, dict):
        inner = sorted((str(k).casefold(), _levelled(v)) for k, v in value.items())
        return "{" + ",".join(f"{k}:{v}" for k, v in inner) + "}"
    return _flat(value)


def _identities(rows: list[Row], text: bool) -> list[tuple[str, dict[str, Fields]]]:
    """Every way this side names its rows, as a mapping from name to row.

    Args:
        rows: One repository's rows.
        text: Whether to offer the text keys or the numeric ones. The two are
            asked for separately so a text key can be preferred outright.
    """
    found: list[tuple[str, dict[str, Fields]]] = []
    if rows and isinstance(rows[0].key, str) is text:
        keys = [one.key for one in rows]
        if len(set(keys)) == len(keys):
            found.append(("key", {str(one.key): one.fields for one in rows}))
    for name in _unique_fields(rows):
        if all(isinstance(one.fields.get(name), str) for one in rows) is not text:
            continue
        seen: dict[str, Fields] = {}
        for one in rows:
            seen.setdefault(_flat(one.fields.get(name)).strip('"'), one.fields)
        found.append((name, seen))
    return found


def _unique_fields(rows: list[Row]) -> list[str]:
    """Fields every row carries and almost every row carries a distinct value of.

    Almost, rather than every, and the slack is what makes `CardRepo` joinable
    at all: it ships one card id twice on both sides, and this export carries 39
    padding rows the fork leaves out, so 273 of its 312 ids are distinct.
    Refusing the field over that leaves the repository unjoinable and 272 real
    pairings unmade. The join still has to reach :data:`MIN_OVERLAP` afterwards,
    so a field this admits cannot pair two unrelated tables on its own.
    """
    if not rows:
        return []
    shared = set(rows[0].fields).intersection(*(set(one.fields) for one in rows))
    found = []
    for name in sorted(shared):
        values = [one.fields.get(name) for one in rows]
        if not all(isinstance(one, (str, int)) and one not in ("", None) for one in values):
            continue
        if len({_flat(one) for one in values}) >= DISTINCT_ENOUGH * len(values):
            found.append(name)
    return found


def join(ours: list[Row], theirs: list[Row]) -> tuple[str, list[tuple[Fields, Fields]]]:
    """Pair the two sides' rows by the key each declares them with.

    Returns:
        How they were paired, and the pairs. ``position`` where neither side
        names its rows and the two are the same length, and ``none`` with no
        pairs where even that is not available -- which says the two
        repositories hold different things and is a finding of its own.
    """
    for text in (True, False):
        best = _closest(ours, theirs, text)
        if best is not None:
            return best
    if ours and len(ours) == len(theirs):
        return "position", [(a.fields, b.fields) for a, b in zip(ours, theirs, strict=True)]
    return "none", []


def _closest(
    ours: list[Row], theirs: list[Row], text: bool
) -> tuple[str, list[tuple[Fields, Fields]]] | None:
    """The pairing of most rows among the keys of one kind, if it reaches the bar."""
    best: tuple[int, str, str, dict[str, Fields], dict[str, Fields]] | None = None
    for mine_name, mine in _identities(ours, text):
        for their_name, yours in _identities(theirs, text):
            overlap = len(set(mine) & set(yours))
            if best is None or overlap > best[0]:
                best = (overlap, mine_name, their_name, mine, yours)
    if best is None or not best[0] or best[0] < MIN_OVERLAP * min(len(ours), len(theirs)):
        return None
    _, mine_name, their_name, mine, yours = best
    shared = sorted(set(mine) & set(yours))
    return f"{mine_name}={their_name}", [(mine[one], yours[one]) for one in shared]


def compare(
    how: str,
    pairs: list[tuple[Fields, Fields]],
    ours_rows: int = 0,
    theirs_rows: int = 0,
) -> Verdict:
    """Sort every field of a paired repository into what became of it.

    Args:
        how: How the rows were paired, from :func:`join`.
        pairs: The paired rows.
        ours_rows: How many rows this project's side brought, before pairing.
        theirs_rows: The same for theirs. Both default to the number paired,
            which is what a caller not asking about alignment means.
    """
    verdict = Verdict(
        how=how,
        rows=len(pairs),
        ours_rows=ours_rows or len(pairs),
        theirs_rows=theirs_rows or len(pairs),
    )
    if not pairs:
        return verdict
    mine = _columns(pairs, 0)
    yours = _columns(pairs, 1)
    for name in sorted(yours):
        if name not in mine:
            continue
        if mine[name] == yours[name]:
            verdict.kept.append(name)
            continue
        if _same_text(mine[name], yours[name]):
            verdict.reformatted.append(name)
            continue
        verdict.changed.append(name)
        # Counted and sampled after the two forms of the game's text are
        # levelled, because a text field differs on nearly every row for that
        # reason alone: `displayName` reads as 2,036 rows changed and is 2.
        # Where nothing survives that levelling the difference is not textual --
        # a number written as a string, a key that only reorders -- and the
        # strict rows are what there is to show.
        strictly = [
            (_flat(theirs), _flat(ours))
            for ours, theirs in zip(mine[name], yours[name], strict=True)
            if _flat(ours) != _flat(theirs)
        ]
        beyond = [
            (_flat(theirs), _flat(ours))
            for ours, theirs in zip(mine[name], yours[name], strict=True)
            if _shown(ours) != _shown(theirs)
        ]
        apart = beyond or strictly
        verdict.differing[name] = len(apart)
        if apart:
            verdict.samples[name] = apart[0]
    their_only = [one for one in sorted(yours) if one not in mine]
    our_only = [one for one in sorted(mine) if one not in yours]
    taken = _match(verdict, their_only, our_only, mine, yours, _flat)
    _match(verdict, [one for one in their_only if one not in taken], our_only, mine, yours, _levelled)
    settled = (
        {one for one, _ in verdict.renamed}
        | {one for one, _ in verdict.loose}
        | {one for one, _, _ in verdict.rejected}
    )
    claimed = {one for _, one in verdict.renamed} | {one for _, one in verdict.loose}
    verdict.gone = [one for one in their_only if one not in settled]
    verdict.only_ours = [one for one in our_only if one not in claimed]
    return verdict


def _columns(pairs: list[tuple[Fields, Fields]], side: int) -> dict[str, list[object]]:
    """One side's fields as a column of values each, in the paired row order."""
    names = {one for row in pairs for one in row[side]}
    return {name: [row[side].get(name) for row in pairs] for name in names}


def _match(
    verdict: Verdict,
    their_only: list[str],
    our_only: list[str],
    mine: dict[str, list[object]],
    yours: dict[str, list[object]],
    render: Callable[[object], str],
) -> set[str]:
    """Pair their unmatched fields against this project's by the values they
    carry.

    The first pass compares the values as written and the second compares them
    with this project's deliberate differences levelled away, so a rename that
    also
    changed a type is reported as one field rather than as two.
    """
    strict = render is _flat
    claimed = {one for _, one in verdict.renamed} | {one for _, one in verdict.loose}
    settled: set[str] = set()
    theirs_rendered = {one: [render(v) for v in yours[one]] for one in their_only}
    ours_rendered = {one: [render(v) for v in mine[one]] for one in our_only}
    for name in their_only:
        column = theirs_rendered[name]
        distinct = len(set(column))
        for ours_name in our_only:
            if ours_name in claimed or ours_rendered[ours_name] != column:
                continue
            if distinct < MIN_DISTINCT:
                if strict:
                    verdict.rejected.append((name, ours_name, distinct))
                    settled.add(name)
                break
            (verdict.renamed if strict else verdict.loose).append((name, ours_name))
            claimed.add(ours_name)
            settled.add(name)
            break
    return settled

"""The document: one section of the question list per renderer, and the words.

Each takes what a sweep in :mod:`question_finders` found and returns the lines
of one numbered section. Nothing here reads a tree, and nothing here decides
what to ask -- these are the sentences the person who wrote the game reads.

**:func:`check_vocabulary` is at the top because it outranks every one of
them.** It is the rule the whole document exists to keep: the reader has never
heard of this project, so a section may use the game's own section names, index
numbers, values and call-site counts, and nothing else. A section added below
without reading it is a section that names a repository on a page going to
somebody outside this project.
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from typing import Any

from idleonwikibot.core.tools.reports.question_finders import (
    ActorPicture,
    RaggedIndex,
    SaveContainer,
    StripedBlock,
    UnnamedRow,
    UnreachedRow,
    UnreadCurve,
    WrittenQuestion,
)
from idleonwikibot.core.tools.reports.unnamed_columns import (
    SectionColumns,
    UnnamedColumn,
)

#: Which numbered section the hand-written questions are. Last, after every
#: derived one, and named here because the heading and the sentence above it
#: both count from it.
WRITTEN_AT = 11

#: How many values of a ragged row to preview. Enough to read as a table, not
#: so many the bullet stops being a bullet.
PREVIEW_LIMIT = 6

#: How many values of an unreached row to show. The question is what the row
#: holds, so the values are the question rather than an illustration of it, and
#: a wider window is worth the line length. Sixteen is enough to see a ladder,
#: a run of ids or a repeating stride in the widest of them.
UNREACHED_PREVIEW_LIMIT = 16

#: How long a single previewed value is allowed to run before being cut off.
#: The game's longer strings are whole sentences, and one of those is enough to
#: make a bullet unreadable on its own.
VALUE_LIMIT = 40

#: Vocabulary that belongs to this project, not to the game. A question that
#: uses any of these could not be answered by someone who has never heard of
#: this codebase, which is the one rule the document exists to keep.
FORBIDDEN = (
    re.compile(r"\b[A-Z]\w*Repo\b"),
    re.compile(r"\bdocs/"),
    # The generated reports live under `reports/`, not `docs/`.
    # Both spellings are refused and the old one is not dropped: `docs/` is
    # still a directory here, so a question naming it still names a file the
    # person being asked has no way to open.
    re.compile(r"\breports/"),
    re.compile(r"\boverrides/"),
    re.compile(r"\btools/"),
    re.compile(r"\btools\."),
    re.compile(r"\.claude"),
    re.compile(r"_rules\.json"),
    re.compile(r"\bcli\.py"),
    re.compile(r"\bdecision \d+"),
    re.compile(r"\bTask \d+"),
    re.compile(r"\bwe (prefix|read|generate|port|export|track|propose)\b", re.I),
    re.compile(r"\bour \w+", re.I),
)


def check_vocabulary(text: str) -> list[str]:
    """Every match of this project's own vocabulary in text meant for someone else."""
    return [m.group(0) for pattern in FORBIDDEN for m in pattern.finditer(text)]


#: A compact range listing past this length reads worse than the plain count,
#: so a very scattered attribute like `OptionsListAccount` falls back to it.
SPAN_LIMIT = 80


def _span(slots: Counter[int]) -> str:
    """Slots as consecutive runs -- `0-9, 11, 21-27` -- or a plain count if that
    would run long. Either way it fits on one line, which is the bar the style
    sets."""
    ordered = sorted(slots)
    runs = []
    start = prev = ordered[0]
    for slot in ordered[1:]:
        if slot == prev + 1:
            prev = slot
            continue
        runs.append((start, prev))
        start = prev = slot
    runs.append((start, prev))
    compact = ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in runs)
    if len(compact) <= SPAN_LIMIT:
        return compact
    return f"{len(ordered)} slots between {ordered[0]} and {ordered[-1]}"


# ----------------------------------------------------------------------
# The public document


def _shorten(value: str) -> str:
    if len(value) <= VALUE_LIMIT:
        return value
    return value[: VALUE_LIMIT - 1].rstrip() + "…"


def row_preview(row: list[Any], limit: int = PREVIEW_LIMIT) -> str:
    """A row as text -- most entries are strings, but some hold nested lists.

    The limit is a parameter because the two callers want different amounts.
    A bullet naming an address wants a glimpse; a question whose whole subject
    *is* the values wants enough of them to be recognised without opening
    anything.
    """
    shown = row[:limit]
    text = ", ".join(_shorten(v if isinstance(v, str) else json.dumps(v)) for v in shown)
    if len(row) > limit:
        text += ", …"
    return text


def unnamed_row_question(rows: list[UnnamedRow]) -> list[str]:
    """Ask what the ids with no shipped display name are called.

    Separate from the column question because it is the other half of the same
    gap: there the table has a column nobody can name, here the table has a row.
    Both are answered by someone who knows what the data is for.
    """
    if not rows:
        return []
    by_namespace: dict[str, list[UnnamedRow]] = defaultdict(list)
    for row in rows:
        by_namespace[row.namespace].append(row)

    lines = [
        "",
        "## 4. What are these called?",
        "",
        f"**{len(rows)}** internal ids are used by the game's tables but have no "
        f"display name in the item or monster definitions, so nothing in the "
        f"data says what a player sees for them. Some are certainly unused "
        f"slots; the ones that are not are the question.",
        "",
    ]
    for namespace in sorted(by_namespace):
        group = by_namespace[namespace]
        lines.append(
            f"### Used as {'an item' if namespace == 'item' else 'a monster'} -- {len(group)} id(s)"
        )
        lines.append("")
        for row in group:
            where = ", ".join(f"`{name}`" for name in sorted(row.sections))
            lines.append(
                f"- `{row.identifier}` -- in {where}"
                if where
                else f"- `{row.identifier}`"
            )
        lines.append("")
    return lines


def unwritten_key_question(keys: list[tuple[str, str]]) -> list[str]:
    """The keys nothing in the game writes -- so nothing in the game can name."""
    if not keys:
        return []
    return [
        "---",
        "",
        "## 5. What are these cloud-save keys for?",
        "",
        f"A real cloud save carries **{len(keys)}** keys that the game's own save "
        "routine never writes, and that appear nowhere in the game's code. Every "
        "other key in the file is written by an `addSaveEntry` call that names "
        "the attribute behind it, so its meaning can be worked out; these cannot "
        "be, by anybody reading the game.",
        "",
        "They look like they are written by the server rather than by the client. "
        "A sentence each would settle all of them:",
        "",
        *[f"- `{key}` -- holds {shape}" for key, shape in keys],
        "",
    ]


def span_question(spans: list[tuple[str, int, int, int]]) -> list[str]:
    """The runs of save slots that are read only as a group and have no name."""
    if not spans:
        return []
    return [
        "---",
        "",
        "## 6. What is each of these runs of save slots?",
        "",
        f"**{len(spans)}** attributes have a run of consecutive slots that the "
        "game's own code only ever reads inside a loop, all together, never one "
        "at a time. Because no single slot is ever read on its own, nothing in "
        "the game attaches a word to any of them, and the run's meaning cannot "
        "be worked out from the code at all.",
        "",
        "A few words on what each run is would settle them:",
        "",
        *[
            f"- `{container}` -- slots {low} to {high} "
            f"({high - low + 1} of them, read by {reads} "
            f"{'formula' if reads == 1 else 'formulas'})"
            for container, low, high, reads in spans
        ],
        "",
    ]


def actor_picture_question(kinds: list[ActorPicture]) -> list[str]:
    """Which of a kind's pictures each thing placed on a map is meant to show."""
    if not kinds:
        return []
    return [
        "---",
        "",
        "## 8. Which picture is each thing on a map meant to show?",
        "",
        "A map file lists everything standing on it: what kind of thing it is, "
        "where it stands, how big it is and which layer it is on. It does not "
        "say which of that kind's pictures the thing shows, and neither does "
        "anything else in the packaged files -- so every one of the "
        f"{sum(one.instances for one in kinds)} things placed across the maps "
        "can only be drawn as its kind's first picture.",
        "",
        "A sentence on where that choice is made would settle every map at once:",
        "",
        *[
            f"- `{one.kind}` -- {one.instances} placed across {one.maps} "
            f"{'map' if one.maps == 1 else 'maps'}, with {one.pictures} "
            "pictures to choose between"
            for one in kinds
        ],
        "",
    ]


def unread_curve_question(curves: list[UnreadCurve]) -> list[str]:
    """What the growth functions nothing recognises are."""
    if not curves:
        return []
    total = sum(one.unread for one in curves)
    lines = [
        "",
        "## 10. What are these growth functions?",
        "",
        f"**{total}** rows name a growth function that is not one of the "
        f"thirteen `_customBlock_ArbitraryCode5Inputs` has a branch for. Each "
        f"is either a branch somewhere else, or a word in that column that is "
        f"not a growth function at all. Positions count from 0.",
        "",
    ]
    for one in curves:
        said = ", ".join(
            f"`{name}` on {count}" for name, count in sorted(one.names.items())
        )
        tail = (
            f"; {one.read} row(s) of the same column name one of the thirteen"
            if one.read
            else "; no row of this column names one of the thirteen"
        )
        lines.append(f"- {one.table} column {one.column} -- {said}{tail}")
    lines.append("")
    return lines


def public_preamble(version: str) -> list[str]:
    """What the document is, and that the names in it are the game's own."""
    return [
        "# Questions about Legends of Idleon's data",
        "",
        "Questions about the game's own data, from reading the shipped logic. Where",
        "the data suggests an answer it is offered as a guess -- confirming or",
        "correcting one is quicker than explaining from scratch.",
        "",
        "Section and index names are the game's own. All measurements are from build",
        f"`{version}`.",
        "",
        "---",
        "",
    ]


def save_slot_question(open_containers: dict[str, SaveContainer]) -> list[str]:
    """Question 1: the numbered save slots nothing shipped can name.

    The shipped-name collisions are listed separately and hedged on purpose. A
    slot number and a table row are two different kinds of thing that happen to
    look alike, and treating a coincidence of names as an answer is the mistake
    this whole document exists to avoid making on the developer's behalf.
    """
    unshipped = {n: c for n, c in open_containers.items() if not c.shipped}
    shipped = {n: c for n, c in open_containers.items() if c.shipped}
    sites = sum(c.sites for c in unshipped.values())

    lines = [
        "## 1. What does each numbered save slot hold?",
        "",
        f"**{len(open_containers)}** attributes are read at a literal slot number "
        f"somewhere in the game's own formulas, **{len(unshipped)}** of them not "
        f"the name of any table the game ships -- nothing can name their slots but "
        f"the person who wrote the save format. Listed slots are the ones actually "
        f"used, not the attribute's full width. **{sites}** call sites in "
        "total.",
        "",
    ]
    for name, container in sorted(unshipped.items(), key=lambda kv: -kv[1].sites):
        lines.append(f"- `{name}` -- {_span(container.slots)}")
    if shipped:
        lines += [
            "",
            "Three of these also happen to share a name with a table the game ships. "
            "Their slots mostly land inside that table's row count, but not always, so "
            "the table is not assumed to be the answer -- a slot number and a table row "
            "are two different kinds of thing that happen to look alike:",
            "",
        ]
        for name, container in sorted(shipped.items()):
            lines.append(
                f"- `{name}` -- {_span(container.slots)}; the shipped table has "
                f"{container.shipped_rows} rows, and {container.inside_shipped} of "
                f"{len(container.slots)} slots land inside that count"
            )
    return lines


def ragged_index_question(ragged: list[RaggedIndex]) -> list[str]:
    """Question 2: entries of ragged sections that nothing names."""
    lines = [
        "",
        "## 2. What is at these ragged-section indices?",
        "",
        "Each is one entry of a section whose entries have differing widths. `w` is",
        "the number of values in that entry.",
        "",
    ]
    for entry in sorted(ragged, key=lambda e: (e.section, e.index)):
        lines.append(_ragged_bullet(entry))
    lines.append("")
    return lines


def _ragged_bullet(entry: RaggedIndex) -> str:
    """One ragged index, with its row and any same-width neighbour.

    The neighbour is offered as a question rather than a claim: a matching width
    is a hint that two entries are the same kind of table, and nothing more.

    The entry's own values are not shown. They are how this project worked out
    that the entry is unnamed, and the person reading this wrote the table -- the
    address and the width are the whole question. The values are in the internal
    copy, for the reader who is trying to work out what the entry is.
    """
    if entry.row is None:
        return (
            f"- `{entry.section}[{entry.index}]` -- no such row ({entry.hits} references)"
        )
    bullet = f"- `{entry.section}[{entry.index}]` w{entry.width}"
    match = entry.matching_neighbour
    if match is not None:
        n_index, n_name, n_width = match
        bullet += (
            f". Same width (w{n_width}) as `[{n_index} = {n_name}]` "
            "-- the same kind of table?"
        )
    return bullet


def unreached_row_question(rows: list[UnreachedRow]) -> list[str]:
    """Question 9: entries nothing reads, holding only numbers.

    The values are shown here, and deliberately, where question 2 shows only an
    address. The two questions are not the same question. Question 2 asks about
    an entry the game reads, so the address and the width are the whole of it
    and the person being asked wrote the table. This asks about an entry nothing
    reads, where the numbers are all there is to go on -- so the numbers have to
    be on the page, or the question cannot be answered without opening the data.
    """
    if not rows:
        return []
    by_section: dict[str, list[UnreachedRow]] = defaultdict(list)
    for entry in rows:
        by_section[entry.section].append(entry)
    lines = [
        "",
        "## 9. What is in these entries that nothing reads?",
        "",
        f"**{len(rows)}** entries across **{len(by_section)}** ragged sections that no",
        "formula reads and that hold only numbers, so there is nothing to go on but",
        "the numbers themselves. They are printed below. A ladder of costs, a run of",
        "levels, a list of ids into another table -- any of those would be an answer.",
        "",
    ]
    for section in sorted(by_section):
        entries = by_section[section]
        counted = "1 entry" if len(entries) == 1 else f"{len(entries)} entries"
        lines += [f"### `{section}` -- {counted}", ""]
        for entry in sorted(entries, key=lambda e: e.index):
            preview = row_preview(entry.row, UNREACHED_PREVIEW_LIMIT)
            lines.append(f"- `[{entry.index}]` w{entry.width}: {preview}")
        lines.append("")
    return lines


def unnamed_column_question(columns: list[SectionColumns]) -> list[str]:
    """Question 3: columns that are read but that nothing names.

    One line per table, listing the positions that need a name. It used to print
    each table's first row numbered out and a few sampled values per column,
    which ran to hundreds of lines; the person reading this wrote the tables, so
    naming one and pointing at a position is the whole question. The samples are
    still gathered and still go in the internal copy, where they are read by
    somebody who does *not* already know what the column is.

    Grouped by table, and within a table in column order, so the developer reads
    one of their own tables at a time rather than a flat list ordered by
    something of ours.
    """
    fields = sum(len(one.sites) for section in columns for one in section.columns)
    total = sum(len(section.columns) for section in columns)
    lines = [
        "",
        "## 3. What do these columns hold?",
        "",
        f"**{total}** columns across **{len(columns)}** tables are read without "
        f"anything naming them, so whatever reads them has to call them by their "
        f"position. Every other column of these tables is understood; these are "
        f"the leftovers. Positions count from 0.",
        "",
    ]
    if fields != total:
        lines += [
            f"({fields} readers, {total} distinct columns -- some of these tables "
            f"are read in more than one place, and the same column is not a "
            f"different question for each.)",
            "",
        ]
    fixed = sum(
        1
        for section in columns
        for column in section.columns
        if column.constant is not None
    )
    if fixed:
        lines += [
            f"**{fixed} of them hold the same value in every row**, and that is "
            f"said in brackets below. A position that never varies is a "
            f"different question from one that varies unreadably -- it is either "
            f"reserved for something or left over from something -- and either "
            f"answer is a word rather than an explanation.",
            "",
        ]
    for section in columns:
        lines.append(f"- {section.table.rstrip(chr(44))} -- {_positions(section)}")
    lines.append("")
    return lines


def _positions(section: SectionColumns) -> str:
    """The positions of one table that need naming, as one phrase.

    A position holding one value throughout says so beside its number rather
    than in a list of its own, so the developer still reads one of their own
    tables at a time.
    """
    labels = {column.label for column in section.columns}
    word = labels.pop() if len(labels) == 1 else "column"
    numbers = ", ".join(_position(column, section.rows) for column in section.columns)
    plural = "s" if len(section.columns) != 1 else ""
    return f"{word}{plural} {numbers}"


def _position(column: UnnamedColumn, rows: int | None) -> str:
    """One position, with what it holds where it holds one thing throughout."""
    if column.constant is None:
        return str(column.column)
    everywhere = f"in all {rows} rows" if rows is not None else "in every row"
    return f"{column.column} (`{column.constant}` {everywhere})"


def _section_block(section: SectionColumns) -> list[str]:
    """One table: its shape, its first row numbered, then a bullet per column."""
    shape = []
    if section.rows is not None:
        shape.append(f"{section.rows} rows")
    if section.width is not None:
        shape.append(f"{section.width} values each")
    heading = f"### {section.table.rstrip(',')}"
    if shape:
        heading += f" -- {', '.join(shape)}"
    lines = [heading, ""]
    if section.first_row is not None:
        numbered = "  ".join(
            f"{index}=`{value}`" for index, value in enumerate(section.first_row)
        )
        lines += [f"First row: {numbered}", ""]
    else:
        lines += ["The table could not be read to sample it.", ""]
    for column in section.columns:
        sample = ", ".join(f"`{value}`" for value in column.sample)
        where = f"{column.label} {column.column}"
        lines.append(f"- {where} -- {sample}" if sample else f"- {where}")
    lines.append("")
    return lines


def striped_block_question(blocks: list[StripedBlock]) -> list[str]:
    """The stretches known to be one table's rows, with the quantity unknown."""
    if not blocks:
        return []
    return [
        "---",
        "",
        "## 7. What does each of these stretches hold, one per row?",
        "",
        f"**{len(blocks)}** stretches of a save attribute are exactly as long as "
        "a table the game reads at the same position, and the attribute holds "
        "that table's rows more than once over. So each stretch is one quantity "
        "per row -- a level, a cost, a count -- and which quantity is what "
        "nothing in the code says.",
        "",
        "One word each would settle them:",
        "",
        *[
            f"- `{one.attribute}` -- slots {one.first} to {one.last}, one per row "
            f"of `{one.table}` ({one.last - one.first + 1} rows)"
            + (f"; {one.answered} of them already answered" if one.answered else "")
            for one in blocks
        ],
        "",
    ]


def written_question(written: list[WrittenQuestion]) -> list[str]:
    """The last section: questions a person added rather than the sweep.

    **A reader must be able to tell which questions the code found and which a
    person wrote**, so these are one section of their own with a heading that
    says it, rather than mixed into the nine above. Each carries why it could
    not be derived, which is what stops the section becoming the place a
    derivable question goes to be forgotten.
    """
    if not written:
        return []
    lines = [
        "---",
        "",
        f"## {WRITTEN_AT}. Questions added by hand",
        "",
        f"**{len(written)}** questions that reading the data cannot raise, "
        "because the answer is not in it. The "
        f"{WRITTEN_AT - 1} above are found by sweeping the shipped tables and "
        "the shipped code; these were written out one at a time, and each says "
        "below why nothing could find it.",
        "",
    ]
    for one in written:
        lines += [
            f"### {one.ask}",
            "",
            f"*About `{one.about}`.*",
            "",
            f"{one.known}",
            "",
            f"Why this one is written out rather than found: {one.underived}.",
            "",
        ]
    return lines

"""Generate the list of questions about Legends of Idleon's own data.

Four kinds of question, all about things nothing in the shipped data can name:

* **Numbered save slots** -- the deciphered logic reads ``save.<Container>[<N>]``
  for 55 containers, and 52 of those are not any table the game ships, so nothing
  can name what slot ``N`` holds. Only the person who wrote the save format can.
* **Ragged section indices** -- entries of a section whose rows differ in width,
  where a repository needs a particular entry and nothing in the game names it.
  ``overrides/names/section_indexes/`` and ``reports/unknown-indexes.md`` already do
  the finding; this shows the actual row at each one, with its width and its
  already-named neighbours, so the question is answerable at a glance.
* **Unreached ragged entries** -- an entry of a ragged section that nothing
  reads, that nothing has named, and that holds only numbers, so it cannot name
  itself either. None of the three naming routes applies, which is why these are
  the one place the entry's own values are printed: the numbers are the whole
  question. Entries full of words are excluded on purpose -- those say what they
  are, and an unnamed one is unfinished work here rather than a question.
* **Unnamed columns** -- a column of a section that is read but that nothing
  names, so the field reading it is called ``x1`` rather than something invented.
  Swept out of the models by :mod:`core.tools.reports.unnamed_columns`, and asked per column
  of a section rather than per field of ours: the section name and the column
  number are the game's own words, and the field name is not.
* **Written questions** -- the one kind nothing sweeps. Some findings are not
  about a column of a table and are not about a slot of a save, and nothing in
  the bundle holds the answer, so no sweep can raise them: what
  ``Qindicator6.png`` means is a picture's meaning. They are written by hand in
  ``overrides/tables/written_questions.toml``, and a **regeneration keeps every
  one of them**, which is what the file is for -- a question that lives in a
  note somewhere is a question nobody sends.

The output, ``reports/questions-for-the-developer.md``, is for the person who wrote
the game and has never heard of this project. So it may use the game's own
section names, index numbers, values and call-site counts -- and nothing else.
No repository or module name, no file path under this project, no task or
decision number, and no "we" doing project work. ``check_vocabulary`` is the
guard: it is run on the rendered text before anything is written, and the same
check is pinned as a test, because this is the one rule the whole document
exists to keep.

Answers persist across regeneration two ways, both reusing an existing
mechanism rather than inventing a new one for this task alone:

* a ragged index dropped from ``reports/unknown-indexes.md`` once
  ``overrides/names/section_indexes/`` names it -- the loop ``core.tools.reports.index_atlas``
  already closes;
* a save container recorded in ``overrides/names/save_containers.toml`` -- new for
  this task, same shape as the other override files.

The three shipped-name containers (``Research``, ``TowerInfo``, ``DungItems``)
are reported but never answered from their own section: `docs/architecture.md`
found that route produces confident wrong labels on well-behaved-looking data,
so the shared name is shown as a caveat, not used as an override key.

Everything the public document must not say -- which outstanding repositories
an answer would unblock -- is real and worth keeping, so the same analysis pass
also writes ``reports/questions-internal.md`` for this project's own use.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.logic.rules import RuleRecord, load_rules
from idleonwikibot.core.save.evidence import describe, newest_save
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.tools.reports.shipped_names import row_id
from idleonwikibot.core.tools.reports.unnamed_columns import (
    SectionColumns,
    UnnamedColumn,
    nested_placeholders,
    unnamed_columns,
)
from idleonwikibot.repos.overrides import (
    load,
    placeholder_names,
    save_indexes,
    save_spans,
    save_verdicts,
)
from idleonwikibot.repos.version import Version

#: Which numbered section the hand-written questions are. Last, after every
#: derived one, and named here because the heading and the sentence above it
#: both count from it.
WRITTEN_AT = 11

#: The checkout, for the documents this tool reads and the two it writes.
ROOT = paths.REPO_ROOT

#: Where the generated reports live, kept apart from the hand-written docs.
REPORTS = paths.REPORTS_ROOT

#: The generated trees, named separately because they are not under :data:`ROOT`
#: -- they sit under `generated/`, which can be deleted and rebuilt at any time.
#: Both are module level so a test can point the whole tool at a fixture tree,
#: and **every read of either goes through the name** -- a `Version(version)`
#: taking its own default reads the real tree while the rest of the run reads
#: the fixture, which is a report about two different builds at once.
SECTIONS = paths.SECTIONS_ROOT
EXPORTED = paths.EXPORTED_ROOT

#: `save.PixelHelperActor[3]` -- a read of a numbered slot in the player's save.
SAVE_SLOT = re.compile(r"save\.(\w+)\[(\d+)\]")

#: One row of `reports/unknown-indexes.md`'s table -- itself generated text, so
#: reading it back with a pattern is the regex-over-our-own-output the coding
#: standard allows.
#:
#: Deliberately unanchored at the end. A column added after the hit count would
#: make a pattern that insisted the row ended there read *no* rows and report the
#: list as empty -- which looks exactly like every index having been
#: identified.
UNKNOWN_ROW = re.compile(r"^\| `(\w+)` \| (\d+) \| ([^|]+?) \| (\d+) \|")

#: A row of `reports/still-to-port.md`'s tables: repository, area, section, and
#: whatever detail column that bucket carries.
PORT_ROW = re.compile(r"^\| `([^`]+)` \| ([^|]+) \| `([^`]+)` \|")

#: A run of save slots as the deciphered logic notes it on a loop header:
#: ``# walks save.TowerInfo[9..17]``, with or without a name already
#: annotated into it -- a named span reads `[20..99 = Exotic Market levels]`,
#: and a pattern ending at the digits would miss every answered one.
_SPAN_NOTE = re.compile(r"\bsave\.(\w+)\[(\d+)\.\.(\d+)(?:[ =?][^\]]*)?\]")

#: How many values of a ragged row to preview. Enough to read as a table, not
#: so many the bullet stops being a bullet.
PREVIEW_LIMIT = 6

#: Ragged sections whose entries are named somewhere other than
#: `overrides/names/section_indexes/`, and the override file that names them.
#:
#: **`RANDOlist` entry names live in `overrides/tables/randolist.toml`**, keyed by
#: index and carrying a sample of the contents they were assigned to. An entry
#: named there is named, and a question list built from the section-index files
#: alone asks about 31 `RANDOlist` entries that already have an answer. Any
#: finder deciding whether a ragged entry is nameless has to read both.
SECOND_NAME_STORES = {"RANDOlist": "randolist", "RandoListo2": "randolisto2"}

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


# ----------------------------------------------------------------------
# Numbered save slots


@dataclass
class SaveContainer:
    name: str
    slots: Counter[int] = field(default_factory=Counter)
    shipped: bool = False
    #: Rows in the same-named shipped section, when `shipped` is true.
    shipped_rows: int | None = None

    @property
    def sites(self) -> int:
        return sum(self.slots.values())

    @property
    def inside_shipped(self) -> int:
        """How many of this container's slots fall within its shipped namesake's rows."""
        if self.shipped_rows is None:
            return 0
        return sum(1 for slot in self.slots if slot < self.shipped_rows)


def save_containers(
    rules: dict[str, RuleRecord], version: str
) -> dict[str, SaveContainer]:
    """Every `save.<container>[<literal>]` read, grouped by container."""
    shipped_dir = SECTIONS / version
    shipped_names = {
        p.stem for p in shipped_dir.glob("*.json") if not p.stem.startswith("_")
    }

    found: dict[str, SaveContainer] = {}
    for record in rules.values():
        for match in SAVE_SLOT.finditer(record.formula):
            name, slot = match.group(1), int(match.group(2))
            container = found.setdefault(name, SaveContainer(name))
            container.slots[slot] += 1

    for container in found.values():
        if container.name in shipped_names:
            container.shipped = True
            rows = json.loads(
                (shipped_dir / f"{container.name}.json").read_text(encoding="utf-8")
            )
            container.shipped_rows = len(rows) if isinstance(rows, (list, dict)) else None
    return found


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
# Ragged section indices


@dataclass
class RaggedIndex:
    section: str
    index: int
    hits: int
    #: The row at this index, or None if the index does not exist -- which is
    #: itself worth saying, not something to paper over.
    row: list[Any] | None
    width: int | None
    #: (index, name, width) of already-named entries in the same section.
    neighbours: list[tuple[int, str, int]]

    @property
    def matching_neighbour(self) -> tuple[int, str, int] | None:
        """A named neighbour whose row is exactly the same width as this one.

        The only structural evidence the brief allows: a width match to an
        unrelated table is not evidence, but a match within the same ragged
        section is the game's own layout saying two entries are the same kind
        of thing.
        """
        if self.width is None:
            return None
        for neighbour in self.neighbours:
            if neighbour[2] == self.width:
                return neighbour
        return None


def unknown_indexes(path: Path) -> list[tuple[str, int, str, int]]:
    """The (section, index, why, hits) rows of the unknown-indexes report."""
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = UNKNOWN_ROW.match(line)
        if match:
            rows.append(
                (
                    match.group(1),
                    int(match.group(2)),
                    match.group(3).strip(),
                    int(match.group(4)),
                )
            )
    return rows


def ragged_indexes(version: str) -> list[RaggedIndex]:
    """Unidentified ragged indices, with the row at each and its named neighbours.

    Filters live against `overrides/names/section_indexes/` rather than trusting
    `reports/unknown-indexes.md` to be freshly regenerated -- that file needs the
    fork's source and the bundle to rebuild, neither of which this generator
    has.
    """
    known = {
        (str(e["section"]), int(e["index"])): str(e["name"])
        for e in load("section_indexes").get("entry", [])
    }
    sections_dir = SECTIONS / version

    by_section: dict[str, list[tuple[int, str]]] = defaultdict(list)
    for (section, index), name in known.items():
        by_section[section].append((index, name))

    found: list[RaggedIndex] = []
    for section, index, _why, hits in unknown_indexes(REPORTS / "unknown-indexes.md"):
        if (section, index) in known:
            continue
        data = json.loads((sections_dir / f"{section}.json").read_text(encoding="utf-8"))
        row = data[index] if 0 <= index < len(data) else None
        width = len(row) if isinstance(row, list) else None

        neighbours = []
        for n_index, n_name in sorted(by_section.get(section, [])):
            n_row = data[n_index] if 0 <= n_index < len(data) else None
            if isinstance(n_row, list):
                neighbours.append((n_index, n_name, len(n_row)))
        found.append(RaggedIndex(section, index, hits, row, width, neighbours))
    return found


def named_ragged_entries() -> set[tuple[str, int]]:
    """Every ragged entry that carries a name, from every store that holds one.

    Two stores name them and they answer different questions. The section-index
    files say what *reads* an entry; `overrides/tables/randolist.toml` says what
    the entry *is*, and checks itself against a sample of the contents. An entry
    named in either is named, and asking about it again would spend the reader's
    attention on something already answered.

    Returns:
        ``(section, index)`` for every named entry.
    """
    named = {
        (str(e["section"]), int(e["index"]))
        for e in load("section_indexes").get("entry", [])
    }
    for section, store in SECOND_NAME_STORES.items():
        for entry in load(store).get("entry", []):
            if entry.get("name"):
                named.add((section, int(entry["index"])))
    return named


@dataclass(frozen=True, slots=True)
class UnreachedRow:
    """One entry of a ragged section that no route this project has can reach.

    Three routes name a ragged entry: a rule or a function that reads it, and
    the entry's own contents. This is an entry where none of the three applies
    -- nothing reads it, nothing has named it, and every value in it is a
    number, so it cannot name itself either.
    """

    section: str
    index: int
    row: list[Any]

    @property
    def width(self) -> int:
        return len(self.row)


def _is_all_numeric(row: Any) -> bool:
    """Whether every value in a row is a number, so the row cannot name itself.

    Decided on the values as the extractor produced them, which is a mixture of
    numbers and their string spellings -- `.20` and `-1` are both numbers the
    game wrote as text, and a row of those names itself no better than a row of
    ints.
    """
    if not isinstance(row, list) or not row:
        return False
    return all(_is_number(value) for value in row)


def _is_number(value: Any) -> bool:
    """Whether one extracted value is a number, however the game spelled it."""
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return True
    if not isinstance(value, str):
        return False
    try:
        float(value.strip())
    except ValueError:
        return False
    return True


def unreached_rows(version: str, sections: set[str] | None = None) -> list[UnreachedRow]:
    """Ragged entries nothing reads, nothing names, and that hold only numbers.

    The bound is what makes this askable rather than a dump. Ragged entries that
    nothing reads and nothing names number **1,482** on build `1.20d`; the ones
    that also cannot name themselves number **68**. The difference is entries
    full of words, and one of those is unfinished work here rather than a
    question for anyone else -- the values say what the entry is, and nobody had
    yet written it down.

    Args:
        version: Extracted build to read the sections of.
        sections: Which ragged sections to look at. Defaults to every section
            with an override file, which is every one whose entries have been
            looked at at all.

    Returns:
        One entry per unreached row, in section then index order.
    """
    known = named_ragged_entries()
    read = {
        (section, index)
        for section, index, _why, _hits in unknown_indexes(REPORTS / "unknown-indexes.md")
    }
    wanted = sections if sections is not None else {s for s, _ in known}

    found: list[UnreachedRow] = []
    for section in sorted(wanted):
        path = SECTIONS / version / f"{section}.json"
        if not path.is_file():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            continue
        for index, row in enumerate(data):
            if (section, index) in known or (section, index) in read:
                continue
            if _is_all_numeric(row):
                found.append(UnreachedRow(section, index, row))
    return found


# ----------------------------------------------------------------------
# The public document


def _shorten(value: str) -> str:
    if len(value) <= VALUE_LIMIT:
        return value
    return value[: VALUE_LIMIT - 1].rstrip() + "…"


def _row_preview(row: list[Any], limit: int = PREVIEW_LIMIT) -> str:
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


@dataclass
class UnnamedRow:
    """One internal id the game's own definition tables give no display name.

    Grouped by the section the id was read from, never by the repository that
    read it: the public document must be readable by someone who has never seen
    this project, and a table name is the game's own where a repository name is
    ours.
    """

    namespace: str
    identifier: str
    sections: set[str] = field(default_factory=set)


def unnamed_rows(version: str) -> list[UnnamedRow]:
    """Ids that reach a repository but that no definition table names.

    Deduplicated across repositories. The same id often appears in several --
    a monster is in its drop table and on its map -- and asking about it once
    per place would turn 300 questions into a thousand.

    **An id that names a table is not an unnamed thing; it is a reference.**
    `DropTable1` reaches the drop-source table as the name of a shared drop
    table, and nothing names *that* because it is not something a player sees.
    Such ids are left out by asking which tables are in a naming namespace at
    all: a key of one that is not is structural. That needs no list of patterns
    and keeps working as tables are added.

    Repositories that join others rather than reading a section of their own
    contribute their ids but no table name; the id is almost always also held
    by one of the tables they join, which is where the name comes from.
    """
    from idleonwikibot.repos.base import Loader
    from idleonwikibot.repos.registry import all_repositories
    from idleonwikibot.repos.version import Version

    built = Version(version, SECTIONS)
    loader = Loader.for_version(built)
    found: dict[tuple[str, str], UnnamedRow] = {}

    # Keys of the tables that are not in a naming namespace at all. Those keys
    # are structural -- `DropTable1` names a shared drop table, not a thing a
    # player sees -- so an id that is one of them has its answer already.
    structural: set[str] = set()
    for repo_cls in all_repositories():
        if repo_cls.names_from is not None:
            continue
        if not repo_cls(built).sections_present():
            continue
        structural.update(loader.get(repo_cls).by_key)

    for repo_cls in all_repositories():
        if repo_cls.names_from is None:
            continue
        if not repo_cls(built).sections_present():
            continue
        repo = loader.get(repo_cls)
        namespace = str(repo_cls.names_from)
        for row in repo.as_list:
            if getattr(row, "display_name", None):
                continue
            identifier = row_id(row)
            if not _askable(identifier) or identifier in structural:
                continue
            entry = found.setdefault(
                (namespace, identifier), UnnamedRow(namespace, identifier)
            )
            entry.sections.update(repo_cls.sections)

    return sorted(found.values(), key=lambda one: (one.namespace, one.identifier))


def _askable(identifier: str) -> bool:
    """Whether an id is worth a person's attention.

    Two kinds are not. A model's repr means the row carried no id field this
    could read -- a defect here, not a question for anyone, and printing it
    would send someone this project's own internals. And a name the game itself
    uses for padding is already answered: `FILLER` is not a thing anybody
    forgot to name.
    """
    if not identifier or "(" in identifier or "=" in identifier:
        return False
    return identifier.strip().lower() not in placeholder_names()


def _unnamed_row_question(rows: list[UnnamedRow]) -> list[str]:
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


def unwritten_keys(version: str, saves: Path) -> list[tuple[str, str]]:
    """Keys a real cloud save carries that the game's own save routine never writes.

    The game ships its serialiser, and every entry it writes names both the key
    and the attribute behind it. A key in the file that no entry accounts for
    was put there by something else -- and eleven of them appear nowhere in the
    game's code at all, so nothing that can be read says what they hold.

    Returns nothing when no save is available, which is not an error: this
    document was four questions before any save existed.
    """
    state = newest_save(saves, Version(version, SECTIONS)) if saves.is_dir() else None
    if state is None:
        return []
    # The per-character marker is left out. The game writes it as a bare number
    # with no attribute behind it, so it is unaccounted for by construction
    # rather than by anything worth asking about.
    return [
        (key, describe(state.raw[key]))
        for key in state.unplaced
        if not key.startswith("CharSAVED")
    ]


def _unwritten_key_question(keys: list[tuple[str, str]]) -> list[str]:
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


def unnamed_spans(rules: dict[str, Any]) -> list[tuple[str, int, int, int]]:
    """Every run of save slots a loop walks that nobody has been able to name.

    A span is a group of slots read only in bulk, which is why the routes that
    key on a slot being read *individually* never reach one. Two things close a
    span, and both are answers rather than silences:

    - somebody writes the run down, spelled ``span = [20, 99]``;
    - **every slot inside it has a name.** A run whose members are all named is
      described already, and asking what it is would be asking about something
      the atlas states slot by slot. ``save.TowerInfo[9..17]`` left this list
      that way: the paired-index route names all nine after the towers the
      shipped table holds at those rows.

    Returns:
        ``(container, first, last, how many rules read it)``, first slot first.
    """
    recorded = save_spans()
    slots = save_indexes()
    open_spans = []
    for (container, low, high), reads in sorted(_rendered_spans(rules).items()):
        if (container, low, high) in recorded:
            continue
        if all((container, (index,)) in slots for index in range(low, high + 1)):
            continue
        open_spans.append((container, low, high, reads))
    return open_spans


def _rendered_spans(rules: dict[str, Any]) -> dict[tuple[str, int, int], int]:
    """Every span the deciphered rules note, and how many rules note each."""
    seen: dict[tuple[str, int, int], int] = {}
    for text in rules.values():
        formula = text if isinstance(text, str) else str(text)
        for span in {
            (m.group(1), int(m.group(2)), int(m.group(3)))
            for m in _SPAN_NOTE.finditer(formula)
        }:
            seen[span] = seen.get(span, 0) + 1
    return seen


def _span_question(spans: list[tuple[str, int, int, int]]) -> list[str]:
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


@dataclass(frozen=True, slots=True)
class ActorPicture:
    """One kind of thing placed on the maps, and how many pictures it has.

    A map file says a thing of this kind stands at a position and never which of
    its pictures it shows, so every instance of a kind is drawn the same. Which
    picture each one is meant to be is the question.
    """

    kind: str
    #: How many of them are placed across every map.
    instances: int
    #: How many maps place at least one.
    maps: int
    #: How many pictures the kind has to choose between.
    pictures: int


def actor_pictures(version: str, archive_root: Path | None = None) -> list[ActorPicture]:
    """Every kind of thing the maps place, with how many pictures it has.

    Reads the build's own packed files, so like :func:`striped_blocks` it comes
    back empty rather than failing when the checkout has no capture of
    ``version`` -- the other questions are unaffected.

    Returns:
        The kinds with more than one picture to choose between, most placed
        first. A kind with exactly one picture is not a question.
    """
    from idleonwikibot.core.extract.locate import parse as parse_bundle
    from idleonwikibot.core.extract.manifest import read_manifest
    from idleonwikibot.core.extract.maps import read_map
    from idleonwikibot.core.extract.mbs_resources import read_catalogue
    from idleonwikibot.core.extract.mbs_types import read_typedefs
    from idleonwikibot.core.extract.pak import Pak
    from idleonwikibot.core.store.archive import Archive, MissingArtefact

    archive = Archive(archive_root) if archive_root else Archive()
    try:
        entry = next(one for one in archive.entries() if one.label == version)
        source = archive.read_bundle(entry.sha256)
        pak = Pak(data=archive.pak_path(entry.sha256).read_bytes(), origin=version)
    except (StopIteration, MissingArtefact, OSError):
        return []
    assets = read_manifest(source)
    if not pak.matches(assets):
        return []
    typedefs = read_typedefs(parse_bundle(source))
    packed = {one.id: one for one in assets}
    table = packed.get("assets/data/resources.mbs")
    if table is None:
        return []
    catalogue = read_catalogue(pak.read(table), typedefs)
    art = catalogue.art()
    placed: Counter[str] = Counter()
    on_maps: dict[str, set[int]] = {}
    for asset in assets:
        stem = PurePosixPath(asset.id).stem
        if not (asset.id.endswith(".mbs") and stem.startswith("scene-")):
            continue
        if not stem.removeprefix("scene-").isdigit():
            continue
        found = read_map(pak.read(asset), typedefs, art)
        for actor in found.actors:
            placed[actor.type_name] += 1
            on_maps.setdefault(actor.type_name, set()).add(found.id)
    pictures = {
        one.name: len(catalogue.sprites[one.sprite_id].animations)
        for one in art.values()
        if one.sprite_id in catalogue.sprites
    }
    return sorted(
        (
            ActorPicture(
                kind=kind,
                instances=count,
                maps=len(on_maps.get(kind, set())),
                pictures=pictures.get(kind, 0),
            )
            for kind, count in placed.items()
            if pictures.get(kind, 0) > 1
        ),
        key=lambda one: -one.instances,
    )


def _actor_picture_question(kinds: list[ActorPicture]) -> list[str]:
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


def render_public(
    containers: dict[str, SaveContainer],
    ragged: list[RaggedIndex],
    columns: list[SectionColumns],
    rows: list[UnnamedRow],
    version: str,
    unwritten: list[tuple[str, str]] | None = None,
    spans: list[tuple[str, int, int, int]] | None = None,
    blocks: list[StripedBlock] | None = None,
    kinds: list[ActorPicture] | None = None,
    unreached: list[UnreachedRow] | None = None,
    curves: list[UnreadCurve] | None = None,
    written: list[WrittenQuestion] | None = None,
) -> str:
    """The document sent to the game's developer.

    Ten derived questions and the hand-written ones, and one rule that
    outranks all of them: the document must be readable
    by someone who has never seen this project. `check_vocabulary` refuses the
    document rather than shipping one full of words only we use, which is why
    this raises rather than warns.

    Raises:
        ValueError: If the finished text uses this project's own vocabulary.
    """
    verdicts = save_verdicts()
    open_containers = {name: c for name, c in containers.items() if name not in verdicts}
    lines = [
        *_public_preamble(version),
        *_save_slot_question(open_containers),
        *_ragged_index_question(ragged),
        *_unnamed_column_question(columns),
        *_unnamed_row_question(rows),
        *_unwritten_key_question(unwritten or []),
        *_span_question(spans or []),
        *_striped_block_question(blocks or []),
        *_actor_picture_question(kinds or []),
        *_unreached_row_question(unreached or []),
        *_unread_curve_question(curves or []),
        *_written_question(written if written is not None else written_questions()),
    ]
    text = "\n".join(lines)
    bad = check_vocabulary(text)
    if bad:
        raise ValueError(
            f"The public question list uses this project's own vocabulary: {bad}"
        )
    return text


@dataclass(frozen=True, slots=True)
class UnreadCurve:
    """A growth function named in a table that nothing here can evaluate.

    The game grows most bonuses along a named function and two arguments, and
    `_customBlock_ArbitraryCode5Inputs` has thirteen branches for them. A name
    outside those thirteen is either a branch somewhere else in the code or a
    word doing a different job entirely, and the two want different answers.
    """

    table: str
    column: int
    #: The function names nothing evaluates, and how many rows carry each.
    names: dict[str, int]
    #: Rows of the same table whose function *is* one of the thirteen.
    read: int

    @property
    def unread(self) -> int:
        return sum(self.names.values())


def _curve_columns() -> dict[str, int]:
    """Which shipped table holds a growth function, and in which column.

    **Derived from the models, never listed here.** Each model already declares
    the column its function comes from -- as one of `held_columns`, or as a
    plain column where the three are still separate -- and each repository
    declares the tables it reads. Writing the pairs out by hand is how a
    question ends up asked about the wrong column, which is what a first
    attempt at this did: it asked about column 3 of `ButtonTasks`, which holds
    a rate, and the function is in column 2.

    A repository reading several tables is addressed by the first, which is the
    one its rows come from in every case here.
    """
    from idleonwikibot.repos.registry import all_repositories

    found: dict[str, int] = {}
    for repository in all_repositories():
        model = repository.model_class()
        held = getattr(model, "held_columns", {}) or {}
        columns = getattr(model, "columns", {}) or {}
        where = held.get("scaling", {}).get("func")
        if where is None:
            named = [
                name
                for name in ("func", "scaling", "function", "family_scaling")
                if name in columns
            ]
            where = columns[named[0]] if named else None
        if where is not None and repository.sections:
            found[repository.sections[0]] = int(where)
    return found


def unread_curves(version: str, root: Path = SECTIONS) -> list[UnreadCurve]:
    """Every table naming a growth function nothing can evaluate.

    Read from the shipped sections, so the question is addressed the way every
    other question here is: a table the game ships and a column of it.

    **A column holding numbers is not asked about**, however its field was
    named here: see the note below on `CardSets`.
    """
    from idleonwikibot.models import formula

    found: list[UnreadCurve] = []
    for table, column in sorted(_curve_columns().items()):
        path = root / version / f"{table}.json"
        if not path.is_file():
            continue
        try:
            rows = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        names: Counter[str] = Counter()
        read = 0
        for row in rows if isinstance(rows, list) else []:
            if not isinstance(row, list) or len(row) <= column:
                continue
            said = str(row[column])
            if formula.is_known(said):
                read += 1
            elif not _is_number(said):
                # **A number is not a function name.** `CardSets` has a column
                # this project called `scaling` that holds 2, 5, 6 and 10 --
                # a count of something, in a field whose name promised a curve.
                # Asking about it would be asking the game's own developer to
                # explain a word this project chose.
                names[said] += 1
        if names:
            found.append(
                UnreadCurve(table=table, column=column, names=dict(names), read=read)
            )
    return found


def _unread_curve_question(curves: list[UnreadCurve]) -> list[str]:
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


def _public_preamble(version: str) -> list[str]:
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


def _save_slot_question(open_containers: dict[str, SaveContainer]) -> list[str]:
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


def _ragged_index_question(ragged: list[RaggedIndex]) -> list[str]:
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


def _unreached_row_question(rows: list[UnreachedRow]) -> list[str]:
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
            preview = _row_preview(entry.row, UNREACHED_PREVIEW_LIMIT)
            lines.append(f"- `[{entry.index}]` w{entry.width}: {preview}")
        lines.append("")
    return lines


def _unnamed_column_question(columns: list[SectionColumns]) -> list[str]:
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


def port_sections(path: Path) -> dict[str, list[str]]:
    """Section -> the outstanding repository names that read it, from the port tracker."""
    found: dict[str, list[str]] = defaultdict(list)
    for line in path.read_text(encoding="utf-8").splitlines():
        match = PORT_ROW.match(line)
        if match:
            found[match.group(3)].append(match.group(1))
    return dict(found)


def striped_blocks(version: str, archive_root: Path | None = None) -> list[StripedBlock]:
    """Every stretch of a save attribute that holds a shipped table's rows again.

    Reads the build's own bundle, which nothing else in this generator does and
    which is why it is the one question here that can come back empty for a
    reason other than being answered: a checkout with no capture of ``version``
    gets no question 7 rather than a failure, and the other six are unaffected.

    A block qualifies where its container is read at the same index as a shipped
    table, the block is exactly that table's row count wide, and at least one
    other block of the container is too. One block the width of the table is a
    size coincidence; two is the container holding those rows twice.

    Returns:
        The blocks nobody has written a name for, first slot first. Measured on
        1.20d this is three, all of them ``TowerInfo``.
    """
    from idleonwikibot.core.store.archive import Archive, MissingArtefact
    from idleonwikibot.core.tools.saves.save_spans import survey

    archive = Archive(archive_root) if archive_root else Archive()
    try:
        entry = next(one for one in archive.entries() if one.label == version)
        source = archive.read_bundle(entry.sha256)
    except (StopIteration, MissingArtefact, OSError):
        return []
    found = survey(source, Version(version, SECTIONS, strict=False))
    return [
        StripedBlock(
            attribute=one.container,
            first=one.first,
            last=one.last,
            table=one.tables[0][0],
            answered=one.named_members,
        )
        for one in found.dossiers
        if one.striped and one.recorded is None and one.tables
    ]


@dataclass(frozen=True, slots=True)
class StripedBlock:
    """A stretch of a save attribute holding one table's rows a second time.

    ``TowerInfo`` holds 93 numbers per account and the game's own loops walk it
    in five stretches, three of them exactly 27 long. The shipped `TowerInfo`
    table has 27 rows and the game reads the two at the same position. So the
    27 numbers starting at 27 are one number per tower -- and which number is
    the question, because nothing in the code says.
    """

    attribute: str
    first: int
    last: int
    table: str
    #: How many of the block's slots already have an answer recorded.
    answered: int


def _striped_block_question(blocks: list[StripedBlock]) -> list[str]:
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


@dataclass(frozen=True, slots=True)
class WrittenQuestion:
    """A question a person wrote down, because no sweep can raise it."""

    about: str
    ask: str
    known: str
    #: Why the sweep cannot ask it. Required, and the reason is the point: an
    #: answerable-by-code question sitting in a hand-written file is one that
    #: stops being re-taken on the day the code could have found it.
    underived: str


def written_questions() -> list[WrittenQuestion]:
    """The questions written by hand, in the order the file lists them.

    Raises:
        ValueError: If an entry is missing any of its four keys. Refused rather
            than skipped: an entry that fails to load silently is a question
            that stops being asked without anybody noticing, which is exactly
            what this file was written to end.
    """
    found = []
    for entry in load("written_questions").get("question", []):
        missing = [
            key for key in ("about", "ask", "known", "underived")
            if not str(entry.get(key, "")).strip()
        ]
        if missing:
            raise ValueError(
                f"written_questions.toml entry {entry.get('about', '?')!r} has "
                f"no {', '.join(missing)}"
            )
        found.append(
            WrittenQuestion(
                about=str(entry["about"]),
                ask=str(entry["ask"]),
                known=" ".join(str(entry["known"]).split()),
                underived=" ".join(str(entry["underived"]).split()),
            )
        )
    return found


def _written_question(written: list[WrittenQuestion]) -> list[str]:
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


def render_internal(
    containers: dict[str, SaveContainer],
    ragged: list[RaggedIndex],
    columns: list[SectionColumns],
    version: str,
) -> str:
    """The same two questions, for us rather than for the game's developer.

    Free to use this project's own vocabulary, and to say which repository each
    answer would unblock -- both of which would be noise in the document that
    goes out, and neither of which is worth losing.
    """
    verdicts = save_verdicts()
    open_containers = {n: c for n, c in containers.items() if n not in verdicts}
    unshipped = {n: c for n, c in open_containers.items() if not c.shipped}
    by_section = port_sections(REPORTS / "still-to-port.md")

    lines = [
        "# Save-slot and ragged-index questions -- internal notes",
        "",
        "What the public question list at `reports/questions-for-the-developer.md`",
        "deliberately leaves out: which outstanding repositories an answer would",
        "affect. Computed from the same pass over the deciphered logic, so the two",
        "documents cannot drift apart. Not for the developer -- this names this",
        "project's own repositories.",
        "",
        f"Build `{version}`. **{len(verdicts)}** save containers already answered "
        f"({', '.join(sorted(f'{n}={v.verdict}' for n, v in verdicts.items())) or 'none'}).",
        "",
        "## Save containers still open",
        "",
    ]
    for name, container in sorted(unshipped.items(), key=lambda kv: -kv[1].sites):
        repos = by_section.get(name)
        note = f" -- read by {', '.join(sorted(repos))}" if repos else ""
        lines.append(
            f"- `{name}`: {container.sites} sites, {len(container.slots)} slots{note}"
        )
    lines += ["", "## Ragged indices still open", ""]
    for entry in sorted(ragged, key=lambda e: (e.section, e.index)):
        repos = list(by_section.get(entry.section, []))
        note = f" -- unblocks {', '.join(sorted(repos))}" if repos else ""
        lines.append(f"- `{entry.section}[{entry.index}]`{note}")
        if entry.row is not None:
            lines.append(f"  - w{entry.width}: `{_row_preview(entry.row)}`")
    lines.extend(_internal_columns(columns))
    return "\n".join(lines)


def _internal_columns(columns: list[SectionColumns]) -> list[str]:
    """Which repository and field each unnamed column is read by.

    The half the public document cannot carry. A repository name is this
    project's word and `check_vocabulary` refuses a document that uses one, so
    the mapping from `x7` back to a column lives here -- computed in the same
    pass, so the two documents cannot come to describe different columns.
    """
    readers = [site for one in columns for column in one.columns for site in column.sites]
    total = sum(len(one.columns) for one in columns)
    lines = [
        "",
        "## Unnamed columns still open",
        "",
        f"**{len(readers)}** placeholder fields across "
        f"**{len({site.repo for site in readers})}** repositories, on "
        f"**{total}** distinct columns of **{len(columns)}** sections. Asked per "
        f"column, because a column two models both read is one question and not "
        f"two.",
        "",
        "The sampled values live here rather than in the public document. The "
        "person that one is written for wrote the tables, so naming a table and "
        "pointing at a position is the whole question; the person reading this "
        "one is trying to work out what the column is, and needs to see it.",
        "",
    ]
    for one in columns:
        lines += [f"### `{one.section}`", ""]
        for column in one.columns:
            who = ", ".join(f"{site.qualified} ({site.repo})" for site in column.sites)
            sample = ", ".join(f"`{value}`" for value in column.sample)
            lines.append(f"- {column.address} -- {who}")
            if sample:
                lines.append(f"  - {sample}")
        lines.append("")
    nested = nested_placeholders()
    if nested:
        count = sum(len(names) for names in nested.values())
        lines += [
            "### Not asked about",
            "",
            f"**{count}** more placeholder fields sit on **{len(nested)}** model(s) "
            f"no repository declares as its own, and none of them is one column of "
            f"a section's rows -- `StampData` unpacks a comma-packed description "
            f"line, and `PostOfficeUpgrade` is one slot of a group that repeats "
            f"three times along its row. Counted here rather than made into a "
            f"question that would have to invent an address:",
            "",
        ]
        for model, names in sorted(nested.items()):
            lines.append(f"- `{model}`: {', '.join(names)}")
        lines.append("")
    return lines


def newest_read() -> str:
    """The newest build this tool can read, for a run that names none.

    **A default that is a build number somebody typed once goes stale in
    silence**: the document says which build it was measured on, so a stale
    default publishes an honest sentence about the wrong patch. The newest
    build with both extracted sections and exported logic is what a run means
    by "now", and it is worked out here rather than written down.

    Build order is not label order -- `1.19` is newer than `2.35`, because the
    game was renumbered -- so the archive's own order decides, and the newest
    entry it holds that is also on disk wins.

    Raises:
        FileNotFoundError: If nothing on disk can be read. Refused rather than
            defaulted, because a guess here names a patch in a document that
            goes to somebody outside this project.
    """
    held = [
        entry.label
        for entry in Archive().in_build_order()
        if (SECTIONS / entry.label).is_dir() and (EXPORTED / entry.label).is_dir()
    ]
    if not held:
        raise FileNotFoundError(
            "No build has both extracted sections and exported logic, so there "
            "is nothing to measure. Name one with --version."
        )
    return held[-1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--version",
        help="The build to measure. Default: the newest one on disk.",
    )
    parser.add_argument(
        "--saves",
        type=Path,
        default=paths.SAVES_ROOT,
        help="Real cloud saves, for the keys nothing in the game writes.",
    )
    args = parser.parse_args()
    if args.version is None:
        args.version = newest_read()
    print(f"measuring build {args.version}")

    rules = load_rules(args.version, EXPORTED)
    containers = save_containers(rules, args.version)
    ragged = ragged_indexes(args.version)
    columns = unnamed_columns(args.version, SECTIONS)
    rows = unnamed_rows(args.version)
    unwritten = unwritten_keys(args.version, args.saves)

    spans = unnamed_spans(rules)
    blocks = striped_blocks(args.version)
    kinds = actor_pictures(args.version)
    unreached = unreached_rows(args.version)
    curves = unread_curves(args.version)

    public = render_public(
        containers,
        ragged,
        columns,
        rows,
        args.version,
        unwritten,
        spans,
        blocks,
        kinds,
        unreached,
        curves,
        written_questions(),
    )
    internal = render_internal(containers, ragged, columns, args.version)

    (REPORTS / "questions-for-the-developer.md").write_text(public, encoding="utf-8")
    (REPORTS / "questions-internal.md").write_text(internal, encoding="utf-8")

    verdicts = save_verdicts()
    unshipped = sum(
        1 for c in containers.values() if not c.shipped and c.name not in verdicts
    )
    print(f"ids with no shipped display name      : {len(rows)}")
    print(f"save containers with a numbered slot : {len(containers)}")
    print(f"  not a shipped section, still open   : {unshipped}")
    print(f"  answered                            : {len(verdicts)}")
    print(f"ragged indices still unidentified     : {len(ragged)}")
    print(f"ragged entries no route reaches       : {len(unreached)}")
    print(f"save keys the game never writes       : {len(unwritten)}")
    print(f"stretches holding a table's rows again : {len(blocks)}")
    print(f"kinds of thing on a map with no picture named : {len(kinds)}")
    fields = sum(len(c.sites) for s in columns for c in s.columns)
    print(
        f"unnamed columns                       : "
        f"{sum(len(s.columns) for s in columns)} in {len(columns)} sections"
    )
    print(f"  read by placeholder fields          : {fields}")
    print("-> reports/questions-for-the-developer.md")
    print("-> reports/questions-internal.md")


if __name__ == "__main__":
    main()

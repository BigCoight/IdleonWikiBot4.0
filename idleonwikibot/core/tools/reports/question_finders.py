"""Every sweep the question list is built from, and what each one finds.

Ten sweeps, each over one thing, each returning a list of records and no text.
They are together because they read the same three trees -- the extracted
sections, the exported logic and ``overrides/`` -- and because none of them
decides anything about the document: what is asked, in what order and in whose
words is :mod:`question_renderers` and :mod:`questions`.

**The four roots are here and are read through their names.** A sweep taking
its own default while the rest of a run reads a fixture is a report about two
builds at once, and it looks like a finished document rather than an error. So
there is one binding of each and every reader goes through it, this module's
callers included.
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.core.save.evidence import describe, newest_save
from idleonwikibot.core.tools.reports.shipped_names import row_id
from idleonwikibot.repos.overrides import (
    load,
    placeholder_names,
    save_indexes,
    save_spans,
)
from idleonwikibot.repos.version import Version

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
#:
#: That is also why :mod:`questions` reads them as `finders.SECTIONS` rather
#: than importing the value: a `from ... import SECTIONS` there would be a
#: second binding, and pointing one of the two at a fixture is the same fault
#: in a shape nothing would catch.
SECTIONS = paths.SECTIONS_ROOT

EXPORTED = paths.EXPORTED_ROOT

#: `save.PixelHelperActor[3]` -- a read of a numbered slot in the player's save.
SAVE_SLOT = re.compile(r"save\.(\w+)\[(\d+)\]")

#: One row of `reports/unknown-indexes.md`'s table -- itself generated text, so
#: reading it back with a pattern is the regex over this project's own output
#: that the coding standard allows.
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

#: Ragged sections whose entries are named somewhere other than
#: `overrides/names/section_indexes/`, and the override file that names them.
#:
#: **`RANDOlist` entry names live in `overrides/tables/randolist.toml`**, keyed by
#: index and carrying a sample of the contents they were assigned to. An entry
#: named there is named, and a question list built from the section-index files
#: alone asks about 31 `RANDOlist` entries that already have an answer. Any
#: finder deciding whether a ragged entry is nameless has to read both.
SECOND_NAME_STORES = {"RANDOlist": "randolist", "RandoListo2": "randolisto2"}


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
    question for anyone else -- the values say what the entry is, and nothing
    has written it down yet.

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


@dataclass
class UnnamedRow:
    """One internal id the game's own definition tables give no display name.

    Grouped by the section the id was read from, never by the repository that
    read it: the public document must be readable by someone who has never seen
    this project, and a table name is the game's own where a repository name is
    this project's.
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

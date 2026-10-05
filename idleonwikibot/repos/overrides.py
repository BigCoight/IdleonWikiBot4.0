"""Hand-maintained data that the game does not supply.

It lives in TOML under ``overrides/``, editable by anyone maintaining the wiki
without touching Python. Kept in a Python class mixed in with real logic instead,
correcting a name means editing code.

**The directory is six folders, and which one a file is in says what kind of
claim it makes.** ``names/`` says *this thing is identified as X*, and every
entry there has to carry the evidence for it; ``layout/`` says only *you would
rather look for these in one place*, which cannot be wrong about the game and so
needs none. ``tables/`` is data the game ships nothing for, ``sprites/`` is which
sheet is which monster, ``archive/`` is what a build is called, and ``wiki/`` is
how the wiki writes something this project already holds -- a claim about the
wiki rather than about the game, and wrong only on a published page.

**``tables/`` against ``wiki/`` is settled by what could contradict the file.**
Both hold something a person wrote down, so "hand-written" does not separate
them; the bundle can contradict a table of cauldron bonuses and nothing in the
game has an opinion about which page a bonus is shown on.

**A file is addressed by its stem, never by its path.** :data:`FOLDER_OF` is the
one place that says where each lives, so moving a file between folders is one
edit rather than fifty, and a stem nobody has declared fails loudly instead of
being looked for in six places and found in none.

Two stems name a *directory* of files rather than one file -- ``save_indexes``
and ``section_indexes``, one file per container or section. The entries read
back as one list, so nothing above this module can tell the difference; what it
buys is that a regeneration touching ``HolesInfo`` cannot rewrite the file
holding ``RANDOlist``.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from enum import StrEnum
from functools import cache, lru_cache
from pathlib import Path
from typing import Any

from idleonwikibot import paths

OVERRIDES_DIR = paths.OVERRIDES_DIR


#: Which folder under ``overrides/`` holds each file, by stem. The only place
#: that says so: a reader passes a stem and never a path, so a file moves
#: between folders here and nowhere else.
#:
#: A stem missing from this map is refused rather than searched for. The folders
#: mean different things -- an entry in ``names/`` needs evidence and one in
#: ``layout/`` does not -- so a file that could be in any of them is a file
#: nobody has decided about.
FOLDER_OF: dict[str, str] = {
    # names/ -- this thing is identified as X, and the identification needs evidence.
    "asset_families": "names",
    "bonus_fields": "names",
    "bonus_topics": "names",
    "code_grants": "names",
    "export_differences": "names",
    "item_routes": "names",
    "logic_ids": "names",
    "logic_inputs": "names",
    "logic_kinds": "names",
    "logic_names": "names",
    "port_map": "names",
    "renamed": "names",
    "repo_identity": "names",
    "royal_statue_names": "names",
    "save_containers": "names",
    "save_indexes": "names",
    "section_indexes": "names",
    # tables/ -- the game ships no data for this, so a person wrote it down.
    "cauldrons": "tables",
    "colosseums": "tables",
    "companion_groups": "tables",
    "custom_sources": "tables",
    "flurbo_keychains": "tables",
    "random_event_loot": "tables",
    "ability_drops": "tables",
    "drop_inserts": "tables",
    "dungeon_traits": "tables",
    "enemy_tables": "tables",
    "gem_shop": "tables",
    "hole_tables": "tables",
    "item_tables": "tables",
    "killroy_room_upgrades": "tables",
    "npc_heads": "tables",
    "post_offices": "tables",
    "randolist": "tables",
    "randolisto2": "tables",
    "sailing_islands": "tables",
    "skill_drops": "tables",
    "enemy_pages": "tables",
    "readouts": "tables",
    "spelunking_amber": "tables",
    "spelunking_chapters": "tables",
    "talent_names": "tables",
    "worlds": "tables",
    "written_questions": "tables",
    # sprites/ -- which sheet is which monster, and how it is cut.
    "sprite_grids": "sprites",
    "sprite_groups": "sprites",
    "sprite_sheets": "sprites",
    # layout/ -- you would rather look for these in one place. No evidence needed.
    "asset_groups": "layout",
    "changelog_pages": "layout",
    "placeholders": "layout",
    "scale_families": "layout",
    # archive/ -- what a build is called.
    "versions": "archive",
    # wiki/ -- how the wiki writes something this project already holds.
    "embargoes": "wiki",
    "event_editions": "wiki",
    "talent_pictures": "wiki",
    "glyphs": "wiki",
    "number_templates": "wiki",
    "wiki_bonus_tabs": "wiki",
    "source_names": "wiki",
    "wiki_pages": "wiki",
    "wiki_prose": "wiki",
}

#: Stems held as a directory of files, one per container or section, rather than
#: as a single file. Both are large enough that a regeneration rewriting the
#: whole thing puts five hand-worked entries at risk.
SPLIT_STEMS = frozenset({"save_indexes", "section_indexes"})

#: A name that has been checked by a person and may be printed in the
#: deciphered logic. Anything else is written down and shown in the report only.
CONFIRMED = "confirmed"

#: A name that has evidence behind it and nobody's word for it yet.
PROPOSED = "proposed"

#: A name a person looked at and turned down. It keeps the name that was
#: rejected, which is the whole point: without it every regeneration re-proposes
#: what was already declined and the review queue only ever grows.
REJECTED = "rejected"

#: Written where a person has established that no route reaches the thing at
#: all. Rare by hand -- the derived table works this out every run -- and
#: accepted here so somebody who has done the looking can say so.
UNREACHABLE = "unreachable"

#: Every verdict an entry may carry. A name is printed in the logic only when it
#: is CONFIRMED, and offered behind `--with-proposals` only when it is PROPOSED:
#: a rejected name reaching a page under a `?` would be the queue growing back.
VERDICTS = (CONFIRMED, PROPOSED, REJECTED, UNREACHABLE)

#: Every route a save-slot name may come from. **Never blended**: a name
#: transcribed from another project is a different kind of claim from one read
#: off the game's own code, and a reader has to be able to tell which they have.
#:
#: Written down once because a route arriving is a decision, not an
#: implementation detail. A source outside this list is refused when the atlas is
#: loaded, which is loud; one quietly accepted would put a claim of an unstated
#: kind into a file people act on.
SOURCES = (
    #: The game's own code puts something named into the slot.
    "write",
    #: Transcribed from a project that reads real cloud saves.
    "idleon-efficiency",
    #: The game reads this slot and a shipped table's row at the same index in
    #: one expression, so the container is indexed by that table's rows.
    "paired index",
    #: The game's author said so. None yet.
    "developer",
)


def path_of(name: str) -> Path:
    """Where the override file or directory with this stem lives.

    Args:
        name: File stem, e.g. ``"placeholders"``.

    Raises:
        KeyError: If the stem is not in :data:`FOLDER_OF`. A new override file
            is declared there, in the folder whose kind of claim it makes; being
            searched for instead would let a file land anywhere and still load.
    """
    folder = FOLDER_OF[name]
    if name in SPLIT_STEMS:
        return OVERRIDES_DIR / folder / name
    return OVERRIDES_DIR / folder / f"{name}.toml"


@cache
def load(name: str) -> dict[str, Any]:
    """Read one override file, or one directory of them as if it were a file.

    A split stem's files are read in sorted order and their lists joined, so a
    caller sees the same single list it saw when they were one file. Keys that
    are not lists are taken from whichever file holds them, and two files
    holding the same non-list key is an error rather than a precedence rule --
    nothing in these directories is shaped that way, and inventing a winner
    would hide the day one is.

    Args:
        name: File stem under ``overrides/``, e.g. ``"placeholders"``.

    Raises:
        FileNotFoundError: If the file or directory is absent. These are part of
            the source tree, so a missing one is a broken checkout rather than a
            soft condition to work around.
        KeyError: If the stem is not declared in :data:`FOLDER_OF`.
        ValueError: If two files of a split stem hold the same non-list key.
    """
    path = path_of(name)
    if name in SPLIT_STEMS:
        return _load_directory(name, path)
    if not path.is_file():
        raise FileNotFoundError(f"No override file at {path}")
    with path.open("rb") as handle:
        data: dict[str, Any] = tomllib.load(handle)
    return data


def _load_directory(name: str, path: Path) -> dict[str, Any]:
    """Every ``.toml`` in one split stem's directory, joined into one mapping."""
    if not path.is_dir():
        raise FileNotFoundError(f"No override directory at {path}")
    joined: dict[str, Any] = {}
    seen: dict[str, Path] = {}
    for part in sorted(path.glob("*.toml")):
        with part.open("rb") as handle:
            data = tomllib.load(handle)
        for key, value in data.items():
            if isinstance(value, list):
                joined.setdefault(key, []).extend(value)
                continue
            if key in seen:
                raise ValueError(
                    f"{name}: `{key}` is given in both {seen[key].name} and "
                    f"{part.name}, and neither wins"
                )
            seen[key] = part
            joined[key] = value
    return joined


@lru_cache(maxsize=1)
def placeholder_names() -> frozenset[str]:
    """Names marking a row as padding rather than content."""
    names = load("placeholders").get("names", [])
    return frozenset(str(name).strip().lower() for name in names)


@lru_cache(maxsize=1)
def unpublished_repositories() -> frozenset[str]:
    """Repositories that get no changelog page, by class name.

    Not a claim that the repository is redundant -- it is exported like any
    other. It says only that everything it holds already reaches a reader
    through another repository's page, so a second page would say the same
    change happened twice.
    """
    excluded = load("changelog_pages").get("excluded", [])
    return frozenset(str(name) for name in excluded)


@lru_cache(maxsize=1)
def shared_index_names() -> frozenset[tuple[str, str]]:
    """``(section, name)`` for every label that claims more than one slot.

    A ragged-section label is worked out from where the game reads the entry,
    so the name it carries is really *the rule that reads this slot*. That is
    good evidence when one rule reads one slot. When one rule reads five --
    `WeeklyBoss.TaskQTY` reads `MapDetails` at 1, 53, 116, 158 and 205 -- the
    label lands on all five, reads as a name for each, and identifies none of
    them. 23 names in the corpus are in that position.

    Written once and read by both the page and the report, because a label the
    page prints and the report calls unknown is worse than either alone.
    """
    claimed: dict[tuple[str, str], int] = {}
    for entry in section_index_names():
        key = (entry.section, entry.name)
        claimed[key] = claimed.get(key, 0) + 1
    return frozenset(key for key, count in claimed.items() if count > 1)


@lru_cache(maxsize=1)
def shared_identities() -> dict[frozenset[str], tuple[str, str]]:
    """Repository pairs whose shared positional key is one subject, by pair.

    Two repositories keyed ``0..N`` share every key the moment they are the same
    length, so the overlap report treats a positional key as evidence of nothing.
    This is the short list of pairs somebody has shown to be more than that,
    each with the subject the index stands for and the evidence for it.

    Keyed by an unordered pair, because which of the two is written first says
    nothing and a caller should not have to guess the order.

    Raises:
        ValueError: If an entry does not name exactly two repositories, or
            states no subject or no evidence. An entry that claims an identity
            without saying what identity is the confident wrong answer this file
            exists to keep out.
    """
    found: dict[frozenset[str], tuple[str, str]] = {}
    for entry in load("repo_identity").get("identity", []):
        names = [str(one) for one in entry.get("repositories", [])]
        subject = str(entry.get("subject", "")).strip()
        evidence = str(entry.get("evidence", "")).strip()
        if len(names) != 2 or not subject or not evidence:
            raise ValueError(
                f"repo_identity: {names or '<no repositories>'} needs exactly two "
                f"repositories, a subject and its evidence"
            )
        found[frozenset(names)] = (subject, evidence)
    return found


@dataclass(frozen=True, slots=True)
class SectionIndex:
    """What one entry of a ragged shipped section holds.

    A section with rows of differing widths has no header, so `HolesInfo[42]`
    is a bare number. What names it is the game reading the same entry
    somewhere that carries a name.
    """

    section: str
    index: int
    name: str
    #: `rule` -- a named rule inside a dispatching function reads it, which is
    #: the game's own word for the slot. `function` -- only the enclosing
    #: function does, which says which system it belongs to. `content` -- the
    #: entry names itself, and a `note` says how. `developer` -- the game's
    #: author said so in `docs/developer-notes.md`, which outranks the other
    #: three and is the only one that can correct them: the rule that reads
    #: `Research[32]` calls it `UpgCost`, and it is the order of the sushi
    #: upgrades.
    evidence: str
    #: `confirmed` by default: writing an entry down at all is a person's act.
    #: A `rejected` one keeps the name that was turned down so nothing proposes
    #: it again, and does not bind.
    verdict: str = CONFIRMED
    note: str = ""

    @property
    def is_confirmed(self) -> bool:
        return self.verdict == CONFIRMED


@lru_cache(maxsize=1)
def section_index_names() -> tuple[SectionIndex, ...]:
    """Every recorded ragged-section name that still binds, in file order.

    A `rejected` entry is dropped here rather than filtered by every caller:
    the annotator, the question list and the review queue all ask this one
    question, and a name that binds in one of them and not the others is the
    kind of disagreement nobody notices.

    Raises:
        ValueError: If an entry carries an unknown verdict.
    """
    found: list[SectionIndex] = []
    for entry in load("section_indexes").get("entry", []):
        recorded = SectionIndex(
            section=str(entry["section"]),
            index=int(entry["index"]),
            name=str(entry["name"]),
            evidence=str(entry.get("evidence", "")),
            verdict=str(entry.get("verdict", CONFIRMED)),
            note=str(entry.get("note", "")),
        )
        if recorded.verdict not in VERDICTS:
            raise ValueError(
                f"{recorded.section}[{recorded.index}] has verdict "
                f"{recorded.verdict!r}, not one of {'/'.join(VERDICTS)}."
            )
        if recorded.is_confirmed:
            found.append(recorded)
    return tuple(found)


@dataclass(frozen=True, slots=True)
class FamilyBinding:
    """Which table an asset family's trailing number counts through.

    ``SumUpgIc7.png`` is the eighth summoning upgrade's icon, so the family
    ``SumUpgIc`` binds to ``SummoningUpgradeRepo`` at offset 0. Every binding
    carries the evidence it rests on, because the alternative -- a plausible
    guess indistinguishable from a checked fact -- is how wrong names reach the
    wiki.
    """

    prefix: str
    repo: str
    #: Index of the first member. ``Statue1`` is the first statue, so offset 1.
    offset: int
    #: Why this binding is believed: ``code``, ``count``, ``wiki``.
    evidence: str
    #: How to turn the index into the repository's own key, when position is not
    #: the right way in. ``2CardsA7.png`` is the card keyed ``A7``, so the card
    #: families bind with ``key = "A{index}"``. Empty means index by position.
    key: str = ""
    #: `confirmed` by default: writing a binding down is a person's act. A
    #: `rejected` one keeps the repository that was turned down, so the next
    #: round does not offer the same binding again, and it does not name a
    #: single picture.
    verdict: str = CONFIRMED
    note: str = ""
    #: How sure the route that proposed this binding was, on `naming.verdicts`'
    #: scale. ``0.0`` on an entry a person typed, for the reason
    #: :class:`SaveIndex` gives.
    confidence: float = 0.0

    @property
    def is_confirmed(self) -> bool:
        return self.verdict == CONFIRMED


@lru_cache(maxsize=1)
def asset_families() -> dict[str, FamilyBinding]:
    """Asset-family bindings, keyed by prefix.

    Raises:
        ValueError: If a binding is missing a field or names a duplicate prefix.
            A half-written binding would name assets after the wrong rows.
    """
    bindings: dict[str, FamilyBinding] = {}
    for entry in load("asset_families").get("family", []):
        try:
            binding = FamilyBinding(
                prefix=str(entry["prefix"]),
                repo=str(entry["repo"]),
                offset=int(entry.get("offset", 0)),
                key=str(entry.get("key", "")),
                evidence=str(entry["evidence"]),
                verdict=str(entry.get("verdict", CONFIRMED)),
                note=str(entry.get("note", "")),
                confidence=float(entry.get("confidence", 0.0)),
            )
        except KeyError as missing:
            raise ValueError(
                f"An asset family binding has no {missing} field: {entry}"
            ) from None
        if binding.verdict not in VERDICTS:
            raise ValueError(
                f"The {binding.prefix!r} binding has verdict "
                f"{binding.verdict!r}, not one of {'/'.join(VERDICTS)}."
            )
        if binding.prefix in bindings:
            raise ValueError(f"Two bindings for the asset family {binding.prefix!r}.")
        bindings[binding.prefix] = binding
    return bindings


@lru_cache(maxsize=1)
def bound_asset_families() -> dict[str, FamilyBinding]:
    """The bindings that actually name pictures -- the confirmed ones.

    `asset_families` is every entry in the file, rejections included, because
    the review queue needs to see what was turned down. Anything that *names*
    a picture reads this instead.
    """
    return {
        prefix: binding
        for prefix, binding in asset_families().items()
        if binding.is_confirmed
    }


@lru_cache(maxsize=1)
def asset_groups() -> dict[str, str]:
    """Family prefix (or ``prefix*``) to the folder it belongs in.

    The automatic clustering in `export.image_groups` handles most families; this
    is for the ones it cannot reach. `CardsA` and `2CardsA` are the same kind of
    picture and nothing in either name says so, so no rule that groups them would
    avoid grouping everything else that starts with a digit.

    Raises:
        ValueError: If an entry is missing a field, or two rules name the same
            pattern. Two rules for one family means the folder a picture lands in
            depends on file order, which is the kind of answer that is right
            until somebody re-saves the file.
    """
    groups: dict[str, str] = {}
    for entry in load("asset_groups").get("group", []):
        try:
            name, families = str(entry["name"]), entry["families"]
        except KeyError as missing:
            raise ValueError(f"An asset group has no {missing} field: {entry}") from None
        for pattern in families:
            if str(pattern) in groups:
                raise ValueError(
                    f"Two asset groups claim {pattern!r}: "
                    f"{groups[str(pattern)]!r} and {name!r}."
                )
            groups[str(pattern)] = name
    return groups


@lru_cache(maxsize=1)
def scale_families() -> frozenset[str]:
    """Family prefixes that are the game's smaller copy of art it already ships.

    2,244 files say so in their own name by ending ``_x1``. These do not: the
    developer spelled the same idea differently, so ``CardsA0.png`` is the 1x
    copy of ``2CardsA0.png`` and nothing in either filename says so. The whole
    ``Cards*`` half is that: a naming the game is simply inconsistent about.

    Listed as exact prefixes rather than a pattern. A wildcard over ``Cards``
    would take ``CardsBorder`` and ``CardsBlank`` with it, and pictures missing
    from the export look exactly like pictures the game does not ship.

    Raises:
        ValueError: If an entry has no prefix. A half-written entry would drop
            nothing and read as though it had.
    """
    prefixes: set[str] = set()
    for entry in load("scale_families").get("family", []):
        prefix = str(entry.get("prefix", ""))
        if not prefix:
            raise ValueError(f"A scale-family entry has no prefix: {entry}")
        prefixes.add(prefix)
    return frozenset(prefixes)


@lru_cache(maxsize=1)
def sprite_groups() -> dict[str, str]:
    """Monster key (or ``key*``) to the folder its animations belong in.

    112 of 219 sprite sheets get their folder from the map table, which says
    which world a monster is fought in. This is for the rest, and it **wins over
    the world** where both apply -- the same order `asset_groups` uses against
    the automatic clustering, and for the same reason: the entries worth writing
    are the ones the automatic answer gets wrong.

    Needs no evidence, because a grouping cannot be wrong about the game, only
    about what is useful. And it has to be hand-written --
    `CompanionRepo` lists 73 ordinary monsters that happen to be available as
    companions, so keying on it would file every rift monster under Companion.

    Raises:
        ValueError: If an entry is missing a field, or two groups claim one
            pattern. Two claims on one monster means the folder depends on file
            order, which is right until somebody re-saves the file.
    """
    groups: dict[str, str] = {}
    for entry in load("sprite_groups").get("group", []):
        try:
            name, monsters = str(entry["name"]), entry["monsters"]
        except KeyError as missing:
            raise ValueError(f"A sprite group has no {missing} field: {entry}") from None
        for pattern in monsters:
            if str(pattern) in groups:
                raise ValueError(
                    f"Two sprite groups claim {pattern!r}: "
                    f"{groups[str(pattern)]!r} and {name!r}."
                )
            groups[str(pattern)] = name
    return groups


#: A grid of ``0x0`` is a **stub**: an entry written out for a sheet somebody
#: still has to look at, so filling it in is typing two numbers rather than
#: composing an entry. Zero columns is not a grid anyone could mean, which is
#: what makes it safe to spell "not yet" with.
BLANK = (0, 0)


def _grid_entries() -> list[tuple[tuple[str, str], int, int]]:
    """Every ``[[grid]]`` in the file, stubs included, checked as it is read.

    Keyed by ``(monster, sheet)``, where ``sheet`` is the optional file stem and
    ``""`` means "whichever sheet this monster has". **A monster can have more
    than one** -- `ghost` ships two on 1.20a, and the filenames already handle
    that -- so an entry without a stem covers a monster with one
    sheet and would be ambiguous for a monster with two.

    Raises:
        ValueError: If an entry is missing a field, names one sheet twice, or
            gives a dimension that is neither a real one nor half of
            :data:`BLANK`. A half-filled stub -- five columns and no rows -- is
            refused rather than guessed at: it is somebody interrupted, and the
            grid it would produce is not one they chose.
    """
    found: list[tuple[tuple[str, str], int, int]] = []
    seen: set[tuple[str, str]] = set()
    for entry in load("sprite_grids").get("grid", []):
        try:
            monster = str(entry["monster"])
            columns, rows = int(entry["columns"]), int(entry["rows"])
        except KeyError as missing:
            raise ValueError(f"A sprite grid has no {missing} field: {entry}") from None
        sheet = str(entry.get("sheet", ""))
        if (columns, rows) != BLANK and (columns < 1 or rows < 1):
            raise ValueError(
                f"The sprite grid for {monster!r} is {columns}x{rows}, which is "
                f"neither a grid nor the {BLANK[0]}x{BLANK[1]} that means "
                f"nobody has looked yet."
            )
        if (monster, sheet) in seen:
            where = f" on {sheet!r}" if sheet else ""
            raise ValueError(
                f"Two sprite grids for {monster!r}{where}. Where a monster has "
                f"more than one sheet, give each entry a `sheet` as well."
            )
        seen.add((monster, sheet))
        found.append(((monster, sheet), columns, rows))
    return found


@lru_cache(maxsize=1)
def sprite_grids() -> dict[tuple[str, str], tuple[int, int]]:
    """``(monster, sheet)`` -> the ``(columns, rows)`` that sheet is cut on.

    The one thing about the sprite sheets the game does not ship. Detection
    handles 210 of 231 and is right on all twenty grids worked out by hand;
    this is for the rest, and it **wins wherever it is written** rather
    than filling gaps -- a file that could only fill gaps could never correct a
    wrong answer.

    Stubs are left out, because a grid nobody has filled in is not an answer.
    :func:`unfilled_grids` is what counts them.

    Raises:
        ValueError: Through :func:`_grid_entries`.
    """
    return {
        key: (columns, rows)
        for key, columns, rows in _grid_entries()
        if (columns, rows) != BLANK
    }


@lru_cache(maxsize=1)
def unfilled_grids() -> tuple[str, ...]:
    """The monsters whose grid is written out but not yet filled in.

    Counted in the sprite report, so a file of stubs reads as a worklist with a
    number on it rather than as a file that does nothing.
    """
    return tuple(
        key[1] or key[0]
        for key, columns, rows in _grid_entries()
        if (columns, rows) == BLANK
    )


@lru_cache(maxsize=1)
def sprite_sheets() -> dict[str, str]:
    """Monster registration key -> the sheet it is drawn on, ``sprite-2-246``.

    **The game says it, so the file is empty.** Every animation in
    ``resources.mbs`` carries its own id and the id is the number in the shipped
    filename, which `extract.mbs_resources` reads. Nothing is counted, so
    nothing can lose count, and there is no pairing left for a person to work
    out. The route survives for a build that breaks that rule.

    **An entry always wins**, the same rule as `sprite_grids` beside it. The
    entries worth writing are the ones the derived answer gets wrong, and a file
    that could only fill gaps could never correct anything.

    Raises:
        ValueError: If an entry is missing a field, names a monster twice, or
            claims a sheet another entry has already claimed. Two monsters on
            one sheet is the shape of the bug this file exists to undo, so it is
            refused here rather than found later in a wrong picture.
    """
    sheets: dict[str, str] = {}
    claimed: dict[str, str] = {}
    for entry in load("sprite_sheets").get("sheet", []):
        try:
            monster, sheet = str(entry["monster"]), str(entry["sheet"])
        except KeyError as missing:
            raise ValueError(
                f"A sprite sheet binding has no {missing} field: {entry}"
            ) from None
        if monster in sheets:
            raise ValueError(f"Two sheets for {monster!r}.")
        if sheet in claimed:
            raise ValueError(
                f"{claimed[sheet]!r} and {monster!r} both claim {sheet!r}. One "
                f"monster would be drawn as the other, which is the mistake "
                f"this file was written to undo."
            )
        sheets[monster] = sheet
        claimed[sheet] = monster
    return sheets


class RouteVerdict(StrEnum):
    """What a repository's item ids are saying about the item."""

    #: The row hands the item to a player.
    Source = "Source"
    #: The row spends the item.
    Use = "Use"
    #: Both, in different fields -- a recipe makes one item and eats five.
    SourceAndUse = "SourceAndUse"
    #: The row refers to the item for some other reason: it has a picture, a
    #: slab position, a set, or a name that happens to spell an item id.
    Mention = "Mention"

    @property
    def sources(self) -> bool:
        """Whether a repository with this verdict may contribute a source."""
        return self in (RouteVerdict.Source, RouteVerdict.SourceAndUse)

    @property
    def uses(self) -> bool:
        """Whether a repository with this verdict may contribute a use."""
        return self in (RouteVerdict.Use, RouteVerdict.SourceAndUse)


@dataclass(frozen=True, slots=True)
class ItemRoute:
    """What one repository's item ids mean, and which field carries them."""

    repository: str
    verdict: RouteVerdict
    #: The field or fields the item id is read from, so a reason can be checked
    #: against a row rather than argued about.
    fields: str
    #: Items the sweep counted when the entry was written.
    sample: int
    reason: str


@lru_cache(maxsize=1)
def item_routes() -> dict[str, ItemRoute]:
    """What each repository's item ids mean, keyed by repository class name.

    `ItemSourceRepo` may only take a route from a repository whose verdict
    ``sources``, and `ItemUsageRepo` only from one whose verdict ``uses``. A
    repository that references an item and is absent from this map is
    unclassified, and the report refuses it rather than treating it as harmless
    -- **a reference is not a source**, and the commonest way to get that wrong
    is to sweep every repository for item ids and believe the total.

    Raises:
        ValueError: If an entry is missing a field, or names a verdict that is
            not one of the four. A half-written entry would let a repository
            through the guard without anyone having decided about it.
    """
    routes: dict[str, ItemRoute] = {}
    for entry in load("item_routes").get("route", []):
        try:
            verdict = RouteVerdict(str(entry["verdict"]))
        except KeyError:
            raise ValueError(f"An item-route entry has no verdict: {entry}") from None
        except ValueError:
            raise ValueError(
                f"{entry.get('repository')!r} has verdict {entry['verdict']!r}, "
                f"which is not one of {', '.join(one.value for one in RouteVerdict)}"
            ) from None
        try:
            route = ItemRoute(
                repository=str(entry["repository"]),
                verdict=verdict,
                fields=str(entry["fields"]),
                sample=int(entry["sample"]),
                reason=str(entry["reason"]),
            )
        except KeyError as missing:
            raise ValueError(
                f"An item-route entry has no {missing} field: {entry}"
            ) from None
        if not route.reason.strip():
            raise ValueError(f"{route.repository!r} states no reason for its verdict")
        routes[route.repository] = route
    return routes


@dataclass(frozen=True, slots=True)
class SaveVerdict:
    """Whether a `save.<container>` attribute is real save state or a cache.

    Recorded by hand once the developer has said so
    (`reports/questions-for-the-developer.md`), so the generated question list
    never asks about the same container twice.
    """

    name: str
    #: `save` -- the player's own persisted state. `cache` -- a scratch value
    #: the developer recomputes rather than saves, as `DNSM` is.
    verdict: str
    evidence: str


@lru_cache(maxsize=1)
def save_verdicts() -> dict[str, SaveVerdict]:
    """Confirmed `save.<container>` verdicts, keyed by container name.

    Raises:
        ValueError: If an entry is missing a field. A half-recorded verdict
            would silently drop a container from the question list without
            anyone having actually answered for it.
    """
    verdicts: dict[str, SaveVerdict] = {}
    for entry in load("save_containers").get("container", []):
        try:
            verdict = SaveVerdict(
                name=str(entry["name"]),
                verdict=str(entry["verdict"]),
                evidence=str(entry["evidence"]),
            )
        except KeyError as missing:
            raise ValueError(
                f"A save-container verdict has no {missing} field: {entry}"
            ) from None
        if verdict.verdict not in ("save", "cache"):
            raise ValueError(
                f"{verdict.name!r} has verdict {verdict.verdict!r}, not save/cache."
            )
        verdicts[verdict.name] = verdict
    return verdicts


@dataclass(frozen=True, slots=True)
class SaveIndex:
    """What one numbered slot, or one run of them, of a `save.<attribute>` holds.

    The player's save is not a shipped table, so nothing in the extracted data
    can say what slot 369 of `OptionsListAccount` is for. These are worked out
    from what the game writes there and from a second project that reads real
    saves, and every one names which.

    **A span's name and its members' names are different claims.** "Exotic
    Market levels" says what `FarmUpg[20..99]` is as a group and says nothing
    about what slot 44 holds; naming slot 44 says nothing about the group. So a
    span is one entry here rather than eighty, and it neither implies nor is
    implied by an entry for any slot inside it.
    """

    container: str
    #: The literal slot numbers, outermost first. ``(369,)`` is
    #: ``save.OptionsListAccount[369]``; ``(11, 37)`` is ``save.Holes[11][37]``.
    #: A path rather than one number because the save is not flat: 1,051 of the
    #: corpus's reads go two brackets deep, 35 go three and 7 go four, and a
    #: single number can write none of them down.
    #:
    #: For a span this is the first slot alone -- ``(20,)`` for
    #: ``FarmUpg[20..99]`` -- and :attr:`last` carries the other end.
    path: tuple[int, ...]
    name: str
    #: `confirmed` -- checked by a person, and printed in the logic.
    #: `proposed` -- has evidence, has nobody's word for it, and stays out.
    verdict: str
    #: `write`, `idleon-efficiency`, or `developer`. Never blended: a name taken
    #: from another project is a different kind of claim from one read off the
    #: game's own code, and a reader has to be able to tell which they have.
    source: str
    evidence: str
    #: The *other* route, where it independently reached this same slot. The
    #: name still comes from :attr:`source` alone; this says who else got here.
    #: Two routes agreeing is the strongest evidence this atlas has, so it is
    #: written down rather than recomputed on every report run and discarded.
    corroborated_by: str = ""
    #: What that other route found, in its own words, so a reader can weigh it.
    write_evidence: str = ""
    #: True when the corroborating route's evidence shares no word with
    #: :attr:`name`. Deliberately a weak test: most of what it raises is
    #: compatible, because the container a value came from is
    #: often the *system* a slot belongs to rather than the slot's own meaning.
    #: It is a prompt to look, never a contradiction, and neither side of one is
    #: quietly preferred.
    unmatched: bool = False
    #: How sure the route that produced the name was, on the scale
    #: `naming.verdicts` defines and derives. Written down beside a proposal
    #: rather than recomputed, because a proposal is reviewed months after the
    #: run that made it and "how sure was this" is half of what a reviewer is
    #: weighing. ``0.0`` on an entry a person typed: a hand-written name has a
    #: person behind it and no band, and giving it one would invent a number.
    confidence: float = 0.0
    #: The last slot of a span, where this entry names a run rather than one
    #: slot. ``FarmUpg`` with ``path = (20,)`` and ``last = 99`` is
    #: ``save.FarmUpg[20..99]``. ``None`` is a single slot, which is all but a
    #: handful of entries.
    #:
    #: A span is only ever one bracket deep. The renderer writes one onto a loop
    #: header, and a loop walks a range of one dimension; there is no read in the
    #: corpus that walks a range of rows and a range of columns at once, so a
    #: shape for it would be a guess about a thing that does not exist.
    last: int | None = None

    @property
    def is_confirmed(self) -> bool:
        return self.verdict == CONFIRMED

    @property
    def is_span(self) -> bool:
        return self.last is not None

    @property
    def slot(self) -> str:
        """``Holes[11][37]`` or ``FarmUpg[20..99]``, as the deciphered logic writes it."""
        if self.last is not None:
            return f"{self.container}[{self.path[0]}..{self.last}]"
        return self.container + "".join(f"[{index}]" for index in self.path)


def _slot_path(entry: dict[str, Any]) -> tuple[tuple[int, ...], int | None]:
    """Which slots an entry names, and where a span ends, written any of three ways.

    ``index = 11``, ``path = [11]`` and ``span = [11, 14]`` are the three
    spellings. The first two mean the same thing and are both kept: the flat
    case is the overwhelming majority and is shorter to hand-write, and 135
    entries are written that way. The third names a run of slots as one
    subject.

    Giving more than one is refused rather than resolved -- an entry that says
    two things about which slots it names is a mistake to be shown, not a
    precedence rule to invent.

    Returns:
        The path, and the span's last slot or ``None`` for a single slot.

    Raises:
        ValueError: If more than one spelling is given, or a span is not two
            ascending numbers. A span written backwards names no slots at all
            and would silently record nothing.
        KeyError: If none of the three is given.
    """
    given = [key for key in ("index", "path", "span") if key in entry]
    if len(given) > 1:
        raise ValueError(
            f"A save-index entry gives {' and '.join(given)}: {entry}. "
            "One of the three -- `index = 11` is `path = [11]`, and "
            "`span = [11, 14]` is the four slots 11 to 14."
        )
    if not given:
        raise KeyError("path")
    if "index" in entry:
        return (int(entry["index"]),), None
    if "span" in entry:
        edges = entry["span"]
        if not isinstance(edges, list) or len(edges) != 2:
            raise ValueError(
                f"A save-index entry's span is not a first and a last: {entry}."
            )
        first, last = int(edges[0]), int(edges[1])
        if last <= first:
            raise ValueError(
                f"A save-index entry's span ends at or before it starts: {entry}. "
                f"`span = [{first}, {last}]` names no slots."
            )
        return (first,), last
    steps = entry["path"]
    if not isinstance(steps, list) or not steps:
        raise ValueError(f"A save-index entry's path is not a list of numbers: {entry}")
    return tuple(int(step) for step in steps), None


@lru_cache(maxsize=1)
def _recorded_save_entries() -> tuple[SaveIndex, ...]:
    """Every entry in ``names/save_indexes/``, slots and spans alike, in file order.

    Read once and split into the two views below. They are separate because the
    claims are: a slot entry says what one numbered slot holds, a span entry
    says what a run of them is as a group, and neither implies the other.
    Handing both to a caller that wanted one would put a span's name on the
    slot at its first index, which names that slot after a group of eighty.

    Raises:
        ValueError: If an entry is missing a field or carries an unknown
            verdict. A half-recorded name is worse than none: it would either
            reach the logic without anybody having agreed to it, or sit in the
            file looking answered while naming nothing.
    """
    found: list[SaveIndex] = []
    for entry in load("save_indexes").get("entry", []):
        try:
            path, last = _slot_path(entry)
            recorded = SaveIndex(
                container=str(entry["container"]),
                path=path,
                name=str(entry["name"]),
                verdict=str(entry["verdict"]),
                source=str(entry["source"]),
                evidence=str(entry["evidence"]),
                corroborated_by=str(entry.get("corroborated_by", "")),
                write_evidence=str(entry.get("write_evidence", "")),
                unmatched=bool(entry.get("unmatched", False)),
                confidence=float(entry.get("confidence", 0.0)),
                last=last,
            )
        except KeyError as missing:
            raise ValueError(
                f"A save-index entry has no {missing} field: {entry}"
            ) from None
        if recorded.verdict not in VERDICTS:
            raise ValueError(
                f"{recorded.slot} has verdict {recorded.verdict!r}, "
                f"not one of {'/'.join(VERDICTS)}."
            )
        if recorded.source not in SOURCES:
            raise ValueError(
                f"{recorded.slot} says its name came from {recorded.source!r}, "
                f"which is not one of {'/'.join(SOURCES)}. A route arriving is a "
                "decision: add it to `SOURCES` with what it claims, so a reader "
                "meeting the word knows what kind of claim they have."
            )
        found.append(recorded)
    return tuple(found)


@lru_cache(maxsize=1)
def save_indexes() -> dict[tuple[str, tuple[int, ...]], SaveIndex]:
    """Every recorded name for a *single* save slot, keyed by container and path.

    Spans are not here. ``FarmUpg[20..99]`` named "Exotic Market levels" says
    nothing about what slot 44 holds, so returning it under the key ``("FarmUpg",
    (20,))`` would print a group's name on one slot of it.
    """
    return {
        (entry.container, entry.path): entry
        for entry in _recorded_save_entries()
        if not entry.is_span
    }


@lru_cache(maxsize=1)
def save_spans() -> dict[tuple[str, int, int], SaveIndex]:
    """Every recorded name for a *run* of save slots, keyed by container and ends.

    A span exists because a loop walks it: the deciphered logic writes
    ``# walks save.FarmUpg[20..99]`` onto the loop's header, and the group of
    eighty is the subject a name can be attached to. The members are reached
    only in bulk, which is why no naming route that keys on a slot being read
    individually ever reaches one.
    """
    return {
        (entry.container, entry.path[0], entry.last): entry
        for entry in _recorded_save_entries()
        if entry.last is not None
    }


@dataclass(frozen=True, slots=True)
class LogicInput:
    """What one input of one logic rule is for.

    A name belongs to one rule. `t` is the atom in ``AtomCollider.AtomBonuses``
    and something else in the next branch, so a global binding would be wrong
    hundreds of times over -- which is why the key carries the rule.
    """

    #: ``Function.Branch``, as the deciphered pages name it.
    rule: str
    #: The minified parameter, e.g. ``t``.
    input: str
    name: str
    #: `confirmed` -- checked by a person, and printed unmarked.
    #: `proposed` -- has evidence, has nobody's word for it, and is printed
    #: only under ``--with-proposals``, marked.
    verdict: str
    evidence: str
    #: How sure the route that produced the name was, on `naming.verdicts`'
    #: scale. ``0.0`` on an entry a person typed, for the reason
    #: :class:`SaveIndex` gives: a hand-written name has a person behind it and
    #: no band.
    confidence: float = 0.0

    @property
    def is_confirmed(self) -> bool:
        return self.verdict == CONFIRMED


@lru_cache(maxsize=1)
def logic_inputs() -> dict[tuple[str, str], LogicInput]:
    """Every recorded input name, keyed by rule and minified parameter.

    Raises:
        ValueError: If an entry is missing a field or carries an unknown
            verdict. Same reasoning as :func:`save_indexes`: a half-recorded
            name would either reach the logic with nobody having agreed to it,
            or sit in the file looking answered while naming nothing.
    """
    found: dict[tuple[str, str], LogicInput] = {}
    for entry in load("logic_inputs").get("input", []):
        try:
            recorded = LogicInput(
                rule=str(entry["rule"]),
                input=str(entry["input"]),
                name=str(entry["name"]),
                verdict=str(entry["verdict"]),
                evidence=str(entry["evidence"]),
                confidence=float(entry.get("confidence", 0.0)),
            )
        except KeyError as missing:
            raise ValueError(
                f"A logic-input entry has no {missing} field: {entry}"
            ) from None
        if recorded.verdict not in VERDICTS:
            raise ValueError(
                f"{recorded.rule} input {recorded.input!r} has verdict "
                f"{recorded.verdict!r}, not one of {'/'.join(VERDICTS)}."
            )
        found[(recorded.rule, recorded.input)] = recorded
    return found


def is_placeholder(key: str) -> bool:
    """Whether a key names a placeholder row.

    Placeholders stay in the ordered export -- the game indexes into these arrays,
    so positions matter -- but are kept out of the keyed export, where they are
    noise and where several rows named "FILLER" would collide.
    """
    return key.strip().lower() in placeholder_names()


@lru_cache(maxsize=1)
def skill_names() -> frozenset[str]:
    """Skills an item's power column can belong to.

    A set rather than a list: the only question ever asked of it is whether the
    last word of an item's internal name is one of these.
    """
    return frozenset(str(name) for name in load("item_tables")["skills"])


@lru_cache(maxsize=1)
def tool_skills() -> dict[str, str]:
    """Item type -> the skill that type's power belongs to."""
    return {str(k): str(v) for k, v in load("item_tables")["tool_skills"].items()}


@lru_cache(maxsize=1)
def pouches() -> dict[str, tuple[str, ...]]:
    """Carry-bag class -> the item categories that bag holds."""
    return {
        str(k): tuple(str(v) for v in values)
        for k, values in load("item_tables")["pouches"].items()
    }


@lru_cache(maxsize=1)
def stamp_books() -> tuple[str, ...]:
    """The three stamp books, in the order ``StampDescriptions`` lists them."""
    return tuple(str(name) for name in load("item_tables")["stamps"])


@lru_cache(maxsize=1)
def card_sets() -> tuple[str, ...]:
    """The card sets, in the order ``CardStuff`` lists them."""
    return tuple(str(name) for name in load("item_tables")["card_sets"])


@lru_cache(maxsize=1)
def obol_families() -> dict[str, str]:
    """Obol name suffix -> the family it stands for."""
    return {str(k): str(v) for k, v in load("item_tables")["obol_families"].items()}


@lru_cache(maxsize=1)
def wiki_names() -> dict[str, str]:
    """`namespace:id` -> what the wiki calls it, where that differs.

    **Read by the renderer, never by a repository.** `DisplayNameRepo` holds
    what the game calls a thing and the exported data keeps saying that; a wiki
    has one page per title and the game ships the same name twice, so the
    disambiguation happens on the way out.

    Keyed by namespace and id together, the way the resolver keys a row: 52 ids
    are in both the item and monster tables, and keying by the name instead
    renames every thing that shares it rather than the one that needs it.
    """
    return {str(k): str(v) for k, v in load("item_tables")["wiki_names"].items()}


@lru_cache(maxsize=1)
def worlds() -> tuple[str, ...]:
    """The worlds, in the order the map tables lay them out."""
    return tuple(str(name) for name in load("enemy_tables")["worlds"])


@lru_cache(maxsize=1)
def maps_per_world() -> int:
    """How many map slots the game reserves per world.

    A map's world is its index divided by this. The unused slots are padded
    with the placeholder name ``Z``, so the divisor is fixed rather than being
    the count of real maps in each world.
    """
    return int(load("enemy_tables")["maps_per_world"])


@lru_cache(maxsize=1)
def nav_categories() -> frozenset[str]:
    """Card sets that stand for a place an enemy can be navigated through.

    A set rather than a list: the only question asked of it is whether a card's
    category is one of these.
    """
    return frozenset(str(name) for name in load("enemy_tables")["nav_categories"])


@lru_cache(maxsize=1)
def crystals() -> dict[str, str]:
    """Card set -> the crystal monster of the world that set stands for."""
    return {str(k): str(v) for k, v in load("enemy_tables")["crystals"].items()}


@lru_cache(maxsize=1)
def ignored_enemies() -> frozenset[str]:
    """Names in a drop table that are never recorded as the source of an item."""
    return frozenset(str(name) for name in load("enemy_tables")["ignored_enemies"])


@lru_cache(maxsize=1)
def bosses() -> tuple[str, ...]:
    """Boss internal-name prefixes, in the order ``BossDetails`` lists them."""
    return tuple(str(name) for name in load("enemy_tables")["bosses"])


@lru_cache(maxsize=1)
def difficulties() -> tuple[str, ...]:
    """The difficulty letters a boss is fought at, in ``BossDetails`` order."""
    return tuple(str(name) for name in load("enemy_tables")["difficulties"])


@lru_cache(maxsize=1)
def boss_attacks() -> dict[str, tuple[str, ...]]:
    """Boss prefix -> the identified attack names, by position.

    Short lists are normal and are not padded. The game ships damage numbers
    with no names, so an attack nobody has identified simply has no entry: the
    damage is kept and the name is left off.
    """
    table = load("enemy_tables")["boss_attacks"]
    return {str(k): tuple(str(v) for v in names) for k, names in table.items()}


@dataclass(frozen=True, slots=True)
class DropInsert:
    """One drop the engine splices in after the data tables have loaded.

    Exactly one of :attr:`table` and :attr:`monster` names the destination --
    a drop table for the obols, a monster for the crystals and the DNA guns.
    """

    item: str
    chance: float
    quantity: int
    evidence: str
    #: Drop table to splice into, e.g. ``"SuperDropTable1"``. Empty for a
    #: monster insert.
    table: str = ""
    #: Monster to splice onto, e.g. ``"pincermin"``. Empty for a table insert.
    monster: str = ""
    #: What gates the splice, where the engine wraps it in a condition. Goes on
    #: the drop's ``quest_link``, which is the column the game itself uses for
    #: anything a drop depends on.
    condition: str = ""


@lru_cache(maxsize=1)
def drop_inserts() -> tuple[DropInsert, ...]:
    """Drops the game adds at run time, in the order the file lists them.

    Raises:
        ValueError: If an entry is missing a field, names neither a table nor a
            monster, or names both. A half-written insert would put a real drop
            on the wrong table, which is indistinguishable in the export from
            the game having moved it.
    """
    inserts: list[DropInsert] = []
    for entry in load("drop_inserts").get("insert", []):
        try:
            insert = DropInsert(
                item=str(entry["item"]),
                chance=float(entry["chance"]),
                quantity=int(entry["quantity"]),
                evidence=str(entry["evidence"]),
                table=str(entry.get("table", "")),
                monster=str(entry.get("monster", "")),
                condition=str(entry.get("condition", "")),
            )
        except KeyError as missing:
            raise ValueError(f"A drop insert has no {missing} field: {entry}") from None
        if bool(insert.table) == bool(insert.monster):
            raise ValueError(
                f"The drop insert for {insert.item!r} must name exactly one of "
                f"`table` and `monster`, not neither and not both."
            )
        inserts.append(insert)
    return tuple(inserts)


class BonusVerdict(StrEnum):
    """What one text field of a repository is saying."""

    #: The field states what the row grants.
    Effect = "Effect"
    #: The same effect in a shorter wording, for a cramped place on screen.
    Label = "Label"
    #: What the row asks of the player, rather than what it gives.
    Requirement = "Requirement"
    #: An item or a currency handed over, and not a standing bonus.
    Reward = "Reward"
    #: No effect is stated here. A joke, a location hint, engine metadata.
    Flavour = "Flavour"
    #: More than one kind of thing in one field.
    Mixed = "Mixed"
    #: The rest of another field's sentence.
    Continuation = "Continuation"


class BonusShape(StrEnum):
    """What form a field states its effect in."""

    #: A sentence for a player -- ``+{% Total Damage``.
    Prose = "prose"
    #: The statistic's name and nothing else -- ``Base Damage``. The number is
    #: in the row's own columns, so a reader needs both.
    Stat = "stat"
    #: The game's own machine name -- ``PetDmg``. Never shown to a player, and
    #: the only evidence in this project that two differently worded bonuses
    #: are the same bonus.
    Key = "key"
    #: Not a statement of an effect in any of the three forms above -- an item
    #: id, a letter, the game's own filler.
    NoText = "none"


@dataclass(frozen=True, slots=True)
class BonusField:
    """One repository field, and what it is saying about the row."""

    repository: str
    #: The field path within one row, ``[]`` marking a list. The unit is the
    #: pair and never the repository: `SpecificItemRepo` has ``effect`` at four
    #: paths and it means three different things across them.
    path: str
    verdict: BonusVerdict
    shape: BonusShape
    #: Non-empty strings at that path when the entry was written.
    rows: int
    #: Of those, how many carried a substitution marker.
    marked: int
    reason: str

    @property
    def states_effect(self) -> bool:
        """Whether the whole field is a statement of what the row grants."""
        return self.verdict is BonusVerdict.Effect

    @property
    def readable(self) -> bool:
        """Whether a bonus index may read this field at all.

        ``Mixed`` is included and ``Effect`` is not the same as it: a mixed
        field does state effects, on some of its rows or in half of each string,
        so refusing it outright loses real bonuses -- the lamp's wishes and the
        big fish's are both written after a line of flavour and an ``@``. What
        it costs is certainty, and the matcher pays that by treating anything
        found in one as weak.
        """
        return self.verdict in (BonusVerdict.Effect, BonusVerdict.Mixed)


@lru_cache(maxsize=1)
def bonus_fields() -> dict[tuple[str, str], BonusField]:
    """Which field of each repository holds the effect, keyed by repository and path.

    A field that carries text and has no entry is unclassified, and the bonus
    report refuses it rather than reading it: **the obvious field is often
    flavour** -- a meal's ``description`` is a joke about the food and its
    effect is in ``bonusText`` -- and the commonest way to publish nonsense here
    is to sweep every ``description`` in the export and believe the total.

    Raises:
        ValueError: If an entry is missing a field, or names a verdict or a
            shape that is not one of the declared ones. A half-written entry
            would let a field through the guard without anyone having read it.
    """
    found: dict[tuple[str, str], BonusField] = {}
    for entry in load("bonus_fields").get("field", []):
        field = _bonus_field(entry)
        found[field.repository, field.path] = field
    return found


def _bonus_field(entry: dict[str, Any]) -> BonusField:
    """One entry of ``bonus_fields.toml``, checked."""
    try:
        verdict = BonusVerdict(str(entry["verdict"]))
        shape = BonusShape(str(entry["shape"]))
    except KeyError as missing:
        raise ValueError(f"A bonus-field entry has no {missing} field: {entry}") from None
    except ValueError:
        raise ValueError(
            f"{entry.get('repository')}.{entry.get('path')} has verdict "
            f"{entry.get('verdict')!r} and shape {entry.get('shape')!r}; the "
            f"verdicts are {', '.join(one.value for one in BonusVerdict)} and the "
            f"shapes are {', '.join(one.value for one in BonusShape)}"
        ) from None
    try:
        field = BonusField(
            repository=str(entry["repository"]),
            path=str(entry["path"]),
            verdict=verdict,
            shape=shape,
            rows=int(entry["rows"]),
            marked=int(entry["marked"]),
            reason=str(entry["reason"]),
        )
    except KeyError as missing:
        raise ValueError(f"A bonus-field entry has no {missing} field: {entry}") from None
    if not field.reason.strip():
        raise ValueError(f"{field.repository}.{field.path} states no reason")
    return field



@dataclass(frozen=True, slots=True)
class CodeGrantName:
    """What one handler in the game's code is, in words a player uses."""

    #: The reference exactly as ``ItemCodeGrantRepo`` records it.
    handler: str
    #: The name Stencyl's own table gives the number in the handler, at the
    #: build the entry was written on. The number is the identity and this is
    #: the evidence: a mismatch means the numbering moved and the entry can no
    #: longer be trusted, which is reported rather than carried.
    actor: str
    #: What to show. Empty is not allowed -- a handler nobody has established
    #: is left out of the file rather than given a blank name in it.
    name: str
    reason: str
    #: The `SourceKind` a grant from this handler is published as, where the
    #: handler is a place a reader can go (a shop, a skill, the dungeons).
    #: Empty for a handler that names no such place: its grants stay
    #: unpublished.
    publish_as: str = ""


@lru_cache(maxsize=1)
def code_grant_names() -> dict[str, CodeGrantName]:
    """Every handler a person has named, keyed by the handler reference.

    Raises:
        ValueError: If an entry is missing a field, names a handler twice, or
            carries an empty name. A blank name here is indistinguishable from
            a handler nobody has looked at, and the difference is the point of
            the file.
    """
    named: dict[str, CodeGrantName] = {}
    for entry in load("code_grants").get("handler", []):
        try:
            one = CodeGrantName(
                handler=str(entry["handler"]),
                actor=str(entry["actor"]),
                name=str(entry["name"]),
                reason=str(entry["reason"]),
                publish_as=str(entry.get("publish_as", "")),
            )
        except KeyError as missing:
            raise ValueError(f"A code grant entry has no {missing} field: {entry}") from None
        if not one.name.strip():
            raise ValueError(f"{one.handler} is named with an empty string")
        if one.handler in named:
            raise ValueError(f"{one.handler} is named twice")
        named[one.handler] = one
    return named

@dataclass(frozen=True, slots=True)
class BonusTopic:
    """One bonus as a player names it, and the words the game uses for it."""

    id: str
    name: str
    #: Which of the game's systems the topic belongs to, for ordering a report.
    group: str
    #: The game's own machine names for this effect, lower-cased on load so a
    #: field writing ``basedmg`` and one writing ``BaseDmg`` reach the same
    #: topic.
    keys: tuple[str, ...]
    #: Lower-case substrings, matched against the text with its substitution
    #: markers removed. Written narrowly: ``shiny`` would put Trapping's Shiny
    #: Critters on Breeding's Shiny Mob page.
    phrases: tuple[str, ...]
    reason: str


@lru_cache(maxsize=1)
def bonus_topics() -> tuple[BonusTopic, ...]:
    """Every bonus a person has grouped, in the order the file writes them.

    Raises:
        ValueError: If an entry is missing a field, repeats an id, or carries
            neither a key nor a phrase. A topic nothing can reach is a page with
            no rows on it, which reads as a finding about the game and is a
            finding about this file.
    """
    topics: list[BonusTopic] = []
    seen: set[str] = set()
    for entry in load("bonus_topics").get("topic", []):
        try:
            topic = BonusTopic(
                id=str(entry["id"]),
                name=str(entry["name"]),
                group=str(entry["group"]),
                keys=tuple(str(key).lower() for key in entry["keys"]),
                phrases=tuple(str(phrase).lower() for phrase in entry["phrases"]),
                reason=str(entry["reason"]),
            )
        except KeyError as missing:
            raise ValueError(f"A bonus topic has no {missing} field: {entry}") from None
        if not topic.keys and not topic.phrases:
            raise ValueError(f"The topic {topic.id!r} has neither a key nor a phrase")
        if topic.id in seen:
            raise ValueError(f"Two topics are called {topic.id!r}")
        seen.add(topic.id)
        topics.append(topic)
    return tuple(topics)


@dataclass(frozen=True, slots=True)
class WikiBonusTab:
    """One tab of the wiki's own bonus tables, as somebody transcribed it."""

    topic: str
    page: str
    tab: str
    #: When the page was read. The wiki moves and this does not, so a comparison
    #: is against a stated reading rather than against "the wiki".
    read: str
    #: The tab's *Name* column, in the wiki's own wording. Punctuation and the
    #: word *Shiny* in front of a pet's name are the wiki's, and are left alone;
    #: the comparison normalises rather than the transcription tidying.
    entries: tuple[str, ...]


@lru_cache(maxsize=1)
def wiki_bonus_tabs() -> tuple[WikiBonusTab, ...]:
    """The wiki's bonus tabs, for checking this project's own index against.

    Raises:
        ValueError: If an entry is missing a field or lists nothing. An empty
            tab would read as the wiki having nothing to say, when what it means
            is that nobody transcribed it.
    """
    tabs: list[WikiBonusTab] = []
    for entry in load("wiki_bonus_tabs").get("tab", []):
        try:
            tab = WikiBonusTab(
                topic=str(entry["topic"]),
                page=str(entry["page"]),
                tab=str(entry["tab"]),
                read=str(entry["read"]),
                entries=tuple(str(one) for one in entry["entries"]),
            )
        except KeyError as missing:
            raise ValueError(f"A wiki tab has no {missing} field: {entry}") from None
        if not tab.entries:
            raise ValueError(f"The wiki tab {tab.tab!r} lists nothing")
        tabs.append(tab)
    return tuple(tabs)


def forget_everything_read() -> None:
    """Drop every cached read of the override files.

    Every reader in this module is cached, and each caches a *derived* value --
    dataclasses built from what :func:`load` parsed. So clearing `load` alone is
    not enough: a reader that has already run keeps its answer, and a reader
    that has not yet run will build one from wherever :data:`OVERRIDES_DIR` is
    pointing at that moment.

    That matters to exactly one caller, and it is a test: pointing
    `OVERRIDES_DIR` at a temporary tree, reading it, and pointing it back leaves
    whichever readers happened to run in between holding answers from the
    temporary tree. Clearing them one at a time is how that goes wrong, because
    the list only grows -- so this asks every cached function in the module
    rather than naming any of them.
    """
    for value in list(globals().values()):
        if callable(value) and hasattr(value, "cache_clear"):
            value.cache_clear()

"""Hand-maintained data that the game does not supply.

3.0 kept this kind of thing in a Python class (``helpers/Constants.py``) mixed in
with real logic, so correcting a name meant editing code. Here it lives in TOML
under ``overrides/``, editable by anyone maintaining the wiki without touching
Python.

Seven files so far: the placeholder list, the asset-family bindings, the item
tables the item definitions index into without ever naming, the confirmed
verdicts on which ``save.`` attributes are real save state, what each numbered
slot of one of those attributes holds, the enemy-side lookups the map and boss
tables need, and the drops the engine splices in after load. ``Constants``'s
remaining tables -- island and post-office names -- move here as the repositories
that need them are ported.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from functools import cache, lru_cache
from typing import Any

from idleonwikibot import paths

OVERRIDES_DIR = paths.OVERRIDES_DIR


@cache
def load(name: str) -> dict[str, Any]:
    """Read one override file.

    Args:
        name: File stem under ``overrides/``, e.g. ``"placeholders"``.

    Raises:
        FileNotFoundError: If the file is absent. These are part of the source
            tree, so a missing one is a broken checkout rather than a soft
            condition to work around.
    """
    path = OVERRIDES_DIR / f"{name}.toml"
    if not path.is_file():
        raise FileNotFoundError(f"No override file at {path}")
    with path.open("rb") as handle:
        data: dict[str, Any] = tomllib.load(handle)
    return data


@lru_cache(maxsize=1)
def placeholder_names() -> frozenset[str]:
    """Names marking a row as padding rather than content."""
    names = load("placeholders").get("names", [])
    return frozenset(str(name).strip().lower() for name in names)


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
    for entry in load("section_indexes").get("entry", []):
        key = (str(entry["section"]), str(entry["name"]))
        claimed[key] = claimed.get(key, 0) + 1
    return frozenset(key for key, count in claimed.items() if count > 1)


@dataclass(frozen=True, slots=True)
class FamilyBinding:
    """Which table an asset family's trailing number counts through.

    ``SumUpgIc7.png`` is the eighth summoning upgrade's icon, so the family
    ``SumUpgIc`` binds to ``SummonUpgradeRepo`` at offset 0. Every binding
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
    note: str = ""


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
                note=str(entry.get("note", "")),
            )
        except KeyError as missing:
            raise ValueError(
                f"An asset family binding has no {missing} field: {entry}"
            ) from None
        if binding.prefix in bindings:
            raise ValueError(f"Two bindings for the asset family {binding.prefix!r}.")
        bindings[binding.prefix] = binding
    return bindings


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
            raise ValueError(
                f"An asset group has no {missing} field: {entry}"
            ) from None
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
    copy of ``2CardsA0.png`` and nothing in either filename says so. The
    maintainer, 2026-08-26, on the whole ``Cards*`` half: *"just bad naming on
    the developer"*.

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

    Needs no evidence, for decision 124's reason: a grouping cannot be wrong
    about the game, only about what is useful. And it has to be hand-written --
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
            raise ValueError(
                f"A sprite group has no {missing} field: {entry}"
            ) from None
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
    than one** -- `ghost` ships two on 1.20a, which decision 99 already handles
    for the filenames -- so an entry without a stem covers a monster with one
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
    handles 210 of 231 and is right on all twenty grids anyone had worked out by
    hand; this is for the rest, and it **wins wherever it is written** rather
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
        key[1] or key[0] for key, columns, rows in _grid_entries() if (columns, rows) == BLANK
    )


@lru_cache(maxsize=1)
def sprite_sheets() -> dict[str, str]:
    """Monster registration key -> the sheet it is drawn on, ``sprite-2-246``.

    The game does not say this anywhere. It ships a list of animations and a
    pile of numbered pictures, and the only thing joining them is **position**
    -- so the derived answer is only as good as the reader's ability to walk the
    animation list without missing an entry. It could not: decision 139 is the
    58 sheets that carried another monster's name because of it, and
    `extract.resources` now stops rather than guessing on. This file is how the
    ones past that stop get their names back.

    **An entry always wins**, the same rule as `sprite_grids` beside it. The
    entries worth writing are the ones the derived answer gets wrong, and a file
    that could only fill gaps could never correct anything -- which is precisely
    the failure that happened.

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


@dataclass(frozen=True, slots=True)
class SaveVerdict:
    """Whether a `save.<container>` attribute is real save state or a cache.

    Recorded by hand once the developer has said so
    (`reports/questions-for-the-developer.md`), so the generated question list
    never asks about the same container twice.
    """

    name: str
    #: `save` -- the player's own persisted state. `cache` -- a scratch value
    #: the developer recomputes rather than saves, as `DNSM` turned out to be.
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


#: A save-slot name that has been checked by a person and may be printed in the
#: deciphered logic. Anything else is written down and shown in the report only.
CONFIRMED = "confirmed"

#: A save-slot name that has evidence behind it and nobody's word for it yet.
PROPOSED = "proposed"


@dataclass(frozen=True, slots=True)
class SaveIndex:
    """What one numbered slot of a `save.<attribute>` holds.

    The player's save is not a shipped table, so nothing in the extracted data
    can say what slot 369 of `OptionsListAccount` is for. These are worked out
    from what the game writes there and from a second project that reads real
    saves, and every one names which.
    """

    container: str
    #: The literal slot numbers, outermost first. ``(369,)`` is
    #: ``save.OptionsListAccount[369]``; ``(11, 37)`` is ``save.Holes[11][37]``.
    #: A path rather than one number because the save is not flat: 1,051 of the
    #: corpus's reads go two brackets deep, 35 go three and 7 go four, and until
    #: this was a path there was no way to write any of them down.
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
    #: Two routes agreeing is the strongest evidence this atlas has, and until
    #: 2026-08-28 it was computed on every report run and written down nowhere.
    corroborated_by: str = ""
    #: What that other route found, in its own words, so a reader can weigh it.
    write_evidence: str = ""
    #: True when the corroborating route's evidence shares no word with
    #: :attr:`name`. Deliberately a weak test -- Task 24 measured that most of
    #: what it raises is compatible, because the container a value came from is
    #: often the *system* a slot belongs to rather than the slot's own meaning.
    #: It is a prompt to look, never a contradiction, and neither side of one is
    #: quietly preferred.
    unmatched: bool = False

    @property
    def is_confirmed(self) -> bool:
        return self.verdict == CONFIRMED

    @property
    def slot(self) -> str:
        """``Holes[11][37]``, the way the deciphered logic writes it."""
        return self.container + "".join(f"[{index}]" for index in self.path)


def _slot_path(entry: dict[str, Any]) -> tuple[int, ...]:
    """The path an entry names, written either way.

    ``index = 11`` and ``path = [11]`` mean the same thing, and both spellings
    are kept: the flat case is the overwhelming majority and is shorter to
    hand-write, and 135 entries were already written that way. Giving both is
    refused rather than resolved -- an entry that says two things about which
    slot it names is a mistake to be shown, not a precedence rule to invent.
    """
    named = "index" in entry, "path" in entry
    if named == (True, True):
        raise ValueError(
            f"A save-index entry gives both index and path: {entry}. "
            "One or the other -- `index = 11` is `path = [11]`."
        )
    if named == (False, False):
        raise KeyError("path")
    if "index" in entry:
        return (int(entry["index"]),)
    steps = entry["path"]
    if not isinstance(steps, list) or not steps:
        raise ValueError(f"A save-index entry's path is not a list of numbers: {entry}")
    return tuple(int(step) for step in steps)


@lru_cache(maxsize=1)
def save_indexes() -> dict[tuple[str, tuple[int, ...]], SaveIndex]:
    """Every recorded save-slot name, keyed by container and index.

    Raises:
        ValueError: If an entry is missing a field or carries an unknown
            verdict. A half-recorded name is worse than none: it would either
            reach the logic without anybody having agreed to it, or sit in the
            file looking answered while naming nothing.
    """
    found: dict[tuple[str, tuple[int, ...]], SaveIndex] = {}
    for entry in load("save_indexes").get("entry", []):
        try:
            recorded = SaveIndex(
                container=str(entry["container"]),
                path=_slot_path(entry),
                name=str(entry["name"]),
                verdict=str(entry["verdict"]),
                source=str(entry["source"]),
                evidence=str(entry["evidence"]),
                corroborated_by=str(entry.get("corroborated_by", "")),
                write_evidence=str(entry.get("write_evidence", "")),
                unmatched=bool(entry.get("unmatched", False)),
            )
        except KeyError as missing:
            raise ValueError(
                f"A save-index entry has no {missing} field: {entry}"
            ) from None
        if recorded.verdict not in (CONFIRMED, PROPOSED):
            raise ValueError(
                f"{recorded.slot} has verdict "
                f"{recorded.verdict!r}, not {CONFIRMED}/{PROPOSED}."
            )
        found[(recorded.container, recorded.path)] = recorded
    return found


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
            )
        except KeyError as missing:
            raise ValueError(
                f"A logic-input entry has no {missing} field: {entry}"
            ) from None
        if recorded.verdict not in (CONFIRMED, PROPOSED):
            raise ValueError(
                f"{recorded.rule} input {recorded.input!r} has verdict "
                f"{recorded.verdict!r}, not {CONFIRMED}/{PROPOSED}."
            )
        found[(recorded.rule, recorded.input)] = recorded
    return found


def confirmed_save_indexes() -> dict[tuple[str, tuple[int, ...]], str]:
    """The save-slot names a person has actually agreed to, and only those."""
    return {
        key: entry.name
        for key, entry in save_indexes().items()
        if entry.is_confirmed
    }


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
def name_conflicts() -> dict[str, str]:
    """Display name -> the disambiguated name the wiki uses instead."""
    return {str(k): str(v) for k, v in load("item_tables")["name_conflicts"].items()}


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
    with no names, so an attack nobody has identified simply has no entry --
    decision 113 keeps its damage and leaves the name off.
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
            raise ValueError(
                f"A drop insert has no {missing} field: {entry}"
            ) from None
        if bool(insert.table) == bool(insert.monster):
            raise ValueError(
                f"The drop insert for {insert.item!r} must name exactly one of "
                f"`table` and `monster`, not neither and not both."
            )
        inserts.append(insert)
    return tuple(inserts)

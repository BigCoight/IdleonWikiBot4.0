"""One build's changes as one page: ``Changelog/<build>``.

The page is one call, ``{{#invoke:Changelog|build|<build>}}``, and everything it
draws is in ``Module:Changelog/<build>/data.json``, which this module writes. The
nesting is area (``World 5``) -> system (``Sailing Artifact``) -> Changed, New and
Removed -> row (``Moai Head``) -> field -> the fields inside a field. **Every
change is listed**: no row cap, no "...and N more". A system starts folded, so a
long one costs a reader nothing until opened.

**Gameplay only.** A system is a repository marked ``gameplay`` in
``overrides/layout/changelog_systems.toml``. Code facts, server repositories and
histories are never published; every other repository is marked one way or the
other, and :func:`unmarked` lists any that is not (a test holds it at none).

**A repository that broke is held back, never published.** One that builds no
rows on the new build, reads a code fact the build lacks, or runs a rule over a
value nothing binds publishes false changes -- every row "removed", every field
"--". :func:`held` names each with its reason; the page leaves it out and the
update-day checklist lists it as a break. A data warning (a duplicate key, a
repeated name) does not hold a repository.

**Readable rows.** A cell is written as the per-repository pages wrote it: a
thing drawn through the wiki's display template, a number through its field's
template. On top of that:

- a field holding a structure shows its parts, never its JSON;
- ``<X> qty`` fills the game's mark in ``<X>`` and is not shown apart, so a bonus
  reads ``All shrines level up +750% faster!`` and not the sentence and a number;
- ``<X> mantissa`` and ``<X> exponent`` are one number, ``<X>``;
- a mark left in a text (``+{% Critters``, ``}x Souls``) is filled from the row's
  one bonus curve in the per-level notation every generated table uses
  (``+{2 per level}% Critters``); a row with no curve, or two, keeps the mark;
- ``[readable.<Repo>]`` renames or hides a field, names the field a row is
  called by where its key is an index, and says what a name's ``{`` stands for
  where no curve does (``fill``, a mission's requirement);
- a row carries its picture where the wiki holds one (:mod:`wiki.row_pictures`).

An unlisted bare number is an amount and goes through ``{{Numdisplay}}``; a field
whose name says it is a chance or a rate and that ``number_templates.toml`` does
not answer is published as written and reported by :func:`undecided`, because
which template a value takes is the field's property and not a guess.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field, replace
from functools import cache
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff.changelog import (
    ABSENT,
    PATH,
    FieldLine,
    Page,
    PatchPages,
    RowLine,
)
from idleonwikibot.core.diff.data import ExportDiff, RepoDiff
from idleonwikibot.core.diff.presentation import style_for, words
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.export.run import PROBLEMS
from idleonwikibot.core.store.archive import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.report import Changelog
from idleonwikibot.core.wiki import changes, curves, numbers
from idleonwikibot.core.wiki.part import said, with_breaks
from idleonwikibot.core.wiki.row_pictures import Pictures, RowPicture
from idleonwikibot.repos import overrides
from idleonwikibot.repos.overrides import placeholder_names
from idleonwikibot.repos.registry import all_repositories
from idleonwikibot.subjects.shared import without_phrases

MODULE = changes.MODULE

#: A problem that means the repository's rows are not the game's: a code fact
#: the extract stage could not read, or a rule reading a value nothing binds.
BROKEN = re.compile(r"is not in _customblocks|is not bound")

#: A field name that says its value may be a probability.
CHANCE_WORDS = re.compile(r"\b(chance|odds|probability|rate)\b", re.IGNORECASE)

#: A world's registry category, ``Worlds/5``.
_WORLD = re.compile(r"^Worlds/(\d+)$")

#: A game id: letters then a number (``GemQ20``, ``EquipmentNametag13``).
_ID = re.compile(r"^[A-Za-z]+\d+[A-Za-z]?$")

#: Phrases a screen fills from a save, cut from a text with the rest of their line.
READOUTS = ("Total Bonus",)

#: A bare number as the differ writes it, in full or in its own notation.
_NUMBER = re.compile(r"^-?\d+(?:\.\d+)?(?:x10\^-?\d+)?$")


def page_title(build: str) -> str:
    """The build's page: ``Changelog/1.23``."""
    return changes.hub_title(build)


def data_title(build: str) -> str:
    """The data page the build's page draws: ``Module:Changelog/1.23/data.json``."""
    return f"Module:{MODULE}/{build}/data.json"


def page_text(build: str) -> str:
    """The build's page, whole: one module call."""
    return changes.hub_text(build)


# ----------------------------------------------------------------------
# which repositories publish


@dataclass(frozen=True)
class Marking:
    """The gameplay and plumbing lists, the area names and the readability rules."""

    gameplay: frozenset[str]
    plumbing: frozenset[str]
    areas: dict[str, str]
    readable: dict[str, dict[str, Any]]
    hidden: frozenset[str] = frozenset()
    hidden_patterns: tuple[re.Pattern[str], ...] = ()
    #: Texts the game ships where a value is still to come: whole (``desc``), or a
    #: phrase within one (``who knows``).
    sentinels: frozenset[str] = frozenset()
    sentinel_phrases: tuple[str, ...] = ()

    def sentinel(self, value: str) -> bool:
        """Whether a side is the game's placeholder rather than a value."""
        said = value.strip().lower()
        return (
            said in placeholder_names()
            or "filler" in said
            or said in self.sentinels
            or any(one in said for one in self.sentinel_phrases)
        )

    def hides(self, repository: str, label: str) -> bool:
        """Whether a field is left off every row of a system."""
        return (
            label in self.hidden
            or label in self.readable.get(repository, {}).get("hide", ())
            or any(one.match(label) for one in self.hidden_patterns)
        )


@cache
def marking() -> Marking:
    """``changelog_systems.toml``, read once."""
    raw = overrides.load("changelog_systems")
    return Marking(
        gameplay=frozenset(raw.get("gameplay", [])),
        plumbing=frozenset(raw.get("plumbing", [])),
        areas=dict(raw.get("areas", {})),
        readable={str(k): dict(v) for k, v in raw.get("readable", {}).items()},
        hidden=frozenset(raw.get("hide", {}).get("labels", [])),
        hidden_patterns=tuple(re.compile(one) for one in raw.get("hide", {}).get("patterns", [])),
        sentinels=frozenset(str(one).lower() for one in raw.get("placeholders", {}).get("texts", [])),
        sentinel_phrases=tuple(str(one).lower() for one in raw.get("placeholders", {}).get("phrases", [])),
    )


def never_published(repository: type) -> str:
    """Why a repository is never published whatever its mark, or ``""``."""
    name = repository.__name__
    if name.endswith("Facts"):
        return "a code fact"
    if ".server." in repository.__module__:
        return "server data"
    if "History" in name:
        return "a history"
    if name in changes.unpublished():
        return "excluded in changelog_pages.toml"
    return ""


def unmarked() -> list[str]:
    """Every marking fault: a repository in neither list, in both, marked though
    never published, or a listed name no repository has."""
    mark = marking()
    faults: list[str] = []
    known = set()
    for repository in all_repositories():
        name = repository.__name__
        known.add(name)
        listed = (name in mark.gameplay) + (name in mark.plumbing)
        why = never_published(repository)
        if why and listed:
            faults.append(f"{name} is marked but is never published ({why})")
        elif not why and listed == 0:
            faults.append(f"{name} is in neither gameplay nor plumbing")
        elif listed == 2:
            faults.append(f"{name} is in both gameplay and plumbing")
    faults += [f"{name} is marked and no repository has that name" for name in sorted((mark.gameplay | mark.plumbing) - known)]
    return faults


def area(category: str) -> str:
    """The area a registry category is drawn under: ``Worlds/5`` is ``World 5``."""
    if category in marking().areas:
        return marking().areas[category]
    found = _WORLD.match(category)
    return f"World {found.group(1)}" if found else category or "General"


def held(
    names: Iterable[str],
    old_problems: Mapping[str, Iterable[str]],
    new_problems: Mapping[str, Iterable[str]],
    old_rows: Mapping[str, int],
    new_rows: Mapping[str, int],
    old_label: str,
    new_label: str,
) -> dict[str, str]:
    """Gameplay repositories whose changes are not the game's, each with its reason.

    **A problem on the older build counts only where that build had rows.** A
    system the newer build brings reads code the older one lacks, so its facts
    fail there by nature, and every row it has is news (the Luminous Menagerie
    on 1.23, whose rules 1.22 does not hold).

    Args:
        names: The repositories the comparison touched; only gameplay ones are asked about.
        old_problems: Each repository's problems on the older build.
        new_problems: The same on the newer.
        old_rows: Each repository's row count on the older build.
        new_rows: The same on the newer.
    """
    found: dict[str, str] = {}
    for name in sorted(set(names) & marking().gameplay):
        if not new_rows.get(name):
            found[name] = f"builds no rows on {new_label}"
            continue
        sides = [(new_label, new_problems)]
        if old_rows.get(name):
            sides.insert(0, (old_label, old_problems))
        for label, problems in sides:
            broken = [one for one in problems.get(name, ()) if BROKEN.search(one)]
            if broken:
                found[name] = f"{label}: {broken[0]}"
                break
    return found


# ----------------------------------------------------------------------
# readable rows


def _number(text: str) -> float | None:
    if not _NUMBER.match(text):
        return None
    mantissa, _, exponent = text.partition("x10^")
    return float(mantissa) * 10.0 ** int(exponent or 0)


#: Fields a row holds its bonus a level in, where it holds no curve.
PER_LEVEL = ("bonusPerLevel", "perLevel")


def _curve(row: Any) -> dict[str, Any] | None:
    """The row's one bonus curve, or ``None`` where it has none or several.

    A row with no curve but a bonus a level (``bonusPerLevel``) has the curve that adds it.
    """
    if not isinstance(row, dict):
        return None
    found = [
        value
        for value in row.values()
        if isinstance(value, dict) and value.get("kind") in curves.CURVES
    ]
    found += [
        inner
        for value in row.values()
        if isinstance(value, dict)
        for inner in value.values()
        if isinstance(inner, dict) and inner.get("kind") in curves.CURVES and inner not in found
    ]
    if not found:
        per = next((row[one] for one in PER_LEVEL if isinstance(row.get(one), (int, float))), None)
        return None if per is None or isinstance(per, bool) else curves.curve("add", per=per)
    return found[0] if len(found) == 1 else None


def filled(text: str, row: Any) -> str:
    """A game text with its marks filled from the row's bonus curve, or as it is.

    ``{`` is the value and ``}`` the multiplier the value makes; both are written
    in the per-level notation (``{2 per level}``, ``{1 + 0.02 per level}``).
    """
    if "{" not in text and "}" not in text:
        return text
    one = _curve(row)
    if one is None:
        return text
    try:
        value, multi = curves.curve_text(one), curves.curve_text(one, "multi")
    except (KeyError, ValueError):
        return text
    out = []
    for char in text:
        out.append(value if char == "{" else multi if char == "}" else char)
    return "".join(out)


def _qty_filled(text: str, qty: str) -> str:
    if text in ("", ABSENT) or qty in ("", ABSENT):
        return text
    return text.replace("{", qty).replace("}", qty)


def _merged(lines: list[FieldLine], old: Any, new: Any) -> list[FieldLine]:
    """``<X> qty`` into ``<X>``, ``<X> mantissa`` with ``<X> exponent``."""
    by = {one.label: one for one in lines}
    out: list[FieldLine] = []
    for one in lines:
        if one.label.endswith(" qty") and one.label[: -len(" qty")] in by:
            continue
        if one.label.endswith(" exponent") and f"{one.label[: -len(' exponent')]} mantissa" in by:
            continue
        qty = by.get(f"{one.label} qty")
        if qty is not None:
            one = replace(
                one,
                before=_qty_filled(one.before, qty.before),
                after=_qty_filled(one.after, qty.after),
            )
        if one.label.endswith(" mantissa"):
            head = one.label[: -len(" mantissa")]
            one = replace(
                one,
                label=head,
                before=_power(head, old),
                after=_power(head, new),
            )
        out.append(one)
    return out


def _power(head: str, row: Any) -> str:
    """``<head> mantissa`` times ten to ``<head> exponent``, read from a whole row."""
    if not isinstance(row, dict):
        return ABSENT
    values = {words(key): value for key, value in row.items()}
    mantissa, exponent = values.get(f"{head} mantissa"), values.get(f"{head} exponent")
    if not isinstance(mantissa, (int, float)) or not isinstance(exponent, (int, float)):
        return ABSENT
    return f"{mantissa}x10^{int(exponent)}"


@dataclass
class Cells:
    """How one repository's values are written, and the fields left undecided."""

    repository: str
    undecided: set[str] = field(default_factory=set)
    #: The newer build's data artefact, for a name rule naming another
    #: repository's row and for a row's place in its repository.
    export: Mapping[str, Any] = field(default_factory=dict)
    #: The files the wiki holds; ``None`` draws no pictures.
    pictures: Pictures | None = None
    #: The newer build's names, for an item a value names by its id.
    names: Names = UNRESOLVED
    #: True while drawing a row whose text carries its curve's fill, so the
    #: curve's own fields would only repeat it.
    curve_shown: bool = False

    def place(self, key: str) -> int:
        """A row's position in its repository on the newer build, from 0; -1 where it has none."""
        rows = next((v for k, v in self.export.items() if k.rpartition("/")[2] == self.repository), None)
        keys = list(rows) if isinstance(rows, dict) else []
        return keys.index(key) if key in keys else -1

    def picture(self, key: str, row: Any, name: str) -> RowPicture:
        """The row's picture on the wiki, or none: a name already drawn keeps its drawing."""
        if self.pictures is None or "{{" in name:
            return RowPicture()
        return self.pictures.of(self.repository, row, self.place(key), name)

    def side(self, value: str, line: FieldLine, which: int, row: Any) -> str:
        """One side of a line as wikitext, or ``""`` for a side that does not exist."""
        if value == ABSENT or value == "":
            return ""
        value = filled(value, row)
        if _number(value) is None:
            item = self.names.item_name(value) if _ID.match(value) else value
            if item != value:
                return f"{{{{ItemDisplay|{item}}}}}"
            value = with_breaks(without_phrases(str(said(value)), READOUTS))
        shown = changes._shown(value, line.subject[which], self.repository, line.label)
        if shown != value or _number(value) is None:
            return shown
        leaf = line.label.rpartition(PATH)[2] or line.label
        if (self.repository, leaf) in numbers.choices():
            return shown
        if CHANCE_WORDS.search(leaf):
            self.undecided.add(f"{self.repository}.{leaf}")
            return value
        try:
            return f"{{{{Numdisplay|{numbers.positional(value)}}}}}"
        except numbers.Unwritable:
            return value


def _field(line: FieldLine, cells: Cells, rule: Mapping[str, Any], old: Any, new: Any) -> dict[str, Any] | None:
    label = line.label.rpartition(PATH)[2] if PATH in line.label else line.label
    if marking().hides(cells.repository, label) or (cells.curve_shown and label.lower().endswith("curve")):
        return None
    label = rule.get("rename", {}).get(label, label)
    if line.note:
        return {"label": label, "note": True}
    if line.inside:
        inside = _fields(list(line.inside), cells, rule, old, new)
        return {"label": label, "inside": inside} if inside else None
    out: dict[str, Any] = {"label": label}
    old_value = "" if marking().sentinel(line.before) else line.before
    before, after = cells.side(old_value, line, 0, old), cells.side(line.after, line, 1, new)
    if before:
        out["before"] = before
    if after:
        out["after"] = after
    return out if before or after else None


def _fields(lines: list[FieldLine], cells: Cells, rule: Mapping[str, Any], old: Any, new: Any) -> list[dict[str, Any]]:
    return [
        one
        for line in _merged(lines, old, new)
        if (one := _field(line, cells, rule, old, new)) is not None
    ]


def _old_row(repo: RepoDiff, key: str) -> Any:
    """The row as the older build had it: the whole row with each changed field put back."""
    row = repo.rows.get(key)
    change = next((one for one in repo.changed if one.key == key), None)
    if not isinstance(row, dict) or change is None:
        return row
    old = dict(row)
    for one in change.fields:
        if "." not in one.field and "[" not in one.field:
            old[one.field] = one.before
    return old


def _marked_by(rule: Mapping[str, Any], text: str, row: Any, key: str) -> str:
    """A text with its ``{`` filled by its system's ``fill`` rule, where it has one."""
    form = rule.get("fill")
    if not form or "{" not in text or not isinstance(row, dict):
        return text
    said = _formatted(str(form), row, key)
    return text.replace("{", said) if said else text


def _marked(row: Any) -> bool:
    """Whether a whole row holds a game text with a mark to fill."""
    return isinstance(row, dict) and any(isinstance(v, str) and ("{" in v or "}" in v) for v in row.values())


#: The fields a row's own name is read from where the game ships no display name.
NAME_FIELDS = ("name", "displayName")


def _named(rule: Any, row: Any, key: str, export: Mapping[str, Any]) -> str:
    """A row's name from its system's ``name`` rule, or ``""`` where the rule gives none.

    A list of rules is tried in order, so a row the first cannot name (an order
    pointing at an upgrade the game does not hold yet) falls to the next.
    """
    if not rule or not isinstance(row, dict):
        return ""
    if isinstance(rule, list):
        return next((said for one in rule if (said := _named(one, row, key, export))), "")
    if isinstance(rule, dict):
        rows = next((v for k, v in export.items() if k.rpartition("/")[2] == rule["from"]), None)
        joined = rows.get(str(row.get(rule["key"]))) if isinstance(rows, dict) else None
        return _formatted(str(rule["format"]), joined, key) if isinstance(joined, dict) else ""
    return _formatted(str(rule), row, key)


def _formatted(form: str, row: Mapping[str, Any], key: str) -> str:
    """``form`` filled from the row, or ``""`` where a field it names is missing or empty."""
    filled = {name: value for name, value in row.items() if value not in (None, "")}
    try:
        return form.format_map({**filled, "_key": key})
    except (KeyError, IndexError, ValueError):
        return ""


def _own_name(row: RowLine, whole: Any) -> str:
    """The row's own name field where its heading is only its key, or ``""``."""
    if row.title not in ("", row.key) or not isinstance(whole, dict):
        return ""
    return next((str(whole[one]) for one in NAME_FIELDS if isinstance(whole.get(one), str) and whole[one]), "")


def _row(row: RowLine, page: Page, repo: RepoDiff, cells: Cells) -> dict[str, Any] | None:
    rule = marking().readable.get(page.slug, {})
    new = repo.rows.get(row.key)
    old = _old_row(repo, row.key) if row.kind == "changed" else new
    if row.kind == "removed":
        old, new = new, None
    whole = new if new is not None else old
    name = (
        _named(rule.get("name"), whole, row.key, cells.export)
        or _own_name(row, whole)
        or changes._display(row, style_for(page.slug).names)
    )
    if "{{" not in name:
        name = with_breaks(filled(_marked_by(rule, name, whole, row.key), whole)).replace("<br>", " ")
    drawn = cells.picture(row.key, whole, name)
    cells.curve_shown = _marked(whole) and _curve(whole) is not None
    fields: list[dict[str, Any]] = []
    for where, lines in row.groups:
        inside = _fields(list(lines), cells, rule, old, new)
        if where and inside:
            fields.append({"label": where, "inside": inside})
        else:
            fields += inside
    # A field saying only the row's own name repeats its heading.
    fields = [one for one in fields if not (one.get("after") == name and one.get("before", name) == name)]
    if row.kind == "changed" and not fields:
        return None
    if drawn.item:
        return {"name": f"{{{{ItemDisplay|{drawn.item}}}}}", "fields": fields}
    if drawn.file:
        return {"name": name, "picture": drawn.file, "fields": fields}
    return {"name": name, "fields": fields}


def system(
    page: Page,
    repo: RepoDiff,
    undecided: set[str],
    export: Mapping[str, Any] | None = None,
    pictures: Pictures | None = None,
    names: Names = UNRESOLVED,
) -> dict[str, Any] | None:
    """One repository's changes as the data page holds them, or ``None`` with none to show.

    Args:
        export: The newer build's data artefact, for a ``name`` rule naming another
            repository's row and for a row's place.
        pictures: The files the wiki holds, for each row's picture; ``None`` draws none.
    """
    cells = Cells(page.slug, export=export or {}, pictures=pictures, names=names)
    out: dict[str, Any] = {"name": page.title}
    for kind, key in (("changed", "changed"), ("added", "new"), ("removed", "removed")):
        rows = [drawn for one in page.rows if one.kind == kind and (drawn := _row(one, page, repo, cells))]
        if rows:
            out[key] = rows
    undecided |= cells.undecided
    if not any(key in out for key in ("changed", "new", "removed")):
        return None
    return out


@dataclass
class Built:
    """One build's data page, and what was left off it."""

    page: dict[str, Any]
    held: dict[str, str]
    undecided: list[str]
    systems: int
    #: Builds whose problems were not recorded, so nothing could be held for them.
    unchecked: list[str] = field(default_factory=list)


def data_page(
    pages: PatchPages,
    diff: ExportDiff,
    held_back: Mapping[str, str],
    export: Mapping[str, Any] | None = None,
    pictures: Pictures | None = None,
    arrived: frozenset[str] = frozenset(),
    names: Names = UNRESOLVED,
) -> Built:
    """The build's data page: areas in registry order, each holding its systems.

    A system the newer build brings is marked ``arrived`` and leads its area.

    Args:
        pages: The patch as the changelog's pages (whole values, names resolved).
        diff: The data comparison the pages were built from, for whole rows.
        held_back: The repositories :func:`held` holds back.
        arrived: The repositories with no rows on the older build.
    """
    repos = {one.name: one for one in diff.repos}
    gameplay = marking().gameplay
    areas: dict[str, list[dict[str, Any]]] = {}
    undecided: set[str] = set()
    count = 0
    for page in pages.data:
        if page.slug not in gameplay or page.slug in held_back or page.slug not in repos:
            continue
        drawn = system(page, repos[page.slug], undecided, export, pictures, names)
        if drawn is None:
            continue
        if page.slug in arrived:
            drawn["arrived"] = True
        areas.setdefault(area(page.category), []).append(drawn)
        count += 1
    for systems in areas.values():
        systems.sort(key=lambda one: not one.get("arrived"))
    return Built(
        page={
            "_generated": {"from": pages.new_version},
            "old": pages.old_version,
            "new": pages.new_version,
            "areas": [{"name": name, "systems": systems} for name, systems in areas.items()],
        },
        held=dict(held_back),
        undecided=sorted(undecided),
        systems=count,
    )


# ----------------------------------------------------------------------
# from two builds to the written page

#: Where a written changelog tree keeps its data page and the held repositories.
DATA_FILE = "data.json"
HELD_FILE = "held.json"


def problems_of(version: ArchivedVersion) -> dict[str, list[str]] | None:
    """The problems a capture recorded by repository, or ``None`` where it kept none."""
    for path in (version.directory / PROBLEMS, *sorted((version.directory / "exported").glob(f"*/{PROBLEMS}"))):
        if path.is_file():
            return dict(json.loads(path.read_text(encoding="utf-8")))
    return None


def row_counts(version: ArchivedVersion) -> dict[str, int]:
    """Each repository's row count in a capture, by class name."""
    return {
        key.rpartition("/")[2]: len(rows) if isinstance(rows, (dict, list)) else 0
        for key, rows in version.read(Artefact.DATA).items()
    }


def build(report: Changelog, names: Names, pictures: Pictures | None = None) -> Built:
    """The build's data page from a comparison of two captures.

    Args:
        pictures: The files the wiki holds, for each row's picture; ``None`` draws none.

    Raises:
        ValueError: If the comparison holds no data comparison to draw from.
    """
    diff = report.result(Artefact.DATA)
    if not isinstance(diff, ExportDiff):
        raise ValueError(f"{report.old.label} -> {report.new.label} has no data comparison: {diff}")
    old, new = problems_of(report.old), problems_of(report.new)
    touched = [one.name for one in diff.repos if one.touched]
    old_rows = row_counts(report.old)
    held_back = held(touched, old or {}, new or {}, old_rows, row_counts(report.new), report.old.label, report.new.label)
    arrived = frozenset(name for name in touched if not old_rows.get(name))
    built = data_page(
        report.pages(value_limit=None, names=names),
        diff,
        held_back,
        report.new.read(Artefact.DATA),
        pictures,
        arrived,
        names,
    )
    built.unchecked = [one.label for one, found in ((report.old, old), (report.new, new)) if found is None]
    return built


def write(root: Path, built: Built) -> Path:
    """The data page and the held repositories, into a changelog tree."""
    root.mkdir(parents=True, exist_ok=True)
    (root / HELD_FILE).write_text(json.dumps(built.held, indent=1) + "\n", encoding="utf-8", newline="\n")
    path = root / DATA_FILE
    path.write_text(json.dumps(built.page, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return path


def written(root: Path, build: str) -> list[tuple[str, str]]:
    """What a changelog tree sends, in order: the data page, then the page drawing it."""
    path = root / DATA_FILE
    if not path.is_file():
        return []
    return [(data_title(build), path.read_text(encoding="utf-8")), (page_title(build), page_text(build))]


def held_written(root: Path) -> dict[str, str]:
    """The repositories a written tree held back, or none where it records none."""
    path = root / HELD_FILE
    return dict(json.loads(path.read_text(encoding="utf-8"))) if path.is_file() else {}

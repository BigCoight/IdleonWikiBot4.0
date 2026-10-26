"""One build's changes as one page: ``Changelog/<build>``.

The page is one call, ``{{#invoke:Changelog|build|<build>}}``, and everything it
draws is in ``Module:Changelog/<build>/data.json``, which this module writes. The
nesting is area (``World 5``) -> system (``Sailing Artifact``) -> Changed, New and
Removed -> row (``Moai Head``) -> field -> the fields inside a field. **Every
change is listed**: no row cap, no "...and N more". A system starts folded, so a
long one costs a reader nothing until opened.

**Gameplay only.** A repository is published where its place is gameplay: not
in the ``Plumbing`` area and not marked ``plumbing`` (``repos/places.py``).
Code facts, server repositories and histories are never published. Areas are
the places' areas, in ``overrides/layout/places.toml``'s order, and each
system carries its place's system; :func:`unmarked` lists any repository
without a place (a test holds it at none).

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
- a row carries its picture where the wiki holds one (:mod:`wiki.picture_index`).

An unlisted bare number is an amount and goes through ``{{Numdisplay}}``; a field
whose name says it is a chance or a rate and that ``number_templates.toml`` does
not answer is published as written and reported by :func:`undecided`, because
which template a value takes is the field's property and not a guess.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from functools import cache
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff.changelog.common import ABSENT, PATH
from idleonwikibot.core.diff.changelog.pages import FieldLine, Page, PatchPages, RowLine
from idleonwikibot.core.diff.data import ExportDiff, RepoDiff
from idleonwikibot.core.diff.presentation import style_for, words
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.export.parts import UNBUILT
from idleonwikibot.core.export.run import PROBLEMS
from idleonwikibot.core.logic.run_rule import REFUSED
from idleonwikibot.core.store.archive import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.wiki import changes, curves, numbers
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.part import said, with_breaks
from idleonwikibot.core.wiki.picture_index import PictureIndex, RowPicture
from idleonwikibot.repos import overrides, places
from idleonwikibot.repos.combined import combined_repositories
from idleonwikibot.repos.overrides import placeholder_names
from idleonwikibot.repos.registry import all_repositories
from idleonwikibot.subjects.shared import without_phrases

MODULE = changes.MODULE

#: A problem that means the repository's rows are not the game's: a code fact
#: the extract stage could not read, a rule reading a value nothing binds, or
#: any refused read a repository reported for a row.
BROKEN = re.compile(rf"is not in _customblocks|is not bound|{REFUSED}|{UNBUILT}")

#: A code fact a build could not read, named in a repository's problem.
UNREAD_FACT = re.compile(r"(\w+) is not in _customblocks")

#: A field name that says its value may be a probability.
CHANCE_WORDS = re.compile(r"\b(chance|odds|probability|rate)\b", re.IGNORECASE)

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
    return f"Module:{MODULE}/{changes.wiki_label(build)}/data.json"


def page_text(build: str) -> str:
    """The build's page, whole: one module call."""
    return changes.hub_text(build)


#: A build page whose render passes this many bytes is split by area (the
#: maintainer, 2026-10-23): under the 2,097,152-byte include cap with room
#: for the skin and an editor's additions.
SPLIT_AT = 1_500_000

#: Where a written changelog tree records the areas of a build split by area.
SPLIT_FILE = "split.json"


def area_title(build: str, area: str) -> str:
    """One area's page of a split build: ``Changelog/1.05/Areas/World 7``."""
    return f"{page_title(build)}/Areas/{area}"


#: Rows a part of a system too large for one page draws, of each table
#: (``Module:Changelog``'s ``PART_ROWS``).
PART_ROWS = 25


def unit_title(build: str, area: str, unit: str, part: int = 0) -> str:
    """One system's page of an area too large for one page, or one of its parts."""
    return f"{area_title(build, area)}/{unit}" + (f"/{part}" if part else "")


def unit_text(build: str, area: str, unit: str, parts: int = 0, part: int = 0) -> str:
    call = f"#invoke:{MODULE}|build|{changes.wiki_label(build)}|area={area}|system={unit}"
    if parts:
        call += f"|parts={parts}"
    if part:
        call += f"|part={part}"
    return "{{" + call + "}}\n"


def units_of(area: Mapping[str, Any]) -> list[tuple[str, int]]:
    """An area's parts when drawn a page each, as ``Module:Changelog``'s ``units_of``:
    its systems, or a system named as its area's tables and subsystems; with each
    one's longest row list, which decides how many parts it would take."""

    def longest(node: Any) -> int:
        if isinstance(node, dict):
            here = max((len(node.get(side, [])) for side in ("new", "changed", "removed")), default=0)
            return max([here, *(longest(one) for key in ("tables", "subsystems") for one in node.get(key, []))])
        return 0

    out: list[tuple[str, int]] = []
    for system in area.get("systems", []):
        if system.get("name") == area.get("name"):
            for kid in [*system.get("tables", []), *system.get("subsystems", [])]:
                out.append((str(kid.get("name")), longest(kid)))
        else:
            out.append((str(system.get("name")), longest(system)))
    return out


def split_text(build: str) -> str:
    """A split build's page: its contents and new-on-this-build cards, linking to the area pages."""
    return f"{{{{#invoke:{MODULE}|build|{changes.wiki_label(build)}|areas=pages}}}}\n"


def area_text(build: str, area: str, units_paged: bool = False) -> str:
    more = "|systems=pages" if units_paged else ""
    return f"{{{{#invoke:{MODULE}|build|{changes.wiki_label(build)}|area={area}{more}}}}}\n"


#: How ``Module:Changelog`` loads a build's data page, replaced in a draft measured unsaved.
_DATA_LOAD = "mw.loadJsonData('Module:Changelog/' .. build .. '/data.json')"


def rendered_size(
    wiki: Wiki, build: str, data: str, title: str = "", text: str = "", module: str = ""
) -> int:
    """A page's post-expand bytes with ``data`` as the build's data page: the build
    page, or the page ``title`` holding ``text`` (an area, system or part page).
    Saves nothing.

    With ``module`` (a draft of ``Module:Changelog``), the draft is rendered in
    the live module's place with ``data`` written into it, since a render swaps
    one page only: a page the live module cannot draw yet is measured as the
    draft will draw it.
    """
    title, text = title or page_title(build), text or page_text(build)
    if not module:
        return wiki.include_size(title, text, data_title(build), data, "json")
    if module.count(_DATA_LOAD) != 1:
        raise ValueError("the draft module no longer loads a build's data page as measured")
    draft = module.replace(_DATA_LOAD, "mw.text.jsonDecode([==[" + json.dumps(json.loads(data)) + "]==])")
    return wiki.include_size(title, text, f"Module:{MODULE}", draft, "Scribunto")


#: Where the newest changelog tree keeps the list of every build's page, and its title.
BUILDS_FILE = "builds.json"
BUILDS_TITLE = f"Module:{MODULE}/builds.json"


def _counted(node: Any, counts: dict[str, int]) -> None:
    if isinstance(node, dict):
        if "repository" in node:
            counts["tables"] += 1
            for side in ("new", "changed", "removed"):
                counts[side] += len(node.get(side, []))
            return
        for value in node.values():
            _counted(value, counts)
    elif isinstance(node, list):
        for value in node:
            _counted(value, counts)


def builds(
    exported_root: Path, order: Sequence[str], dates: Mapping[str, str | None] | None = None
) -> dict[str, Any]:
    """Every written build page in build order, with what it changed: ``Module:Changelog/builds.json``.

    ``dates`` is each build's publication day (``core.store.published``: the
    Steam manifest's date, on US Pacific time); a build with none has no date.

    What ``Module:Changelog``'s ``index`` tabulates and ``links`` lists, so a
    year page's box and the index of builds follow each run without an edit.
    """
    found = []
    for label in order:
        root = exported_root / label / "wikitext" / "changes"
        path = root / DATA_FILE
        if not path.is_file():
            continue
        page = json.loads(path.read_text(encoding="utf-8"))
        counts = {"tables": 0, "new": 0, "changed": 0, "removed": 0}
        _counted(page.get("areas", []), counts)
        one = {"build": changes.wiki_label(label), "old": page.get("old", ""), **counts}
        if (dates or {}).get(label):
            one["date"] = (dates or {})[label]
        if (root / SPLIT_FILE).is_file():
            one["areas"] = (_split_record(root) or {}).get("areas", [])
        found.append(one)
    return {"_generated": {"from": found[-1]["build"] if found else ""}, "builds": found}


def write_builds(root: Path, listed: Mapping[str, Any]) -> Path:
    path = root / BUILDS_FILE
    path.write_text(json.dumps(listed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return path


def split(root: Path, areas: list[str], units: Mapping[str, Mapping[str, int]] | None = None) -> None:
    """Record that the tree's build is drawn one page per area, and within each area
    in ``units`` one page per system, a system with parts above 1 in that many parts."""
    record = {"areas": areas, "units": dict(units or {})}
    (root / SPLIT_FILE).write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def _split_record(root: Path) -> dict[str, Any] | None:
    path = root / SPLIT_FILE
    if not path.is_file():
        return None
    found = json.loads(path.read_text(encoding="utf-8"))
    return {"areas": found, "units": {}} if isinstance(found, list) else found


# ----------------------------------------------------------------------
# which repositories publish


@dataclass(frozen=True)
class Marking:
    """The readability rules."""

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
    """Every repository the changelog cannot file: no place, or one
    ``places.toml`` does not list."""
    return places.faults(all_repositories())


@cache
def gameplay() -> frozenset[str]:
    """The repositories the changelog publishes: a gameplay place, and not
    excluded by :func:`never_published`."""
    return frozenset(
        one.__name__
        for one in all_repositories()
        if not never_published(one) and places.place_of(one).gameplay
    )


@cache
def _placed() -> dict[str, places.Placed]:
    """Every registered repository's place, by class name."""
    found: dict[str, places.Placed] = {}
    for one in all_repositories():
        try:
            found[one.__name__] = places.place_of(one)
        except places.PlaceError:
            continue
    return found


def place(slug: str, folder: str = "") -> tuple[str, ...]:
    """A table's place, ``("World 6", "Sneaking", "Jade Emporium")``: the registry's,
    or its export folder's for a repository the registry does not hold."""
    placed = _placed().get(slug)
    if placed is not None:
        return placed.parts
    parts = tuple(one for one in folder.split("/") if one) or ("General",)
    return parts if len(parts) > 1 else (parts[0], parts[0])


def _word(one: str) -> str:
    one = one.lower()
    return one[:-1] if one.endswith("s") else one


def short_name(title: str, at: tuple[str, ...]) -> str:
    """A table's name under its place: the leading words the place already says
    are dropped (``Jade Emporium Order`` under Jade Emporium is ``Order``; a word
    matches its plural), never every word."""
    said = {_word(one) for part in at[1:] for one in part.split()}
    parts = title.split()
    start = 0
    while start < len(parts) - 1 and _word(parts[start]) in said:
        start += 1
    return " ".join(parts[start:])


def places_with_rows(rows: Mapping[str, int]) -> frozenset[tuple[str, ...]]:
    """Every system and subsystem (``(area, system)``, ``(area, system, subsystem)``)
    where some repository, plumbing included, has rows."""
    found: set[tuple[str, ...]] = set()
    for name, placed in _placed().items():
        if rows.get(name):
            found.add(placed.parts[:2])
            found.add(placed.parts[:3])
    return frozenset(found)


def _ordered(names: Iterable[str], order: Iterable[str]) -> list[str]:
    """``names`` in ``order``; one it does not list goes last, in the order met."""
    at = {one: index for index, one in enumerate(order)}
    return sorted(names, key=lambda one: at.get(one, len(at)))


def _node(
    name: str, at: tuple[str, ...], tables: list[dict[str, Any]], existed: frozenset[tuple[str, ...]] | None
) -> dict[str, Any]:
    out: dict[str, Any] = {"name": name}
    if existed is not None and at not in existed:
        out["arrived"] = True
    if tables:
        out["tables"] = sorted(tables, key=lambda one: not one.get("arrived"))
    return out


def _nested(tables: list[dict[str, Any]], existed: frozenset[tuple[str, ...]] | None) -> list[dict[str, Any]]:
    """Tables grouped area -> system -> subsystem, in ``places.toml``'s order.

    A table the newer build brings leads its group. A system or subsystem none of
    whose repositories had rows on the older build is marked ``arrived``;
    ``existed`` is ``None`` where the older build's rows are not known.
    """
    grouped: dict[str, dict[str, dict[str, list[dict[str, Any]]]]] = {}
    for one in tables:
        at = one["place"]
        below = at[2] if len(at) > 2 else ""
        grouped.setdefault(at[0], {}).setdefault(at[1], {}).setdefault(below, []).append(one)
    known = {one.name: one for one in places.areas()}
    out = []
    for area_name in _ordered(grouped, known):
        order = known[area_name].systems if area_name in known else {}
        systems = []
        for system_name in _ordered(grouped[area_name], order):
            under = grouped[area_name][system_name]
            drawn = _node(system_name, (area_name, system_name), under.get("", []), existed)
            subsystems = [
                _node(one, (area_name, system_name, one), under[one], existed)
                for one in _ordered((one for one in under if one), order.get(system_name, ()))
            ]
            if subsystems:
                drawn["subsystems"] = subsystems
            systems.append(drawn)
        out.append({"name": area_name, "systems": systems})
    return out


def held(
    names: Iterable[str],
    old_problems: Mapping[str, Iterable[str]],
    new_problems: Mapping[str, Iterable[str]],
    old_rows: Mapping[str, int],
    new_rows: Mapping[str, int],
    old_label: str,
    new_label: str,
    old_lacks: Callable[[str], bool] = lambda fact: False,
) -> dict[str, str]:
    """Gameplay repositories whose changes are not the game's, each with its reason.

    **A problem on the older build counts only where that build had rows.** A
    system the newer build brings reads code the older one lacks, so its facts
    fail there by nature, and every row it has is news (the Luminous Menagerie
    on 1.23, whose rules 1.22 does not hold).

    **A code fact the older build's code does not hold is new code, not a
    failure** (``old_lacks``: none of the fact's anchors is in that build): the
    repository is compared as each build reads it, and the fields the fact gives
    show as new. A fact whose anchor is there and that still did not read is a
    read failure and holds the repository.

    **A combined repository answers for its sources.** Its row holds every
    source's fields, so a source's problem on a side is the combined
    repository's too: Clamworks Upgrade joins Clamworks Fill, and a fill that
    did not read on 1.22 is not a field the game added on 1.23.

    Args:
        names: The repositories the comparison touched; only gameplay ones are asked about.
        old_problems: Each repository's problems on the older build.
        new_problems: The same on the newer.
        old_rows: Each repository's row count on the older build.
        new_rows: The same on the newer.
        old_lacks: Whether the older build's code holds none of a fact's anchors, by fact name.
    """
    joined = {repo.__name__: [one.__name__ for one in repo.sources()] for repo in combined_repositories()}
    found: dict[str, str] = {}
    for name in sorted(set(names) & gameplay()):
        if not new_rows.get(name):
            found[name] = f"builds no rows on {new_label}"
            continue
        sides = [(new_label, new_problems)]
        # A table the older build could not build at all has no rows there, and
        # is still not new: it is held, never drawn as arriving.
        if old_rows.get(name) or any(
            UNBUILT in one for repo in (name, *joined.get(name, ())) for one in old_problems.get(repo, ())
        ):
            sides.insert(0, (old_label, old_problems))
        for label, problems in sides:
            own = [*problems.get(name, ()), *(one for source in joined.get(name, ()) for one in problems.get(source, ()))]
            broken = [
                one for one in own
                if BROKEN.search(one)
                and not (label == old_label and (fact := UNREAD_FACT.search(one)) and old_lacks(fact.group(1)))
            ]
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
    #: The build's picture index; ``None`` draws no pictures.
    pictures: PictureIndex | None = None
    #: The newer build's names, for an item a value names by its id.
    names: Names = UNRESOLVED
    #: True while drawing a row whose text carries its curve's fill, so the
    #: curve's own fields would only repeat it.
    curve_shown: bool = False

    def picture(self, key: str, row: Any, name: str) -> RowPicture:
        """The row's picture on the wiki, or none: a name already drawn keeps its drawing."""
        if self.pictures is None or "{{" in name:
            return RowPicture()
        return self.pictures.of(self.repository, key) or self.pictures.named(self.repository, name)

    def side(self, value: str, line: FieldLine, which: int, row: Any) -> str:
        """One side of a line as wikitext, or ``""`` for a side that does not exist."""
        if value == ABSENT or value == "":
            return ""
        # A value said whole (a curve's own sentence) is already notation: its
        # braces are not the game text's marks.
        if not (line.subject and line.subject[which] is not None):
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
        return {"name": f"{{{{ItemDisplay|{drawn.item}}}}}", "key": row.key, "fields": fields}
    if drawn.file:
        return {"name": name, "key": row.key, "picture": drawn.file, "fields": fields}
    return {"name": name, "key": row.key, "fields": fields}


def system(
    page: Page,
    repo: RepoDiff,
    undecided: set[str],
    export: Mapping[str, Any] | None = None,
    pictures: PictureIndex | None = None,
    names: Names = UNRESOLVED,
) -> dict[str, Any] | None:
    """One repository's changes as the data page holds them, or ``None`` with none to show.

    Args:
        export: The newer build's data artefact, for a ``name`` rule naming another
            repository's row and for a row's place.
        pictures: The build's picture index, for each row's picture; ``None`` draws none.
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
    tables: int
    #: Builds whose problems were not recorded, so nothing could be held for them.
    unchecked: list[str] = field(default_factory=list)


def data_page(
    pages: PatchPages,
    diff: ExportDiff,
    held_back: Mapping[str, str],
    export: Mapping[str, Any] | None = None,
    pictures: PictureIndex | None = None,
    arrived: frozenset[str] = frozenset(),
    names: Names = UNRESOLVED,
    existed: frozenset[tuple[str, ...]] | None = None,
) -> Built:
    """The build's data page: areas -> systems -> subsystems -> tables, in ``places.toml``'s order.

    Each table is one repository's rows, named without its place's words, with
    its full name (``table``) and its place. A table the newer build brings is
    marked ``arrived`` and leads its group.

    Args:
        pages: The patch as the changelog's pages (whole values, names resolved).
        diff: The data comparison the pages were built from, for whole rows.
        held_back: The repositories :func:`held` holds back.
        arrived: The repositories with no rows on the older build.
        existed: The places with rows on the older build (:func:`places_with_rows`),
            for marking a system the newer build brings; ``None`` marks none.
    """
    repos = {one.name: one for one in diff.repos}
    published = gameplay()
    tables: list[dict[str, Any]] = []
    undecided: set[str] = set()
    for page in pages.data:
        if page.slug not in published or page.slug in held_back or page.slug not in repos:
            continue
        drawn = system(page, repos[page.slug], undecided, export, pictures, names)
        if drawn is None:
            continue
        at = place(page.slug, page.category)
        drawn = {
            **drawn, "name": short_name(page.title, at), "table": page.title, "place": list(at),
            "repository": page.slug,
        }
        if page.slug in arrived:
            drawn["arrived"] = True
        tables.append(drawn)
    return Built(
        page={
            "_generated": {"from": pages.new_version},
            "old": changes.wiki_label(pages.old_version),
            "new": changes.wiki_label(pages.new_version),
            "areas": _nested(tables, existed),
        },
        held=dict(held_back),
        undecided=sorted(undecided),
        tables=len(tables),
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


def write(root: Path, built: Built) -> Path:
    """The data page and the held repositories, into a changelog tree.

    A split an earlier run recorded is removed: whether this page splits is
    measured again.
    """
    root.mkdir(parents=True, exist_ok=True)
    (root / SPLIT_FILE).unlink(missing_ok=True)
    (root / BUILDS_FILE).unlink(missing_ok=True)
    (root / HELD_FILE).write_text(json.dumps(built.held, indent=1) + "\n", encoding="utf-8", newline="\n")
    path = root / DATA_FILE
    path.write_text(json.dumps(built.page, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return path


def written(root: Path, build: str) -> list[tuple[str, str]]:
    """What a changelog tree sends, in order: the data page, then the pages drawing it.

    A build split by area (:data:`SPLIT_FILE`) sends its contents page and one
    page per area.
    """
    path = root / DATA_FILE
    if not path.is_file():
        return []
    data = [(data_title(build), path.read_text(encoding="utf-8"))]
    if (root / BUILDS_FILE).is_file():
        data.append((BUILDS_TITLE, (root / BUILDS_FILE).read_text(encoding="utf-8")))
    record = _split_record(root)
    if record is None:
        return [*data, (page_title(build), page_text(build))]
    pages = [*data, (page_title(build), split_text(build))]
    for area in record["areas"]:
        units = record["units"].get(area)
        pages.append((area_title(build, area), area_text(build, area, units_paged=bool(units))))
        for unit, parts in (units or {}).items():
            pages.append((unit_title(build, area, unit), unit_text(build, area, unit, parts=parts if parts > 1 else 0)))
            if parts > 1:
                pages += [(unit_title(build, area, unit, k), unit_text(build, area, unit, part=k)) for k in range(1, parts + 1)]
    return pages


def held_written(root: Path) -> dict[str, str]:
    """The repositories a written tree held back, or none where it records none."""
    path = root / HELD_FILE
    return dict(json.loads(path.read_text(encoding="utf-8"))) if path.is_file() else {}

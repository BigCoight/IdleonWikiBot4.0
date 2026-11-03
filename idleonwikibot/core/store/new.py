"""What a patch brought, in one directory somebody can open.

The changelog says what *changed*; this says what *arrived* -- the new logic
functions, images, sprites and rows a patch brought, gathered in one place.

Without it, to look at the 79 pictures a patch brought a reader reads a list of
names in the
assets comparison and then went hunting through ``images/``, which holds ~15,000
files under a repository-derived layout. **Every one of those facts was already
computed and none of them was in one place.**

**This is a view and never a second implementation.** Every count comes off the
four comparisons :mod:`store.report` already ran -- the assets diff's ``added``,
the data pages' rows whose kind is ``added``, the logic pages' new rules, the
manifest diff's new sections. If this ever disagrees with the changelog, the
changelog is right and this is a defect.

**"New" means against the previous capture, not against everything**, so the
page says which pair it is a diff of, the way the changelog states its own.

**A picture with no name is still new.** 73 of 1.20c's 79 new assets have no
repository behind them -- 92% of that patch's art -- so a page listing only
named things would hide almost all of it. The internal name is shown wherever
there is no display name: it is unique, and it is what the game's own code calls
the file.

**Sprites are answered, not omitted.** A new monster arrives as a sheet and the
sheet only becomes GIFs if a grid can be derived, so a new one can sit
unresolved and be one override line away. A sheet is one the image export wrote
under ``Enemies/Sprites/`` -- read off that export's own index, not guessed from
the filename -- and whether it produced animations is whether GIFs sit beside
it. 1.20c brought **none**, and that is printed as an answer rather than left as
an empty section.

**The pictures are copies and they are not published.** A directory of copies is
what "go and look" means; a manifest of links into ``images/`` would be cheaper
and every one of those links is dead on GitHub, where ``images/`` is
deliberately untracked. The copies are untracked for the same reason: **the
game's art is not published.** So ``index.md`` and ``new.json`` are what travel,
and they carry every name, count and size. The page says the pictures are local,
because a dead link nobody was warned about is the failure and a stated one is
not.
"""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff.assets import AssetDiff
from idleonwikibot.core.diff.changelog.pages import PatchPages
from idleonwikibot.core.diff.logic import LogicDiff
from idleonwikibot.core.diff.sections import SectionDiff
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.report import Changelog

#: Where this goes: beside that build's `repo/`, `list/`, `ts/`, `logic/`,
#: `images/` and `changelog/`: one capture's output in one directory.
NEW_DIR = "new"

#: The copies, inside it.
PICTURES = "images"

#: What the image export writes its index of asset -> file to.
IMAGE_INDEX = "_index.json"

#: Where the image export puts a monster's sheet. A sheet is one that landed
#: here, read off the export rather than guessed from `sprite-2-` in a filename:
#: `sprite-673-59.png` is a sprite and is scenery, and the export is the only
#: thing that knows which is which.
SHEETS = "Enemies/Sprites/"


@dataclass(frozen=True, slots=True)
class Arrival:
    """One thing a patch brought."""

    #: The internal name, always. Unique, and what the game's own code calls it.
    key: str
    #: The full asset path, where this arrival is one. What both the image
    #: export and the assets comparison are keyed on, so it is what joins them.
    identifier: str = ""
    #: What the game calls it, where a repository has a name for it.
    name: str = ""
    #: The copy, relative to `new/`. Empty when there is no picture to copy.
    picture: str = ""
    size: int = 0
    #: Why there is no picture, where there is none. Said rather than left
    #: blank: "not a picture" and "the export was never run" are different
    #: answers and only one of them is a gap.
    note: str = ""

    @property
    def heading(self) -> str:
        if self.name and self.name != self.key:
            return f"{self.name}  ({self.key})"
        return self.key


@dataclass(frozen=True, slots=True)
class Sheet:
    """One new sprite sheet, and whether a grid could be found for it."""

    key: str
    name: str
    #: GIFs sitting beside the sheet in the image export. Zero means no grid
    #: divided it -- the sheet is here and the animations are not, which is the
    #: case listing only the clean cuts would have hidden.
    animations: int


@dataclass
class Arrivals:
    """Everything one patch brought, gathered from the four comparisons."""

    old_label: str
    new_label: str
    art: list[Arrival] = field(default_factory=list)
    sheets: list[Sheet] = field(default_factory=list)
    #: New rules **in a function that already existed**, as `Function.Rule`.
    #: The rules of a function that arrived whole are counted under
    #: :attr:`functions` instead -- see :func:`markdown`.
    rules: list[str] = field(default_factory=list)
    #: Logic functions that arrived whole, with how many rules each brought.
    functions: list[tuple[str, int]] = field(default_factory=list)
    #: Repository title, then the rows it gained.
    rows: list[tuple[str, list[Arrival]]] = field(default_factory=list)
    sections: list[str] = field(default_factory=list)
    #: Comparisons that could not be made, so a zero here can be told from a
    #: question nobody could answer.
    absent: list[str] = field(default_factory=list)

    @property
    def total(self) -> int:
        return (
            len(self.art)
            + len(self.rules)
            + len(self.functions)
            + len(self.sections)
            + sum(len(rows) for _, rows in self.rows)
        )


def _image_index(exported_root: Path, label: str) -> dict[str, str]:
    """Asset id to the file the image export wrote for it, where it ran."""
    path = exported_root / label / "images" / IMAGE_INDEX
    if not generated_files.exists(path):
        return {}
    payload: dict[str, Any] = json.loads(generated_files.read_bytes(path))
    written: dict[str, str] = payload.get("written", {})
    return written


def _excluded(exported_root: Path, label: str) -> dict[str, str]:
    """Asset id to why the image export left it out, where it ran."""
    path = exported_root / label / "images" / IMAGE_INDEX
    if not generated_files.exists(path):
        return {}
    payload: dict[str, Any] = json.loads(generated_files.read_bytes(path))
    reasons: dict[str, str] = payload.get("excluded", {})
    return reasons


def _stem(identifier: str) -> str:
    """The internal name: the file's own name, without its folder.

    With its suffix, because without one it is not unique -- 1.20c's new scene
    ships as both `scene-161.mbs` and `scene-161.scn`, and a table listing them
    twice under one name is a table saying the same thing twice.
    """
    return identifier.rsplit("/", 1)[-1]


def _gather_art(report: Changelog, exported_root: Path, found: Arrivals) -> set[str]:
    """The pictures the patch added, and the sheets among them.

    Returns:
        The asset ids listed here, so the data section does not list them a
        second time under whichever repository gained a row for each.
    """
    assets = report.result(Artefact.ASSETS)
    if not isinstance(assets, AssetDiff):
        found.absent.append("assets")
        return set()

    seen: set[str] = set()
    written = _image_index(exported_root, report.new.label)
    left_out = _excluded(exported_root, report.new.label)
    for change in assets.added:
        seen.add(change.id)
        where = written.get(change.id, "")
        found.art.append(
            Arrival(
                key=_stem(change.id),
                identifier=change.id,
                name=change.name or "",
                # Named by the internal name rather than by whatever the
                # image export called it: this folder is flat and two of
                # that export's folders can land on one display name.
                picture=f"{PICTURES}/{_stem(change.id)}" if where else "",
                size=change.new_bytes,
                note="" if where else left_out.get(change.id, "not a picture"),
            )
        )
        if where.startswith(SHEETS):
            sheet = generated_files.place(exported_root / report.new.label / "images" / where)
            found.sheets.append(
                Sheet(
                    key=_stem(change.id),
                    name=change.name or "",
                    animations=len(list(sheet.parent.glob(f"{sheet.stem} *.gif"))),
                )
            )
    return seen


def _gather_sections(report: Changelog, found: Arrivals) -> None:
    """The data tables the game started shipping."""
    sections = report.result(Artefact.MANIFEST)
    if isinstance(sections, SectionDiff):
        found.sections = list(sections.added)
    else:
        found.absent.append("sections")


def _gather_logic(report: Changelog, pages: PatchPages, found: Arrivals) -> None:
    """The rules the patch added, split into whole functions and single rules.

    A function that arrived whole is one arrival, not sixty-three. The
    changelog already computed which functions those are and this reads its
    answer: ``new/`` is a view over the comparisons, and deriving the split a
    second time is how the two come to disagree.
    """
    rules = report.result(Artefact.RULES)
    arrived = (
        {one.name: one.rules for one in rules.added_functions}
        if isinstance(rules, LogicDiff)
        else {}
    )
    found.functions = sorted(arrived.items())
    for page in pages.logic:
        if page.title in arrived:
            continue
        found.rules += [
            f"{page.title}.{rule.name}" for rule in page.rules if rule.kind == "added"
        ]


def _gather_rows(pages: PatchPages, seen: set[str], found: Arrivals) -> None:
    """The repository rows the patch added, less the ones the art already lists.

    ``AssetRepo`` gains one row per new picture -- all 79 of 1.20c's -- and they
    are the same 79 the assets comparison found, keyed the same way. Matched on
    the key rather than on the repository's name, so a second repository keyed
    by asset id would be caught by the same rule.
    """
    for page in pages.data:
        gained = [
            Arrival(key=row.key, name=row.title)
            for row in page.rows
            if row.kind == "added" and row.key not in seen
        ]
        if gained:
            found.rows.append((page.title, gained))


def gather(report: Changelog, exported_root: Path) -> Arrivals:
    """What one patch brought, read off the comparisons the report already ran.

    Four readings of the same report, in the order the page prints them. A
    comparison the report could not run is named in ``absent`` rather than
    coming back as an empty list: nothing arriving and nothing being asked are
    different answers.
    """
    found = Arrivals(old_label=report.old.label, new_label=report.new.label)
    # Built once: `pages` rebuilds the whole split each call, and two builds
    # could disagree where one is what the page prints.
    pages = report.pages()
    seen = _gather_art(report, exported_root, found)
    _gather_sections(report, found)
    _gather_logic(report, pages, found)
    _gather_rows(pages, seen, found)
    if report.result(Artefact.DATA) is None:
        found.absent.append("data")
    if report.result(Artefact.RULES) is None:
        found.absent.append("logic")
    return found


def write_new(report: Changelog, exported_root: Path) -> Path:
    """Write ``<exported_root>/<new label>/new/`` and return its index.

    The pictures are copied out of that build's own image export rather than
    unpacked again: the export already resolved every asset to a file, including
    the 73 of 79 nothing has a name for, and copying what it wrote is what makes
    this a view. Where the export was never run there is nothing to copy, and
    the page says so rather than listing pictures that are not there.

    Last run's copies are cleared, for the same reason the changelog clears its
    pages: a picture that arrived in the previous patch must not sit in this
    one's folder saying it is new.
    """
    found = gather(report, exported_root)
    destination = exported_root / report.new.label / NEW_DIR
    pictures = destination / PICTURES
    if pictures.is_dir():
        shutil.rmtree(pictures)
    destination.mkdir(parents=True, exist_ok=True)

    written = _image_index(exported_root, report.new.label)
    source = generated_files.place(exported_root / report.new.label / "images")
    copied = [one for one in found.art if one.picture]
    if copied:
        pictures.mkdir(parents=True, exist_ok=True)
    for one in found.art:
        if not one.picture:
            continue
        origin = source / written[one.identifier]
        if origin.is_file():
            shutil.copy2(origin, destination / one.picture)

    index = destination / "index.md"
    index.write_text(markdown(found), encoding="utf-8")
    (destination / "new.json").write_text(payload(found), encoding="utf-8")
    return index


def payload(found: Arrivals) -> str:
    """The same answers as JSON, for anything that would rather read than parse."""
    return json.dumps(
        {
            "against": found.old_label,
            "version": found.new_label,
            "art": [
                {
                    "key": one.key,
                    "id": one.identifier,
                    "name": one.name,
                    "picture": one.picture,
                    "bytes": one.size,
                    "note": one.note,
                }
                for one in found.art
            ],
            "sheets": [
                {"key": one.key, "name": one.name, "animations": one.animations}
                for one in found.sheets
            ],
            "rules": found.rules,
            "functions": [
                {"name": name, "rules": count} for name, count in found.functions
            ],
            "rows": {title: [one.heading for one in rows] for title, rows in found.rows},
            "sections": found.sections,
            "not_comparable": found.absent,
        },
        indent=2,
    )


def markdown(found: Arrivals) -> str:
    """The page: what arrived, what it is called, and where to look at it."""
    lines = [
        f"# What {found.new_label} brought",
        "",
        f"Against **{found.old_label}**, the capture before it. Everything here "
        f"is read off that comparison; if it disagrees with "
        f"[the changelog](../changelog.md), the changelog is right.",
        "",
    ]
    if found.absent:
        lines += [
            f"**{', '.join(found.absent)} could not be compared**, so a zero "
            f"below is not an answer for {'them' if len(found.absent) > 1 else 'it'}.",
            "",
        ]
    if not found.total:
        # A patch that brought nothing gets a page saying so, not an empty one.
        # "Nothing arrived" and "nobody looked" are different answers, and the
        # line above already says which comparisons could be made.
        return "\n".join(lines + ["Nothing arrived in this patch.", ""])
    lines += _summary(found)
    lines += _art(found)
    lines += _sheets(found)
    lines += _logic(found)
    for title, rows in found.rows:
        lines += [f"## {title}", "", *(f"- {one.heading}" for one in rows), ""]
    lines += _sections(found)
    return "\n".join(lines)


def _logic(found: Arrivals) -> list[str]:
    """New logic, with a whole function kept apart from a rule added to one.

    **A function that arrived whole is one arrival and not sixty-three.**
    `RoyalG` came with 63 rules, and a flat list renders that as 63 bullets
    with nothing saying they are one event -- which buries whatever few rules
    arrived in code that already existed, and those are what a reader who
    already knows the function is here for.
    """
    if not found.functions and not found.rules:
        return []
    lines = ["## Logic", ""]
    if found.functions:
        brought = sum(count for _name, count in found.functions)
        many = len(found.functions) > 1
        lines += [
            f"**{len(found.functions)} whole function{'s' if many else ''}** "
            f"arrived, bringing {brought} rules "
            f"{'between them' if many else 'with it'}.",
            "",
            "| Function | Rules |",
            "| --- | ---: |",
            *(f"| `{name}` | {count} |" for name, count in found.functions),
            "",
        ]
    if found.rules:
        lines += [
            f"**{len(found.rules)} rule{'s' if len(found.rules) > 1 else ''}** "
            f"added to a function that already existed.",
            "",
            *(f"- `{one}`" for one in found.rules),
            "",
        ]
    return lines


def _sections(found: Arrivals) -> list[str]:
    """Sections the bundle gained, printed even when there are none.

    **A new section is the largest thing a patch can bring** -- a table the
    game did not ship before, and what `sections-diff` leads with. Left out
    when empty, a reader has no way to tell a patch that added none from a page
    that does not track them, and this page tracks them.
    """
    lines = ["## Sections the bundle gained", ""]
    if not found.sections:
        return lines + [
            "None. A section is a table the game's own bundle carries; "
            "`sections-diff` is what finds them, and this patch added none.",
            "",
        ]
    return lines + [f"- `{one}`" for one in found.sections] + [""]


def _summary(found: Arrivals) -> list[str]:
    """The counts, first, so the size of a patch is one glance."""
    counts = [
        ("art", len(found.art)),
        ("whole logic functions", len(found.functions)),
        ("logic rules", len(found.rules)),
    ]
    counts += [(title.lower(), len(rows)) for title, rows in found.rows]
    counts.append(("sections", len(found.sections)))
    return [
        "| What | |",
        "| --- | ---: |",
        *(f"| {what} | {count} |" for what, count in counts if count),
        "",
    ]


def _art(found: Arrivals) -> list[str]:
    """Every new picture, by name where there is one and by internal name where not.

    Both columns, always. 73 of 1.20c's 79 have no display name, so a table that
    dropped the internal one would be 73 blank rows.
    """
    if not found.art:
        return []
    named = sum(1 for one in found.art if one.name)
    lines = [
        f"## Art ({len(found.art)})",
        "",
        f"**{named} of {len(found.art)}** have a name a repository knows. The "
        f"rest are shown by the name the game's own code calls the file, which "
        f"is unique.",
        "",
        f"The pictures are copied into `images/` beside this page, in "
        f"`generated/exported/{found.new_label}/new/`. **They are not "
        f"committed**, so the links below resolve on the machine that ran the "
        f"capture and nowhere else -- `exported/latest/` carries this page "
        f"without them.",
        "",
        "| Name | Internal name | Bytes | Picture |",
        "| --- | --- | ---: | --- |",
    ]
    for one in found.art:
        where = f"[open]({one.picture})" if one.picture else f"*{one.note}*"
        lines.append(f"| {one.name or '--'} | `{one.key}` | {one.size:,} | {where} |")
    lines.append("")
    return lines


def _sheets(found: Arrivals) -> list[str]:
    """New sprite sheets, and how many animations each one produced.

    Printed even when there are none. A new monster whose grid cannot be derived
    is one override line away, and a section that appears only when something
    cut cleanly is one that hides exactly the case worth seeing.
    """
    lines = ["## Sprite sheets", ""]
    if not found.sheets:
        lines += [
            "None. A sheet is one the image export placed under "
            "`Enemies/Sprites/`; any other new `sprite-*` picture is scenery or "
            "furniture and is in the table above.",
            "",
        ]
        return lines
    unresolved = [one for one in found.sheets if not one.animations]
    lines += [
        f"**{len(found.sheets)}**, of which **{len(unresolved)}** produced no "
        f"animations -- no grid divides them yet, and an entry in "
        f"`overrides/sprites/sprite_grids.toml` is what releases the cut.",
        "",
        "| Monster | Internal name | Animations |",
        "| --- | --- | ---: |",
    ]
    for one in found.sheets:
        lines.append(f"| {one.name or '--'} | `{one.key}` | {one.animations} |")
    lines.append("")
    return lines

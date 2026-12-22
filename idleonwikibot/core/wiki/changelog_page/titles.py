"""What the changelog's pages are called and hold: titles, the texts drawing a data page, where the files are, and the list of builds."""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any, TypedDict

from pydantic import TypeAdapter

from idleonwikibot.core.store import generated_files
from idleonwikibot.core.wiki import changes
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.models.overrides.archive.former_labels import FormerLabelsFile
from idleonwikibot.repos._core.overrides.files import override_file

MODULE = changes.MODULE


def page_title(build: str) -> str:
    """The build's page: ``Changelog/1.23``."""
    return changes.hub_title(build)


def former_name(build: str) -> str:
    """What the wiki called a build before it was renamed (``0.2.35`` was ``EA2.35``), or ``""``."""
    label = override_file(FormerLabelsFile).labels.get(build)
    return changes.wiki_label(label) if label else ""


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
        root = generated_files.place(exported_root / label / "wikitext" / "changes")
        path = root / DATA_FILE
        if not generated_files.exists(path):
            continue
        page = json.loads(generated_files.read_bytes(path))
        counts = {"tables": 0, "new": 0, "changed": 0, "removed": 0}
        _counted(page.get("areas", []), counts)
        one = {"build": changes.wiki_label(label), "old": page.get("old", ""), **counts}
        if was := former_name(label):
            one["was"] = was
        if (dates or {}).get(label):
            one["date"] = (dates or {})[label]
        if (record := _split_record(root)) is not None:
            one["areas"] = record["areas"]
        found.append(one)
    return {"_generated": {"from": found[-1]["build"] if found else ""}, "builds": found}


def write_builds(root: Path, exported_root: Path, order: Sequence[str], dates: Mapping[str, str | None]) -> Path:
    """The list of every written build page (:func:`builds`), into a changelog tree."""
    path = root / BUILDS_FILE
    listed = builds(exported_root, order, dates)
    path.write_text(json.dumps(listed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return path


class SplitRecord(TypedDict):
    """The areas drawn a page each, and by area the systems that are too, with how many parts each takes."""

    areas: list[str]
    units: dict[str, dict[str, int]]


_SPLIT = TypeAdapter(SplitRecord)


def split(root: Path, areas: list[str], units: Mapping[str, Mapping[str, int]] | None = None) -> None:
    """Record that the tree's build is drawn one page per area, and within each area
    in ``units`` one page per system, a system with parts above 1 in that many parts."""
    record = {"areas": areas, "units": dict(units or {})}
    (root / SPLIT_FILE).write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def _split_record(root: Path) -> SplitRecord | None:
    path = root / SPLIT_FILE
    return _SPLIT.validate_json(path.read_bytes()) if path.is_file() else None


# ----------------------------------------------------------------------
# from two builds to the written page

#: Where a written changelog tree keeps its data page and the held repositories.
DATA_FILE = "data.json"


HELD_FILE = "held.json"

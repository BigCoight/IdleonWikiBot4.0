"""The wiki-side layer holds only shared wiki data: each view has several readers and reads no game data itself.

A view is a join of repositories with wiki overrides (names, titles, pictures, display text) that
more than one page, or the machinery under `core/`, uses. One page's join stays in its subject;
game data is read by repositories, never declared in a view
(`.claude/context/decisions/subject-pipeline.md`, "The wiki-side layer").
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from idleonwikibot.paths import PACKAGE_ROOT

pytestmark = pytest.mark.guard

VIEWS = PACKAGE_ROOT / "views"
#: Declarations that read the game: a repository's work, never a view's.
GAME_READS = re.compile(r"\b(Section|KeyedSection|GroupedSection|PositionalSection|Entries|Single|FactGroups|FactEntries"
                        r"|Combined|Priced|Stepped|Sampled|Tested|Summed)\s*[\[(]")
#: A view a module of `core/` reads serves the machinery; one reader is then enough.
MACHINERY = "core/"


def _views() -> list[Path]:
    return sorted(one for one in VIEWS.rglob("*.py") if one.name not in {"__init__.py", "index.py"})


def _module(path: Path) -> str:
    return "idleonwikibot." + path.relative_to(PACKAGE_ROOT).with_suffix("").as_posix().replace("/", ".")


def _readers(module: str) -> list[str]:
    pattern = re.compile(rf"\b{re.escape(module)}\b|from {re.escape(module.rsplit('.', 1)[0])} import [^\n]*\b{module.rsplit('.', 1)[1]}\b")
    found: list[str] = []
    for one in PACKAGE_ROOT.rglob("*.py"):
        rel = one.relative_to(PACKAGE_ROOT).as_posix()
        if rel.startswith("views/"):
            continue
        if pattern.search(one.read_text(encoding="utf-8")):
            found.append(rel)
    return found


def test_every_view_has_several_readers_or_serves_the_machinery() -> None:
    lonely: dict[str, list[str]] = {}
    for view in _views():
        readers = _readers(_module(view))
        if len(readers) < 2 and not any(one.startswith(MACHINERY) for one in readers):
            lonely[view.relative_to(PACKAGE_ROOT).as_posix()] = readers
    assert not lonely, f"a view with one page reading it belongs in that subject: {lonely}"


def test_no_view_reads_the_game() -> None:
    reading: dict[str, list[str]] = {}
    for view in _views():
        found = sorted({str(match.group(1)) for match in GAME_READS.finditer(view.read_text(encoding="utf-8"))})
        if found:
            reading[view.relative_to(PACKAGE_ROOT).as_posix()] = found
    assert not reading, f"game data is a repository's (repos/, Combined, sections, rules); a view joins it with the wiki: {reading}"

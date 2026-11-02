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
                        r"|Combined|Sampled)\s*[\[(]|\b(Rule)\(\s*[A-Z][A-Z0-9_]*\s*,")
#: A view a module of `core/` reads serves the machinery; one reader is then enough.
MACHINERY = "core/"


def _views() -> list[Path]:
    return sorted(one for one in VIEWS.rglob("*.py") if one.name not in {"__init__.py", "index.py"})


def _module(path: Path) -> str:
    return "idleonwikibot." + path.relative_to(PACKAGE_ROOT).with_suffix("").as_posix().replace("/", ".")


def _texts() -> dict[str, str]:
    """Every module outside ``views/``, by its path."""
    return {rel: one.read_text(encoding="utf-8") for one in PACKAGE_ROOT.rglob("*.py")
            if not (rel := one.relative_to(PACKAGE_ROOT).as_posix()).startswith("views/")}


def _readers(module: str, texts: dict[str, str]) -> list[str]:
    """The modules importing ``module``, directly or through its place's index (which lists every view there)."""
    place, name = module.rsplit(".", 1)
    pattern = re.compile(rf"\b{re.escape(module)}\b|from {re.escape(place)} import [^\n]*\b{name}\b"
                         rf"|\b{re.escape(place)}\.index\b|from {re.escape(place)} import [^\n]*\bindex\b")
    return [rel for rel, text in texts.items() if pattern.search(text)]


@pytest.mark.scan
def test_every_view_has_several_readers_or_serves_the_machinery() -> None:
    lonely: dict[str, list[str]] = {}
    texts = _texts()
    for view in _views():
        readers = _readers(_module(view), texts)
        if len(readers) < 2 and not any(one.startswith(MACHINERY) for one in readers):
            lonely[view.relative_to(PACKAGE_ROOT).as_posix()] = readers
    assert not lonely, f"a view with one page reading it belongs in that subject: {lonely}"


def test_no_view_reads_the_game() -> None:
    reading: dict[str, list[str]] = {}
    for view in _views():
        found = sorted({str(match.group(1) or match.group(2)) for match in GAME_READS.finditer(view.read_text(encoding="utf-8"))})
        if found:
            reading[view.relative_to(PACKAGE_ROOT).as_posix()] = found
    assert not reading, f"game data is a repository's (repos/, Combined, sections, rules); a view joins it with the wiki: {reading}"

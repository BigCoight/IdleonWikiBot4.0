"""The two rules the wiki's data pages are built by.

1. One Python module builds one ``data.json`` page: no title is built by two
   modules, no module builds two pages, and every page builder is listed in
   `data_pages.BUILDERS` or is a `Subject` class, found by discovery.
2. Wiki code reads game data through repositories: no module under
   ``core/wiki/`` or ``subjects/`` calls ``.section(...)``, whether on a
   `Version` or a repository.

Both are read from the source, so they hold without a build extracted.
"""

from __future__ import annotations

import ast
from pathlib import Path

from idleonwikibot.core.wiki import data_pages

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "idleonwikibot"
WIKI = PACKAGE_ROOT / "core" / "wiki"
SUBJECTS = PACKAGE_ROOT / "subjects"

#: The one generic page builder: `Subject.page`, which titles a declared
#: subject's page by its class. The declared subjects are checked by name below.
GENERIC = WIKI / "subject.py"


def _module(path: Path) -> str:
    # A package's own builder (`subjects/world_6/royal_armory/royal_armory/__init__.py`) is named for
    # the package, as its function's `__module__` is.
    parts = path.relative_to(PACKAGE_ROOT.parent).with_suffix("").parts
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def _sources() -> list[tuple[Path, ast.Module]]:
    return [
        (path, ast.parse(path.read_text(encoding="utf-8")))
        for root in (WIKI, SUBJECTS)
        for path in sorted(root.rglob("*.py"))
    ]


def _page_builds() -> list[tuple[str, str, str]]:
    """Every ``DataPage(title=...)`` call: its module, its function, its title."""
    found = []
    for path, tree in _sources():
        if path == GENERIC:
            continue
        for function in ast.walk(tree):
            if not isinstance(function, ast.FunctionDef):
                continue
            for call in ast.walk(function):
                if not (
                    isinstance(call, ast.Call)
                    and isinstance(call.func, ast.Name)
                    and call.func.id == "DataPage"
                ):
                    continue
                title = next(k.value for k in call.keywords if k.arg == "title")
                assert isinstance(title, ast.Constant), (
                    f"{path.name}:{call.lineno} builds a page whose title is not "
                    "written out, so no test can tell which page it is"
                )
                found.append((_module(path), function.name, str(title.value)))
    return found


def _all_pages() -> list[tuple[str, str]]:
    """Every page's module and title: the builders' and the declared subjects'."""
    built = [(module, title) for module, _function, title in _page_builds()]
    return built + [(one.__module__, one.title()) for one in data_pages.declared()]


def test_each_page_title_is_built_by_one_module() -> None:
    by_title: dict[str, list[str]] = {}
    for module, title in _all_pages():
        by_title.setdefault(title, []).append(module)
    shared = {title: modules for title, modules in by_title.items() if len(modules) > 1}
    assert shared == {}, f"titles built in more than one place: {shared}"


def test_each_module_builds_one_page() -> None:
    by_module: dict[str, list[str]] = {}
    for module, title in _all_pages():
        by_module.setdefault(module, []).append(title)
    many = {module: titles for module, titles in by_module.items() if len(titles) > 1}
    assert many == {}, f"modules building more than one page: {many}"


def test_every_page_builder_is_listed() -> None:
    built = {(module, function) for module, function, _title in _page_builds()}
    listed = {(one.__module__, one.__name__) for one in data_pages.BUILDERS}
    assert built - listed == set(), f"not in data_pages.BUILDERS: {sorted(built - listed)}"
    assert listed - built == set(), f"listed but builds no page: {sorted(listed - built)}"
    assert len(data_pages.BUILDERS) == len(listed), "a builder is listed twice"


def test_page_builders_live_under_subjects() -> None:
    outside = [
        module for module, _title in _all_pages()
        if not module.startswith("idleonwikibot.subjects.")
    ]
    assert outside == [], f"pages built outside subjects/: {outside}"


def test_no_wiki_module_reads_a_raw_section() -> None:
    raw = [
        f"{path.relative_to(PACKAGE_ROOT)}:{call.lineno}"
        for path, tree in _sources()
        for call in ast.walk(tree)
        if isinstance(call, ast.Call)
        and isinstance(call.func, ast.Attribute)
        and call.func.attr == "section"
    ]
    assert raw == [], f"raw section reads; read the repository instead: {raw}"

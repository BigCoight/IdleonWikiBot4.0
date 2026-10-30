"""The library catalogues: every shared function and class by the need it answers.

Each file of :data:`CATALOGUES` is written from the modules its needs name: each
public top-level function and class gets one line (name, module, the docstring's
first sentence). A worker reads the files before writing a helper; a test
regenerates them and fails when a file differs. Read-only apart from the files it
writes.
"""

from __future__ import annotations

import ast
from pathlib import Path

from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT

LIBRARY_FILE = REPO_ROOT / "docs" / "library.md"
FACT_LIBRARY_FILE = REPO_ROOT / "docs" / "fact_library.md"

#: Each need and the shared modules that answer it, as paths under the package
#: (``tests/...`` under the repository). A folder stands for its modules. A need
#: is declared once here; the functions under it are read from the modules.
NEEDS: dict[str, tuple[str, ...]] = {
    "Game text and plain text": ("models/_core/types.py", "core/text.py"),
    "Numbers and words on a page": ("core/wiki/numbers.py", "core/wiki/words.py", "models/_core/units.py",
                                    "core/wiki/readouts.py", "core/wiki/cargo_fields.py", "core/wiki/curves.py",
                                    "core/wiki/schedule.py"),
    "Places, worlds and names": (
        "repos/_core/places.py",
        "core/wiki/name_rules.py",
        "core/wiki/shared_names.py",
    ),
    "Pictures and files": (
        "core/wiki/files.py",
        "core/wiki/picture_index.py",
        "core/wiki/asset_files.py",
    ),
    "Declared repositories": ("repos/_core/declared.py", "repos/_core/levelled.py", "repos/_core/grouped.py",
                              "repos/_core/override_joins.py", "repos/_core/fact_groups.py"),
    "Reading a section (which declaration fits: `docs/sections.md`)": (
        "repos/_core/section_kinds.py",
        "repos/_core/declared_sections.py",
        "models/_core/plain_values.py",
        "models/_core/group.py",
    ),
    "Overrides": ("repos/_core/overrides/loader.py",),
    "Models, repositories and subjects": (
        "models/_core/base.py",
        "repos/_core/base.py",
        "repos/_core/registry.py",
    ),
    "Wiki tables": ("core/wiki/subject.py", "core/wiki/sampled.py", "core/wiki/data_page.py", "core/wiki/module_layout.py"),
    "Wiki reads and writes": (
        "core/wiki/client.py",
        "core/wiki/sandbox_write.py",
        "core/wiki/handover.py",
        "core/wiki/pacing.py",
    ),
    "Tests": ("tests/conftest.py",),
}

#: The needs of reading the game's code: its parse tree, the fact shapes, its rules.
FACT_NEEDS: dict[str, tuple[str, ...]] = {
    "Parse-tree nodes and code literals": ("core/extract/nodes.py", "core/extract/code_literals.py"),
    "Fact shapes": ("facts/shapes",),
    "Rules and formulas": ("core/logic/run_rule.py", "core/logic/series.py"),
}

#: Each catalogue file, its title and the needs it lists.
CATALOGUES: dict[Path, tuple[str, dict[str, tuple[str, ...]]]] = {
    LIBRARY_FILE: ("Library", NEEDS),
    FACT_LIBRARY_FILE: ("Fact library", FACT_NEEDS),
}

#: Shapes one fact each uses: not shared, so listed by one line, not by class.
SINGLE_USE = "facts/shapes/one"


def _modules(entry: str) -> list[Path]:
    base = (REPO_ROOT if entry.startswith("tests/") else PACKAGE_ROOT) / entry
    single = PACKAGE_ROOT / SINGLE_USE
    return sorted(one for one in base.rglob("*.py") if not one.is_relative_to(single)) if base.is_dir() else [base]


def _sentence(doc: str | None) -> str:
    """The first sentence of a docstring on one line, without its final stop."""
    if not doc:
        return ""
    text = " ".join(doc.split())
    end = text.find(". ")
    return (text if end < 0 else text[:end]).rstrip(".")


def _public(path: Path) -> list[tuple[str, str, str]]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    found = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef) and not node.name.startswith("_"):
            kind = "class" if isinstance(node, ast.ClassDef) else "def"
            found.append((kind, node.name, _sentence(ast.get_docstring(node))))
    return found


def _dotted(path: Path) -> str:
    base = REPO_ROOT if path.is_relative_to(REPO_ROOT / "tests") else PACKAGE_ROOT
    parts = path.relative_to(base).with_suffix("").parts
    return ".".join(parts[:-1] if parts[-1] == "__init__" else parts)


def render(path: Path = LIBRARY_FILE) -> str:
    """The text of the catalogue file ``path``."""
    title, needs = CATALOGUES[path]
    others = ", ".join(f"`docs/{other.name}`" for other in CATALOGUES if other != path)
    lines = [
        f"# {title}",
        "",
        "What the package already holds, by need. Search this and the other catalogues"
        f" ({others}) before writing a helper:"
        " a copy of one fails the merge review and the tests that name the helper to use."
        " Written by `python -m idleonwikibot library`; a test fails when it is out of date.",
    ]
    for need, entries in needs.items():
        lines += ["", f"## {need}", ""]
        for entry in entries:
            for module_path in _modules(entry):
                module = _dotted(module_path)
                for kind, name, summary in _public(module_path):
                    mark = "class " if kind == "class" else ""
                    lines.append(f"- {mark}`{name}` (`{module}`){': ' + summary if summary else ''}")
            if entry == SINGLE_USE.rsplit("/", 1)[0]:
                lines.append(f"- `{_dotted(PACKAGE_ROOT / SINGLE_USE / '__init__.py')}`: a shape one fact uses, by that fact's name; not shared")
    return "\n".join(lines) + "\n"


def write() -> dict[Path, int]:
    """Write every catalogue and return each file's number of lines."""
    written = {}
    for path in CATALOGUES:
        text = render(path)
        path.write_text(text, encoding="utf-8", newline="\n")
        written[path] = len(text.splitlines())
    return written

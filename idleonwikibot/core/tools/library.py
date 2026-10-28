"""The library catalogue: every shared function and class by the need it answers.

``docs/library.md`` is written from the modules named in :data:`NEEDS`: each public
top-level function and class gets one line (name, module, the docstring's first
sentence). A worker reads the file before writing a helper; a test regenerates it
and fails when the file differs. Read-only apart from the one file it writes.
"""

from __future__ import annotations

import ast
from pathlib import Path

from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT

LIBRARY_FILE = REPO_ROOT / "docs" / "library.md"

#: Each need and the shared modules that answer it, as paths under the package
#: (``tests/...`` under the repository). A folder stands for its modules. A need
#: is declared once here; the functions under it are read from the modules.
NEEDS: dict[str, tuple[str, ...]] = {
    "Game text and plain text": ("models/_core/types.py", "core/text.py"),
    "Numbers and words on a page": ("core/wiki/numbers.py", "core/wiki/words.py"),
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
    "Parse-tree nodes and code literals": ("core/extract/nodes.py", "core/extract/code_literals.py"),
    "Fact shapes": ("facts/shapes",),
    "Rules and formulas": ("core/logic/run_rule.py",),
    "Declared repositories": ("repos/_core/declared.py",),
    "Overrides": ("repos/_core/overrides/loader.py",),
    "Models, repositories and subjects": (
        "models/_core/base.py",
        "repos/_core/base.py",
        "repos/_core/registry.py",
        "subjects/_core/shared.py",
    ),
    "Wiki tables": ("core/wiki/subject.py", "core/wiki/data_page.py", "core/wiki/module_layout.py"),
    "Wiki reads and writes": (
        "core/wiki/client.py",
        "core/wiki/sandbox_write.py",
        "core/wiki/handover.py",
        "core/wiki/pacing.py",
    ),
    "Tests": ("tests/conftest.py",),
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


def render(needs: dict[str, tuple[str, ...]] = NEEDS) -> str:
    """The text of ``docs/library.md`` for ``needs``."""
    lines = [
        "# Library",
        "",
        "What the package already holds, by need. Search this before writing a helper:"
        " a copy of one fails the merge review and the tests that name the helper to use."
        " Written by `python -m idleonwikibot library`; a test fails when it is out of date.",
    ]
    for need, entries in needs.items():
        lines += ["", f"## {need}", ""]
        for entry in entries:
            for path in _modules(entry):
                module = _dotted(path)
                for kind, name, summary in _public(path):
                    mark = "class " if kind == "class" else ""
                    lines.append(f"- {mark}`{name}` (`{module}`){': ' + summary if summary else ''}")
            if entry == SINGLE_USE.rsplit("/", 1)[0]:
                lines.append(f"- `{_dotted(PACKAGE_ROOT / SINGLE_USE / '__init__.py')}`: a shape one fact uses, by that fact's name; not shared")
    return "\n".join(lines) + "\n"


def write(path: Path = LIBRARY_FILE) -> int:
    """Write the catalogue to ``path`` and return its number of lines."""
    text = render()
    path.write_text(text, encoding="utf-8", newline="\n")
    return len(text.splitlines())

"""What a change reaches: the files it changed, and the test files that import a changed module.

A worker's loop (``check``) runs ruff and mypy on the changed files and only the tests that import
what changed, read from each test file's own imports (an import inside a test counts), so a change
to one repository runs that repository's tests, not the suite.
"""

from __future__ import annotations

import ast
import subprocess
from collections.abc import Iterable
from pathlib import Path

from idleonwikibot.paths import REPO_ROOT

#: The folder of the test files.
TESTS = REPO_ROOT / "tests"


def _git(*args: str) -> list[str]:
    done = subprocess.run(["git", *args], cwd=REPO_ROOT, capture_output=True, text=True, check=True)
    return [line for line in done.stdout.splitlines() if line]


def changed_files(base: str = "main") -> list[str]:
    """Every file changed since ``base`` (committed or not) and every new file, by its path in the repository."""
    found = {*_git("diff", "--name-only", f"{base}...HEAD"), *_git("diff", "--name-only", "HEAD"),
             *_git("ls-files", "--others", "--exclude-standard")}
    return sorted(path for path in found if (REPO_ROOT / path).is_file())


def module_of(path: str) -> str | None:
    """The module a package file is (``idleonwikibot.core.wiki.blocks``), or None for any other file."""
    parts = Path(path).with_suffix("").parts
    if not path.endswith(".py") or not parts or parts[0] != "idleonwikibot":
        return None
    return ".".join(parts[:-1] if parts[-1] == "__init__" else parts)


def imported(source: str) -> set[str]:
    """Every module a file imports, a ``from`` import's names counted as modules too."""
    found: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found |= {one.name for one in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.add(node.module)
            found |= {f"{node.module}.{one.name}" for one in node.names}
    return found


def tests_reaching(paths: Iterable[str]) -> list[str]:
    """The test files a change to ``paths`` reaches: those changed, and those importing a changed module."""
    changed = list(paths)
    modules = {module for path in changed if (module := module_of(path)) is not None}
    out = {path for path in changed if path.startswith("tests/test_") and path.endswith(".py")}
    for test in sorted(TESTS.glob("test_*.py")):
        if modules & imported(test.read_text(encoding="utf-8")):
            out.add(test.relative_to(REPO_ROOT).as_posix())
    return sorted(out)

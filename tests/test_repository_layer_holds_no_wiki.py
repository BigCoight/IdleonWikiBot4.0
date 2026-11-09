"""The repository layer holds what the game says, and no wiki data.

1. No module under ``repos/`` or ``models/`` imports ``idleonwikibot.core.wiki``.
2. No string in the 1.22 repository export contains ``[[`` or ``{{``.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot import paths

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "idleonwikibot"
WIKI = "idleonwikibot.core.wiki"
EXPORT = paths.reading(paths.EXPORTED_ROOT / "1.22" / "repo")


def _imports(tree: ast.Module) -> list[str]:
    names: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names += [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            names.append(node.module)
    return names


def test_no_repository_or_model_imports_the_wiki() -> None:
    offenders = [
        str(path.relative_to(PACKAGE))
        for folder in ("repos", "models")
        for path in sorted((PACKAGE / folder).rglob("*.py"))
        if any(
            name == WIKI or name.startswith(WIKI + ".")
            for name in _imports(ast.parse(path.read_text(encoding="utf-8")))
        )
    ]
    assert offenders == []


def _strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for one in value.values() for s in _strings(one)]
    if isinstance(value, list):
        return [s for one in value for s in _strings(one)]
    return []


@pytest.mark.archive
def test_the_exported_repositories_hold_no_wikitext() -> None:
    if not EXPORT.is_dir():
        pytest.skip("1.22 is not exported here")
    offenders = sorted({
        f"{path.relative_to(EXPORT)}: {text[:60]}"
        for path in EXPORT.rglob("*.json")
        for text in _strings(json.loads(path.read_text(encoding="utf-8")))
        if "[[" in text or "{{" in text
    })
    assert offenders == []

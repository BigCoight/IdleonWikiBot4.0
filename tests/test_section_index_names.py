"""A repository reads its section entries by name; every name it asks for is recorded once."""

from __future__ import annotations

import ast

import pytest

from idleonwikibot import paths
from idleonwikibot.repos._core import overrides


def _asked() -> list[tuple[str, str, str]]:
    asked: list[tuple[str, str, str]] = []
    for file in sorted(paths.PACKAGE_ROOT.rglob("*.py")):
        source = file.read_text(encoding="utf-8")
        if "section_index" not in source:
            continue
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, ast.Call) and getattr(node.func, "id", "") in (
                "section_index",
                "section_indexes",
            ):
                texts = [a.value for a in node.args if isinstance(a, ast.Constant)]
                asked += [(file.name, str(texts[0]), str(one)) for one in texts[1:]]
    return asked


def test_every_name_a_repository_asks_for_is_recorded_once() -> None:
    asked = _asked()
    assert asked
    for file, section, name in asked:
        assert overrides.section_index(section, name) >= 0, (file, section, name)


def test_a_name_that_is_not_recorded_is_refused() -> None:
    with pytest.raises(KeyError):
        overrides.section_index("HolesInfo", "NoSuchEntry")

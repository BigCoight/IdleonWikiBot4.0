"""The guard scan reads each file once: its facts are right and a second scan reuses the cache."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.tools.checks import scan

SOURCE = '''"""Doc."""
from __future__ import annotations

from typing import Any


def one(x: Any) -> int:
    """Doc."""
    print(x)
    try:
        return _call(x)
    except Exception:
        return 0


class Thing:
    def method(self) -> None:
        self.client._call("x")
'''


def test_facts_count_what_the_guards_hold() -> None:
    facts = scan.facts_of("core/thing.py", SOURCE)
    assert (facts.prints, facts.broad_excepts, facts.raw_calls, facts.any_uses) == (1, 1, 1, 1)
    assert [(one.name, one.span) for one in facts.functions] == [("one", 7), ("method", 2)]
    assert {"print", "_call", "x"} <= facts.names
    assert facts.length == facts.lines - 3
    assert len(facts.docstrings) == 2


def test_a_relative_import_is_resolved_to_its_module() -> None:
    facts = scan.facts_of("core/tools/one.py", "from . import two\nfrom ..wiki import client\n")
    assert [module for module, _names in facts.imports] == ["idleonwikibot.core.tools", "idleonwikibot.core.wiki"]


def test_a_second_scan_reads_the_cache(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(scan, "CACHE_FOLDER", tmp_path / "cache")
    root = tmp_path / "pkg"
    root.mkdir()
    (root / "a.py").write_text(SOURCE, encoding="utf-8")
    (root / "b.py").write_text("X = 1", encoding="utf-8")
    (root / "c.py").write_text("Y = 1", encoding="utf-8")
    first = scan.scan.__wrapped__(root)

    def refuse(rel: str, text: str) -> None:
        raise AssertionError("parsed again")

    monkeypatch.setattr(scan, "facts_of", refuse)
    assert scan.scan.__wrapped__(root)[0].facts == first[0].facts
    (root / "a.py").write_text(SOURCE + "\n\ndef two() -> None:\n    pass\n", encoding="utf-8")
    with pytest.raises(AssertionError):
        scan.scan.__wrapped__(root)

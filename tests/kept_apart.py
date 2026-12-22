"""Every test keeps its own work: none reads or pushes out what the checkout keeps between runs."""

from __future__ import annotations

import pytest


@pytest.fixture(autouse=True)
def _kept_work_is_the_tests_own(monkeypatch: pytest.MonkeyPatch, tmp_path_factory: pytest.TempPathFactory) -> None:
    """A test's builds neither read nor push out the facts and stages the checkout keeps."""
    from idleonwikibot.core.coverage import column_reads
    from idleonwikibot.core.export import kept_repositories
    from idleonwikibot.core.extract import kept_facts
    from idleonwikibot.core.sprites import kept_gifs
    from idleonwikibot.core.store import kept_outputs
    from idleonwikibot.core.wiki import page_build

    kept = tmp_path_factory.getbasetemp() / "kept"
    monkeypatch.setattr(kept_facts, "KEPT", kept / "facts")
    monkeypatch.setattr(kept_outputs, "KEPT", kept / "stages")
    monkeypatch.setattr(kept_gifs, "KEPT", kept / "gifs")
    monkeypatch.setattr(kept_repositories, "KEPT", kept / "built")
    monkeypatch.setattr(page_build, "KEPT", kept / "pages")
    monkeypatch.setattr(column_reads, "KEPT", kept / "column-reads")

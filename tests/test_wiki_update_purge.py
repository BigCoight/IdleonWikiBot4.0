"""A data send purges only the readers its changed rows reach, never every reader of the page."""

from __future__ import annotations

from types import SimpleNamespace

from idleonwikibot.core.cli import wiki_update


class _Wiki:
    def __init__(self) -> None:
        self.purged: list[str] = []
        self.saved: list[str] = []

    def embedded_in(self, title: str, namespace: str | None = None) -> list[str]:
        return []

    def revisions(self, titles):
        return {title: SimpleNamespace(revid=1) for title in titles}

    def edit(self, title, text, summary, content_model="", force=False) -> bool:
        self.saved.append(title)
        return True

    def stored_by(self, module: str) -> list[str]:
        return []

    def purge(self, titles) -> int:
        self.purged.extend(titles)
        return len(titles)


def test_a_send_purges_only_the_pages_its_changed_rows_reach(monkeypatch) -> None:
    every = [f"Item {n}" for n in range(3000)]
    monkeypatch.setattr(wiki_update.data_tables, "filled_by_data_page", lambda: {})
    monkeypatch.setattr(wiki_update.reader_pages, "readers_of", lambda wiki, title, filled, lookups=None: every)
    monkeypatch.setattr(wiki_update, "_readers_to_check", lambda wiki, entry, readers, system, scan_all: ["Item 7"])
    monkeypatch.setattr(wiki_update.update_checks, "would_break", lambda wiki, page, checked: {})
    monkeypatch.setattr(wiki_update.update_checks, "scan", lambda wiki, checked: {})
    page = SimpleNamespace(title="Module:ItemSource/data.json", text="{}", content_model="json")
    entry = SimpleNamespace(page=page, live=SimpleNamespace(revid=1, text="{}"))
    wiki = _Wiki()
    assert wiki_update.send_pages(wiki, [entry], "1.24", scan_all=False) == 0
    assert wiki.saved == ["Module:ItemSource/data.json"]
    assert wiki.purged == ["Item 7"]


def test_readers_are_walked_once_per_run() -> None:
    from idleonwikibot.core.wiki import readers

    class Counting:
        def __init__(self) -> None:
            self.asked: list[str] = []
            self.pages = {"Module:A/data.json": ["Template:Box"], "Module:B/data.json": ["Template:Box"],
                          "Template:Box": [f"Item {n}" for n in range(50)]}

        def embedded_in(self, title: str, namespace: str | None = None) -> list[str]:
            self.asked.append(title)
            return self.pages.get(title, [])

    wiki = Counting()
    lookups = readers.Lookups(wiki)
    first = readers.readers_of(wiki, "Module:A/data.json", (), lookups)
    second = readers.readers_of(wiki, "Module:B/data.json", (), lookups)
    assert first == second and len(first) == 50
    assert wiki.asked.count("Template:Box") == 1

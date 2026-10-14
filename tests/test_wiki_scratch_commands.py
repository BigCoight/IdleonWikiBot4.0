"""The sandbox writer, the purge command, the checks and the help index.

The wiki is faked: queries are answered from fields and every write is recorded.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.wiki import (
    card_check,
    help_check,
    help_index,
    maintenance,
    sandbox_write,
)
from idleonwikibot.core.wiki.client import Refused, Wiki, WikiError
from idleonwikibot.core.wiki.ledger import Ledger

ACCOUNT = "Maintainer"
PREFIX = f"User:{ACCOUNT}/sandbox/"


@dataclass
class FakeWiki(Wiki):
    """A logged-in wiki: ``pages`` is title -> (author, text); writes land in ``sent``."""

    pages: dict[str, tuple[str, str]] = field(default_factory=dict)
    embedding: list[str] = field(default_factory=list)
    rows: list[str] = field(default_factory=list)
    sent: list[dict[str, str]] = field(default_factory=list)
    fail_edits: int = 0
    fail_with: str = "DBQueryError"

    def __post_init__(self) -> None:
        self.account = ACCOUNT
        self._token = "t"
        self.ledger = Ledger(None)

    def _call(self, data: dict[str, str], post: bool = False, upload: Any = None) -> dict[str, Any]:
        if post:
            self.sent.append(data)
            if data["action"] == "edit":
                if self.fail_edits:
                    self.fail_edits -= 1
                    raise WikiError(self.fail_with)
                new = data["title"] not in self.pages
                self.pages[data["title"]] = (ACCOUNT, data["text"])
                return {"edit": {"result": "Success", "title": data["title"], "newrevid": 5, **({"new": ""} if new else {})}}
            return {"purge": [{"title": t, "purged": ""} for t in data["titles"].split("|")]}
        if data.get("list") == "embeddedin":
            return {"query": {"embeddedin": [{"title": t} for t in self.embedding]}}
        if data.get("action") == "cargoquery":
            return {"cargoquery": [{"title": {"Page": t}} for t in self.rows]}
        if data.get("prop") == "revisions":
            out = {}
            for i, t in enumerate(data["titles"].split("|")):
                if t in self.pages:
                    user, text = self.pages[t]
                    out[str(i)] = {"title": t, "revisions": [{"revid": 1, "user": user, "slots": {"main": {"*": text}}}]}
                else:
                    out[str(-i - 1)] = {"title": t, "missing": ""}
            return {"query": {"pages": out}}
        raise AssertionError(data)


def fake(**fields: Any) -> FakeWiki:
    return FakeWiki("https://wiki.invalid/api.php", **fields)


@pytest.fixture(autouse=True)
def _no_sleep(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("time.sleep", lambda _s: None)


def test_split_pairs_and_titles() -> None:
    assert sandbox_write.split_pairs(["Pet Mart=a b.wiki"]) == {"Pet Mart": Path("a b.wiki")}
    with pytest.raises(Refused):
        sandbox_write.split_pairs(["no equals"])
    assert sandbox_write.full_title(PREFIX, "Pet Mart/History") == PREFIX + "Pet Mart/History"
    assert sandbox_write.full_title(PREFIX, PREFIX + "X") == PREFIX + "X"
    for bad in ("", "../Tournament", "/x", "Pet/../x"):
        with pytest.raises(Refused):
            sandbox_write.full_title(PREFIX, bad)


def test_plan_lists_new_and_replaced_and_writes_nothing(tmp_path: Path) -> None:
    (tmp_path / "a.wiki").write_text("alpha", encoding="utf-8")
    (tmp_path / "b.wiki").write_text("beta", encoding="utf-8")
    wiki = fake(pages={PREFIX + "B": ("Someone", "old")})
    got = sandbox_write.plan(wiki, {"A": tmp_path / "a.wiki", "B": tmp_path / "b.wiki"})
    assert [(w.title, w.state) for w in got] == [
        (PREFIX + "A", "new"), (PREFIX + "B", "replaces the page by Someone")]
    assert wiki.sent == []


def test_plan_refuses_a_missing_file(tmp_path: Path) -> None:
    with pytest.raises(Refused):
        sandbox_write.plan(fake(), {"A": tmp_path / "none.wiki"})


def test_save_checks_the_revision_and_records_a_new_page() -> None:
    wiki = fake()
    assert sandbox_write.save(wiki, sandbox_write.Write(PREFIX + "A", "x", "new"))
    assert wiki.pages[PREFIX + "A"][1] == "x"
    assert wiki.ledger_of_pages().get(PREFIX + "A") is not None


def test_save_retries_once_on_a_database_error_then_stops() -> None:
    one = sandbox_write.Write(PREFIX + "A", "x", "new")
    wiki = fake(fail_edits=1)
    assert sandbox_write.save(wiki, one)
    assert len([s for s in wiki.sent if s["action"] == "edit"]) == 2  # one refused, one saved
    with pytest.raises(WikiError):
        sandbox_write.save(fake(fail_edits=2), one)
    with pytest.raises(WikiError):
        sandbox_write.save(fake(fail_edits=1, fail_with="other"), one)


def test_unstored_keeps_pages_without_rows() -> None:
    wiki = fake(embedding=["B", "A", "C"], rows=["A"])
    assert maintenance.unstored(wiki, "Template:S", "T", "0") == (["B", "C"], 3)


def test_purge_and_null_edit() -> None:
    wiki = fake(pages={"A": (ACCOUNT, "text"), "B": (ACCOUNT, "more")})
    said: list[str] = []
    assert maintenance.purge(wiki, ["A", "B"], said.append) == (2, 0)
    done, failed = maintenance.null_edit(wiki, ["A", "B", "Missing"], said.append)
    assert (done, failed) == (2, [])
    edits = [s for s in wiki.sent if s["action"] == "edit"]
    assert [(e["title"], e["text"], e["summary"]) for e in edits] == [("A", "text", ""), ("B", "more", "")]


def test_help_index_rows_keep_the_file_head(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    file = tmp_path / "Notes.wiki"
    file.write_text(f"intro\n{help_index.HEAD}|-\n| old\n|}}\n", encoding="utf-8")
    monkeypatch.setattr(help_index, "FILE", file)
    help_index.write("|-\n| new\n")
    assert file.read_text(encoding="utf-8") == f"intro\n{help_index.HEAD}|-\n| new\n|}}\n"


def test_card_check_finds_a_quantity_after_its_item() -> None:
    card = '<div class="gt-item"><a href="/x">Crimson String</a> 1<br></div>'
    assert [k for k, _ in card_check.check_card(card)] == ["quantity"]
    assert card_check.check_card('<div class="gt-item"><a href="/x">Rope</a><br></div>') == []


def test_help_check_reads_documented_names() -> None:
    assert help_check.names("<code>a</code>, <code>b</code> text") == ["a", "b"]

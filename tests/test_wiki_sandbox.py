"""The sandbox survey: every page listed, each refusal marked, the ledger back-filled."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.wiki import sandbox
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.ledger import Entry, Ledger

ACCOUNT = "Maintainer"
ROOT = f"User:{ACCOUNT}/sandbox"

#: A revision the bot saved, and one saved from the browser.
BOT = {"revid": 10, "user": ACCOUNT, "comment": "Draft for review", "timestamp": "2026-01-02T03:04:05Z"}
HAND = {"revid": 11, "user": ACCOUNT, "comment": "", "timestamp": "2026-02-02T03:04:05Z"}
OTHER = {"revid": 12, "user": "Kiokurashi", "comment": "fix", "timestamp": "2026-03-02T03:04:05Z"}


@dataclass
class SandboxWiki(Wiki):
    """Answers the survey's queries from its fields; refuses every write."""

    records: dict[str, dict[str, Any]] = field(default_factory=dict)
    histories: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    cargo: dict[str, list[str]] = field(default_factory=dict)

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        assert not post and upload is None, "the survey wrote to the wiki"
        if data["action"] == "cargotables":
            return {"cargotables": sorted(self.cargo)}
        if data["action"] == "cargoquery":
            pages = self.cargo[data["tables"]]
            return {"cargoquery": [{"title": {"page": page}} for page in pages]}
        if data.get("list") == "allpages":
            ns = int(data["apnamespace"])
            found = [{"title": t} for t, r in self.records.items() if r["ns"] == ns]
            return {"query": {"allpages": found}}
        titles = data["titles"].split("|")
        if data.get("prop") == "revisions":
            return {"query": {"pages": {"1": {"title": titles[0], "revisions": self.histories[titles[0]]}}}}
        return {"query": {"pages": {str(i): self.records[t] for i, t in enumerate(titles)}}}


def _record(title: str, ns: int = 2, **extra: Any) -> dict[str, Any]:
    return {"title": title, "ns": ns, "length": 120, "revisions": [BOT], **extra}


def _wiki() -> SandboxWiki:
    records = {
        ROOT: _record(ROOT),
        f"{ROOT}/Old": _record(f"{ROOT}/Old"),
        f"{ROOT}/quests": _record(f"{ROOT}/quests"),
        f"{ROOT}/Shared": _record(f"{ROOT}/Shared"),
        f"{ROOT}/Hand": _record(f"{ROOT}/Hand"),
        f"{ROOT}/Fishing": _record(
            f"{ROOT}/Fishing", linkshere=[{"title": "User:Wekhter/sandbox"}]
        ),
        f"{ROOT}/Part": _record(f"{ROOT}/Part", transcludedin=[{"title": f"{ROOT}/Whole"}]),
        f"User:{ACCOUNT}/common.js": _record(f"User:{ACCOUNT}/common.js"),
        "Module:Arcade/sandbox": _record("Module:Arcade/sandbox", 828),
        "Module:Arcade": _record("Module:Arcade", 828),
        "Template:Test": _record("Template:Test", 10),
        "Template:Gem Shop/test": _record("Template:Gem Shop/test", 10),
    }
    histories = {title: [BOT] for title in records}
    histories[f"{ROOT}/Shared"] = [BOT, OTHER]
    histories[f"{ROOT}/Hand"] = [BOT, HAND]
    wiki = SandboxWiki(
        "https://example.invalid/api.php",
        records=records,
        histories=histories,
        cargo={"NormalDropTables": [f"{ROOT}/Fishing"] * 14, "Other": []},
    )
    wiki.account = ACCOUNT
    return wiki


def _ledger(*titles: str) -> Ledger:
    return Ledger(None, {t: Entry(t, 10, "Draft for review", "test") for t in titles})


def _survey(ledger: Ledger | None = None) -> list[sandbox.SandboxPage]:
    wiki = _wiki()
    return sandbox.survey(wiki, ledger if ledger is not None else _ledger(*wiki.records))


def test_every_sandbox_is_listed_and_no_other_page() -> None:
    titles = {page.title for page in _survey()}
    assert "Module:Arcade/sandbox" in titles
    assert "Template:Gem Shop/test" in titles
    assert "Template:Test" not in titles  # not named */sandbox or */test
    assert "Module:Arcade" not in titles
    assert ROOT in titles


def test_each_refusal_is_marked_and_the_rest_may_go() -> None:
    status = {page.title: page.status for page in _survey()}
    assert status[ROOT] == "kept, never deleted"
    assert status[f"User:{ACCOUNT}/common.js"] == "kept, never deleted"
    assert status[f"{ROOT}/Old"] == "may be deleted"
    assert "Kiokurashi" in status[f"{ROOT}/Shared"]
    assert "no bot summary" in status[f"{ROOT}/Hand"]
    assert "Wekhter" in status[f"{ROOT}/Fishing"]
    assert "Whole" in status[f"{ROOT}/Part"]
    assert status["Module:Arcade/sandbox"] == "may be deleted"
    assert status["Template:Gem Shop/test"] == "may be deleted"


def test_a_page_outside_the_ledger_is_refused() -> None:
    pages = {page.title: page for page in _survey(_ledger())}
    assert "not in the ledger" in pages[f"{ROOT}/Old"].status


def test_cargo_rows_are_shown() -> None:
    # Deleting a page that calls a store template removes its rows, so the
    # count is shown before anybody chooses.
    pages = {page.title: page for page in _survey()}
    assert pages[f"{ROOT}/Fishing"].cargo == {"NormalDropTables": 14}


def test_a_named_page_the_client_refuses_is_marked_apart() -> None:
    text = sandbox.render(_survey(), {f"{ROOT}/Old", f"{ROOT}/Hand"})
    marks = {}
    for line in text.splitlines()[1:]:
        marks[line.split(" -- ")[0].split()[-1]] = line[:2]
    assert marks[f"{ROOT}/Old"] == "D "
    assert marks[f"{ROOT}/Hand"] == "! "
    assert marks[f"{ROOT}/Fishing"] == "  "


def test_the_back_fill_enters_only_pages_every_revision_of_which_is_the_bots() -> None:
    pages = _survey(_ledger())
    added = {e.title: e for e in sandbox.backfill(pages, _ledger(), ACCOUNT, {f"{ROOT}/Old": "x.py"})}
    assert f"{ROOT}/Old" in added
    assert added[f"{ROOT}/Old"].how == "named in x.py"
    assert added[f"{ROOT}/Old"].revid == 10
    assert added[f"{ROOT}/Part"].how == "edit summaries"
    # Another editor, a browser edit and the maintainer's own page stay out.
    assert f"{ROOT}/Shared" not in added
    assert f"{ROOT}/Hand" not in added
    assert f"User:{ACCOUNT}/common.js" not in added
    assert ROOT not in added


def test_the_back_fill_leaves_a_page_already_in_the_ledger_alone() -> None:
    pages = _survey(_ledger())
    held = _ledger(f"{ROOT}/Old")
    assert f"{ROOT}/Old" not in {e.title for e in sandbox.backfill(pages, held, ACCOUNT, {})}


def test_the_ledger_is_saved_and_read_back(tmp_path: Path) -> None:
    path = tmp_path / "bot.json"
    ledger = Ledger(path)
    ledger.record(Entry("Module:X/sandbox", 5, "Draft", "created by the bot"))
    again = Ledger.load(path)
    assert again.get("Module:X/sandbox") == Entry("Module:X/sandbox", 5, "Draft", "created by the bot")
    assert again.get("Module:X/sandbox".replace(":", "_", 0)) is not None


def test_the_repository_evidence_names_the_first_file_that_mentions_a_page(tmp_path: Path) -> None:
    (tmp_path / ".claude").mkdir()
    (tmp_path / ".claude" / "make.py").write_text("write('User:Maintainer/sandbox/Old Page')")
    found = sandbox.repo_evidence(
        [f"{ROOT}/Old Page", f"{ROOT}/Other Page"], tmp_path
    )
    assert found == {f"{ROOT}/Old Page": ".claude/make.py"}


class _Editing(Wiki):
    """Answers every edit as the wiki does, new or not."""

    new = True

    def read(self, title: str) -> str | None:
        # The live text an edit compares against before saving: never the text written here.
        return None if self.new else "before"

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        result: dict[str, Any] = {"result": "Success", "title": data["title"], "newrevid": 77}
        if self.new:
            result["new"] = ""
        return {"edit": result}


def test_a_page_the_bot_creates_is_entered_in_the_ledger() -> None:
    wiki = _Editing("https://example.invalid/api.php")
    wiki._token = "t"
    wiki.ledger = Ledger(None)
    wiki.edit("Module:New/sandbox", "x", "Draft of the new module")
    assert wiki.ledger.get("Module:New/sandbox") == Entry(
        "Module:New/sandbox", 77, "Draft of the new module", "created by the bot"
    )


def test_an_edit_of_an_existing_page_enters_nothing() -> None:
    wiki = _Editing("https://example.invalid/api.php")
    wiki._token = "t"
    wiki.new = False
    wiki.ledger = Ledger(None)
    wiki.edit("Module:Old", "x", "Change")
    assert wiki.ledger.entries == {}

"""The client's own limits on uploads and deletions.

Every refusal here is enforced in the client, before anything is sent, so these
tests answer the wiki's queries from a dictionary and fail if a write is posted
when it should not be.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import Any

import pytest

from idleonwikibot.core.wiki.client import Refused, Wiki, WikiError
from idleonwikibot.core.wiki.ledger import Entry, Ledger

ACCOUNT = "Maintainer"
SANDBOX = f"User:{ACCOUNT}/sandbox"


@dataclass
class FakeWiki(Wiki):
    """A logged-in wiki answering queries from its fields and recording writes."""

    pages: dict[str, dict[str, Any]] = field(default_factory=dict)
    files: dict[str, dict[str, Any]] = field(default_factory=dict)
    sent: list[dict[str, str]] = field(default_factory=list)
    history: dict[str, list[dict[str, Any]]] = field(default_factory=dict)

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        if post or upload is not None:
            self.sent.append(data)
            if data["action"] == "delete":
                return {"delete": {"title": data["pageid"]}}
            return {"upload": {"result": "Success"}}
        if data.get("list") == "allimages":
            held = [
                {"name": name.replace(" ", "_")}
                for name, info in self.files.items()
                if info["sha1"] == data["aisha1"]
            ]
            return {"query": {"allimages": held}}
        title = data["titles"]
        if data.get("prop") == "revisions":
            revisions = self.history.get(title) or [_rev(100, ACCOUNT)]
            return {"query": {"pages": {"1": {"title": title, "revisions": revisions}}}}
        if data.get("prop") == "imageinfo":
            name = title.removeprefix("File:")
            if name in self.files:
                return {"query": {"pages": {"1": {"title": title, "imageinfo": [self.files[name]]}}}}
            return {"query": {"pages": {"-1": {"title": title, "missing": ""}}}}
        return {"query": {"pages": {"1": self.pages.get(title, _normalised(title))}}}


def _normalised(title: str) -> dict[str, Any]:
    """What the wiki answers for a page it does not hold, under its normal title."""
    namespace, _, rest = title.partition(":")
    ns = 2 if namespace.lower() == "user" else 0
    named = f"User:{rest[:1].upper()}{rest[1:]}".replace("_", " ") if ns == 2 else title
    return {"title": named, "ns": ns, "missing": ""}


def _page(title: str, pageid: int = 7, **extra: Any) -> dict[str, Any]:
    return {
        "title": title,
        "ns": 2,
        "pageid": pageid,
        **extra,
    }


def _wiki(**fields: Any) -> FakeWiki:
    wiki = FakeWiki("https://example.invalid/api.php", **fields)
    wiki._token = "token"
    wiki.account = ACCOUNT
    wiki.rights = frozenset({"delete", "upload", "reupload"})
    # Every page given is one the bot made, created by revision 100.
    wiki.ledger = Ledger(None, {t: Entry(t, 100, "draft", "test") for t in wiki.pages})
    return wiki


def _rev(revid: int, user: str, comment: str = "Draft for review") -> dict[str, Any]:
    return {"revid": revid, "user": user, "comment": comment, "timestamp": "2026-01-02T03:04:05Z"}


def _ns(title: str) -> int:
    for name, number in (("User talk:", 3), ("User:", 2), ("Module:", 828), ("Template:", 10)):
        if title.startswith(name):
            return number
    return 0


class TestDeletionIsConfinedToUnusedSandboxesTheBotMade:
    @pytest.mark.parametrize(
        "title",
        [
            "Main Page",
            "Sailing",
            f"{SANDBOX}",
            f"User:{ACCOUNT}",
            f"User:{ACCOUNT}/Sandbox",
            f"User:{ACCOUNT}/common.js",
            f"User:{ACCOUNT}/common.css",
            f"User:{ACCOUNT}/Calculator.js",
            f"User:{ACCOUNT}/sandbox/quests",
            f"User:{ACCOUNT}/sandboxes/Old",
            "User:Someone Else/sandbox/Old",
            f"User talk:{ACCOUNT}/sandbox/Old",
            "Module:Sandbox",
            "Module:Arcade",
            "Template:InfoLangTest",
            "Template:Test",
            "Data:Arcade/sandbox",
        ],
    )
    def test_a_title_that_is_not_a_sandbox_is_refused(self, title: str) -> None:
        # Refused before any write, even where the ledger names the page: the
        # maintainer's own pages and every non-sandbox are not the bot's to delete.
        wiki = _wiki(pages={title: _page(title, ns=_ns(title))})
        wiki.ledger = Ledger(None, {title: Entry(title, 100, "draft", "test")})
        with pytest.raises(Refused):
            wiki.delete(title, "test")
        assert wiki.sent == []

    @pytest.mark.parametrize(
        "title", ["Module:Arcade/sandbox", "Template:Gem Shop/test", f"{SANDBOX}/Old"]
    )
    def test_each_kind_of_sandbox_may_go(self, title: str) -> None:
        wiki = _wiki(pages={title: _page(title, ns=_ns(title))})
        wiki.delete(title, "test")
        assert len(wiki.sent) == 1

    def test_the_title_is_judged_as_the_wiki_normalises_it(self) -> None:
        # The wiki answers under its own spelling; the check reads that, so an
        # underscore or lower-case spelling of a sandbox page still reaches it.
        wiki = _wiki(pages={f"user:{ACCOUNT}/sandbox/Old_page": _page(f"{SANDBOX}/Old page")})
        wiki.ledger = Ledger(None, {f"{SANDBOX}/Old page": Entry("x", 100, "draft", "test")})
        wiki.delete(f"user:{ACCOUNT}/sandbox/Old_page", "test")
        assert wiki.sent == [
            {"action": "delete", "pageid": "7", "reason": "test", "token": "token"}
        ]

    def test_the_sandbox_is_built_from_the_logged_in_account(self) -> None:
        wiki = _wiki()
        wiki.account = "Other"
        title = f"{SANDBOX}/Old"
        wiki.pages[title] = _page(title)
        with pytest.raises(Refused):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_nobody_logged_in_deletes_nothing(self) -> None:
        wiki = _wiki()
        wiki.account = ""
        with pytest.raises(WikiError):
            wiki.delete(f"{SANDBOX}/Old", "test")
        assert wiki.sent == []

    def test_a_page_not_in_the_ledger_is_refused(self) -> None:
        title = f"{SANDBOX}/Old"
        wiki = _wiki(pages={title: _page(title)})
        wiki.ledger = Ledger(None)
        with pytest.raises(Refused, match="not in the ledger"):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_a_page_another_account_edited_is_refused(self) -> None:
        title = f"{SANDBOX}/Shared"
        history = [_rev(100, ACCOUNT), _rev(101, "Kiokurashi")]
        wiki = _wiki(pages={title: _page(title)}, history={title: history})
        with pytest.raises(Refused, match="Kiokurashi"):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_an_imported_revision_is_not_the_bots(self) -> None:
        # The account is the maintainer's: a revision imported under its name
        # was made by hand on another wiki.
        title = f"{SANDBOX}/items"
        history = [_rev(100, f"imported>{ACCOUNT}"), _rev(101, ACCOUNT)]
        wiki = _wiki(pages={title: _page(title)}, history={title: history})
        with pytest.raises(Refused, match="imported>"):
            wiki.delete(title, "test")
        assert wiki.sent == []

    @pytest.mark.parametrize("comment", ["", "Created page with 'x'", "Blanked the page"])
    def test_a_browser_edit_is_not_the_bots(self, comment: str) -> None:
        # The bot writes a summary on every edit; the interface's own wording
        # or none marks a hand edit by the same account.
        title = f"{SANDBOX}/hand"
        history = [_rev(100, ACCOUNT, "Bot draft"), _rev(101, ACCOUNT, comment)]
        wiki = _wiki(pages={title: _page(title)}, history={title: history})
        with pytest.raises(Refused, match="no bot summary"):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_the_creating_revision_is_accounted_for_by_the_ledger(self) -> None:
        title = f"{SANDBOX}/made"
        wiki = _wiki(
            pages={title: _page(title)},
            history={title: [_rev(100, ACCOUNT, "Created page with 'x'")]},
        )
        wiki.delete(title, "test")
        assert len(wiki.sent) == 1

    def test_a_page_linked_from_outside_the_sandbox_is_refused(self) -> None:
        title = f"{SANDBOX}/Fishing"
        page = _page(title, linkshere=[{"title": "User:Wekhter/sandbox"}])
        wiki = _wiki(pages={title: page})
        with pytest.raises(Refused, match="Wekhter"):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_a_page_used_by_another_sandbox_is_refused_too(self) -> None:
        title = f"{SANDBOX}/Part"
        page = _page(title, transcludedin=[{"title": f"{SANDBOX}/Whole"}])
        wiki = _wiki(pages={title: page})
        with pytest.raises(Refused, match="transcluded from .*Whole"):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_a_page_that_links_to_itself_is_unused(self) -> None:
        title = f"{SANDBOX}/Loop"
        wiki = _wiki(pages={title: _page(title, linkshere=[{"title": title}])})
        wiki.delete(title, "test")
        assert len(wiki.sent) == 1

    def test_a_session_without_the_delete_right_deletes_nothing(self) -> None:
        # A bot password grants a subset of the account's rights; a sysop's bot
        # session without the grant must stop here, not at the wiki.
        title = f"{SANDBOX}/Old"
        wiki = _wiki(pages={title: _page(title)})
        wiki.rights = frozenset({"upload"})
        with pytest.raises(Refused, match="grant"):
            wiki.delete(title, "test")
        assert wiki.sent == []


class TestUploadRefusals:
    def test_bytes_the_wiki_already_holds_are_not_uploaded_again(self) -> None:
        data = b"picture"
        held = {"Existing Name.png": {"sha1": hashlib.sha1(data).hexdigest(), "user": "X"}}
        wiki = _wiki(files=held)
        with pytest.raises(Refused, match="Existing Name.png"):
            wiki.upload("File:New Name.png", data, "test")
        assert wiki.sent == []

    def test_an_existing_file_is_not_replaced_without_its_own_go(self) -> None:
        wiki = _wiki(files={"Sailing Map.png": {"sha1": "0" * 40, "user": "Kiokurashi"}})
        with pytest.raises(Refused, match="own go"):
            wiki.upload("File:Sailing Map.png", b"new picture", "test")
        assert wiki.sent == []

    def test_a_new_version_is_sent_when_asked_for_that_file(self) -> None:
        wiki = _wiki(files={"Sailing Map.png": {"sha1": "0" * 40, "user": "Kiokurashi"}})
        wiki.upload("File:Sailing Map.png", b"new picture", "test", new_version=True)
        assert [one["filename"] for one in wiki.sent] == ["Sailing Map.png"]
        assert wiki.sent[0]["ignorewarnings"] == "1"

    def test_a_new_version_of_a_missing_file_is_refused(self) -> None:
        wiki = _wiki()
        with pytest.raises(Refused, match="does not exist"):
            wiki.upload("File:Nothing.png", b"picture", "test", new_version=True)
        assert wiki.sent == []

    def test_a_new_file_carries_its_description(self) -> None:
        wiki = _wiki()
        wiki.upload("SailProg3.png", b"picture", "test", text="Source line")
        assert wiki.sent[0]["text"] == "Source line"
        assert "ignorewarnings" not in wiki.sent[0]


def test_a_subpage_of_a_module_sandbox_is_a_sandbox() -> None:
    from idleonwikibot.core.wiki.sandbox_client import MODULE_NAMESPACE, is_sandbox

    assert is_sandbox("Module:Caverns/sandbox/data.json", MODULE_NAMESPACE, "Bot")
    assert is_sandbox("Module:GameTable/sandbox/Tabs", MODULE_NAMESPACE, "Bot")
    assert is_sandbox("Module:Caverns/sandbox", MODULE_NAMESPACE, "Bot")
    assert not is_sandbox("Module:Caverns/data.json", MODULE_NAMESPACE, "Bot")
    assert not is_sandbox("Module:Sandboxes/data.json", MODULE_NAMESPACE, "Bot")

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

ACCOUNT = "Maintainer"
SANDBOX = f"User:{ACCOUNT}/sandbox"


@dataclass
class FakeWiki(Wiki):
    """A logged-in wiki answering queries from its fields and recording writes."""

    pages: dict[str, dict[str, Any]] = field(default_factory=dict)
    files: dict[str, dict[str, Any]] = field(default_factory=dict)
    sent: list[dict[str, str]] = field(default_factory=list)
    history: dict[str, list[str]] = field(default_factory=dict)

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
            revisions = [{"user": one} for one in self.history.get(title, [])]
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
        "contributors": [{"name": ACCOUNT}],
        **extra,
    }


def _wiki(**fields: Any) -> FakeWiki:
    wiki = FakeWiki("https://example.invalid/api.php", **fields)
    wiki._token = "token"
    wiki.account = ACCOUNT
    wiki.rights = frozenset({"delete", "upload", "reupload"})
    return wiki


class TestDeletionIsConfinedToTheSandbox:
    @pytest.mark.parametrize(
        "title",
        [
            "Main Page",
            "Sailing",
            f"{SANDBOX}",
            f"User:{ACCOUNT}/sandboxes/Old",
            "User:Someone Else/sandbox/Old",
            f"User talk:{ACCOUNT}/sandbox/Old",
            f"Module:{ACCOUNT}/sandbox/Old",
        ],
    )
    def test_a_title_outside_the_sandbox_is_refused(self, title: str) -> None:
        # Refused before any write: a deletion outside the maintainer's sandbox
        # is the one thing the bot must never do, whatever a caller asks.
        ns = 2 if title.startswith("User:") else 3 if title.startswith("User talk:") else 0
        wiki = _wiki(pages={title: _page(title, ns=ns)})
        with pytest.raises(Refused):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_the_title_is_judged_as_the_wiki_normalises_it(self) -> None:
        # The wiki answers under its own spelling; the check reads that, so an
        # underscore or lower-case spelling of a sandbox page still reaches it.
        wiki = _wiki(pages={f"user:{ACCOUNT}/sandbox/Old_page": _page(f"{SANDBOX}/Old page")})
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

    def test_a_page_another_account_edited_is_refused(self) -> None:
        title = f"{SANDBOX}/quests"
        page = _page(title, contributors=[{"name": ACCOUNT}, {"name": "Kiokurashi"}])
        wiki = _wiki(pages={title: page})
        with pytest.raises(Refused, match="Kiokurashi"):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_an_imported_revision_under_the_accounts_name_is_its_own(self) -> None:
        # The wiki counts `imported>Name` as an unnamed author; the history
        # names it, and the same name is the same person.
        title = f"{SANDBOX}/items"
        page = _page(title, anoncontributors=1)
        wiki = _wiki(pages={title: page}, history={title: [f"imported>{ACCOUNT}", ACCOUNT]})
        wiki.delete(title, "test")
        assert len(wiki.sent) == 1

    def test_an_ip_edit_is_refused_by_name(self) -> None:
        title = f"{SANDBOX}/items"
        page = _page(title, anoncontributors=1)
        wiki = _wiki(pages={title: page}, history={title: ["203.0.113.9", ACCOUNT]})
        with pytest.raises(Refused, match="203.0.113.9"):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_a_page_linked_from_outside_the_sandbox_is_refused(self) -> None:
        title = f"{SANDBOX}/Fishing"
        page = _page(
            title,
            linkshere=[{"title": f"{SANDBOX}/Index"}, {"title": "User:Wekhter/sandbox"}],
        )
        wiki = _wiki(pages={title: page})
        with pytest.raises(Refused, match="Wekhter"):
            wiki.delete(title, "test")
        assert wiki.sent == []

    def test_a_page_transcluded_only_inside_the_sandbox_may_go(self) -> None:
        title = f"{SANDBOX}/Part"
        page = _page(title, transcludedin=[{"title": SANDBOX}])
        wiki = _wiki(pages={title: page})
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

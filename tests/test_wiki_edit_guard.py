"""An edit built on a revision is refused once the page has moved past it."""

from __future__ import annotations

from collections.abc import Sequence

import pytest

from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.read_client import Revision


class OnePage(Wiki):
    """A logged-in wiki holding one page at one revision."""

    revid = 5
    sent: list[dict[str, str]]

    def logged_in(self, revid: int) -> OnePage:
        self.revid, self.sent, self._token = revid, [], "t"
        return self

    def read(self, title: str) -> str | None:
        return "old"

    def revisions(self, titles: Sequence[str]) -> dict[str, Revision | None]:
        return {one: Revision(revid=self.revid, user="Editor", text="old") for one in titles}


def wiki(revid: int, monkeypatch: pytest.MonkeyPatch) -> OnePage:
    page = OnePage("https://example.invalid/api.php").logged_in(revid)

    def posted(data: dict[str, str], post: bool = False, upload: object = None) -> dict[str, dict[str, str]]:
        page.sent.append(data)
        return {"edit": {"result": "Success"}}

    monkeypatch.setattr(page, "_call", posted)
    return page


def test_an_edit_on_the_live_revision_is_sent_with_it(monkeypatch: pytest.MonkeyPatch) -> None:
    page = wiki(5, monkeypatch)
    assert page.edit("Module:X", "new", "why", base_revid=5)
    assert page.sent[-1]["baserevid"] == "5"


def test_an_edit_on_an_older_revision_is_refused_before_anything_is_sent(monkeypatch: pytest.MonkeyPatch) -> None:
    page = wiki(6, monkeypatch)
    with pytest.raises(WikiError, match="revision 6, not 5"):
        page.edit("Module:X", "new", "why", base_revid=5)
    assert page.sent == []

"""Writing to the wiki: logging in, saving a page (a save that changes nothing is not sent), a null edit, and a purge.

Part of :class:`~idleonwikibot.core.wiki.client.Wiki`, kept in its own module.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from typing import TYPE_CHECKING

from idleonwikibot.core.wiki.errors import WikiError as WikiError
from idleonwikibot.core.wiki.ledger import Entry, Ledger
from idleonwikibot.core.wiki.read_client import ReadCalls


class WriteCalls(ReadCalls):
    """The write calls of the wiki client."""

    #: Supplied by :class:`~idleonwikibot.core.wiki.client.Wiki`.
    _token: str | None
    account: str
    rights: frozenset[str]

    if TYPE_CHECKING:

        def ledger_of_pages(self) -> Ledger: ...


    def null_edit(self, title: str, summary: str) -> bool:
        """Save a page with the text it already has, to re-store its Cargo rows.

        **A data page is only half a publish without this.** Cargo writes a
        row when the page that stores it is *parsed*, and rewriting
        ``Module:X/data.json`` parses nothing -- so the tables keep the previous
        build until something re-parses the pages that call the store template.

        **`action=purge` with `forcelinkupdate` does not do it**, measured on
        this wiki: three pages purged and not one row moved. A real edit does,
        even though the wiki reports ``nochange`` and records no revision.

        Returns:
            Whether there was a page to edit. A missing one is not an error --
            a subject whose storing page nobody has created yet has no rows to
            refresh.
        """
        text = self.read(title)
        if text is None:
            return False
        self.edit(title, text, summary, force=True)
        return True

    def purge(self, titles: Sequence[str]) -> int:
        """Re-render pages from their current text; returns how many were purged.

        **A purge stores no Cargo rows** (see :meth:`null_edit`); it makes a
        page show what its templates now say.
        """
        done = 0
        for at in range(0, len(titles), PURGE_BATCH):
            batch = titles[at : at + PURGE_BATCH]
            answer = self._call(
                {"action": "purge", "titles": "|".join(batch)}, post=True
            )
            done += sum(1 for one in answer.get("purge", []) if "purged" in one)
        return done

    def log_in(self, username: str, password: str) -> None:
        """Log in with a bot password.

        Raises:
            WikiError: If the wiki does not accept the account. **The password
                is never included in the message**, which is why the wiki's own
                reason is passed through rather than the credentials.
        """
        tokens = self._call(
            {"action": "query", "meta": "tokens", "type": "login"}
        )
        token = tokens["query"]["tokens"]["logintoken"]
        answer = self._call(
            {
                "action": "login",
                "lgname": username,
                "lgpassword": password,
                "lgtoken": token,
            },
            post=True,
        )
        result = answer.get("login", {}).get("result")
        if result != "Success":
            raise WikiError(f"login refused: {result}")
        self._token = self._call({"action": "query", "meta": "tokens"})["query"][
            "tokens"
        ]["csrftoken"]
        user = self._call({"action": "query", "meta": "userinfo", "uiprop": "rights"})
        self.account = str(user["query"]["userinfo"]["name"])
        self.rights = frozenset(user["query"]["userinfo"].get("rights", []))

    def edit(
        self, title: str, text: str, summary: str, content_model: str = "", force: bool = False,
        base_revid: int | None = None,
    ) -> bool:
        """Write one page.

        Args:
            title: The page's name, namespace included.
            text: What to put there.
            summary: The edit summary.
            content_model: The model to create the page under, where it is not
                wikitext -- ``json`` for a ``Module:*.json`` data page. **The
                wiki validates against it**, so a malformed data page is
                refused by the wiki rather than published broken. Left empty
                the wiki chooses, which is right for every ordinary page.

            force: Save even when the page already holds ``text`` (a null edit,
                which re-stores a page's Cargo rows).
            base_revid: The live revision ``text`` was built on (see ``_still_at``).

        Returns:
            Whether a save was sent. **A page that already holds the text is
            not saved**: a no-op save still costs the server a parse, and on a
            widely used page it can set off re-rendering. A ``json`` page is
            compared by value, since the wiki re-lays out JSON on save.

        Raises:
            WikiError: If the wiki refuses, or if nobody has logged in. A run
                that reaches here without a token is a bug rather than a
                condition to work around, and it stops.
        """
        if self._token is None:
            raise WikiError("not logged in")
        if not force and _same(self.read(title), text, content_model or ("json" if title.endswith(".json") else "")):
            return False
        payload = {
            "action": "edit",
            "title": title,
            "text": text,
            "summary": summary,
            "bot": "1",
            "token": self._token,
            **self._still_at(title, base_revid),
        }
        if content_model:
            payload["contentmodel"] = content_model
        answer = self._call(payload, post=True)
        result = answer.get("edit", {})
        if result.get("result") != "Success":
            raise WikiError(f"edit refused for {title}: {result}")
        if "new" in result:
            self.ledger_of_pages().record(
                Entry(
                    str(result.get("title", title)),
                    int(result.get("newrevid", 0)),
                    summary,
                    "created by the bot",
                )
            )
        return True

    def _still_at(self, title: str, revid: int | None) -> dict[str, str]:
        """The edit's guard for text built on ``revid``: refused here once the page has
        moved past it, and sent as ``baserevid`` so the wiki refuses it too. An edit
        built on no revision (``None``) has no guard.

        Raises:
            WikiError: If the page's newest revision is another.
        """
        if revid is None:
            return {}
        live = self.revisions([title]).get(title)
        if live is None or live.revid != revid:
            raise WikiError(f"{title} is at revision {live.revid if live else 'none'}, not {revid}: re-read it")
        return {"baserevid": str(revid)}


#: How many titles one purge call names.
PURGE_BATCH = 20


def _same(live: str | None, text: str, content_model: str) -> bool:
    """Whether the live page already holds ``text``: by value for JSON, else ignoring trailing whitespace."""
    if live is None:
        return False
    if content_model == "json":
        try:
            return bool(json.loads(live) == json.loads(text))
        except ValueError:
            return False
    return live.rstrip() == text.rstrip()

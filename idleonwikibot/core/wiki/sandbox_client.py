"""Deleting pages, confined to the bot's own unused sandboxes.

Part of :class:`~idleonwikibot.core.wiki.client.Wiki`, kept in its own module.
**The bot deletes only a sandbox it made**: a subpage of
``User:<account>/sandbox/``, or a ``Module:`` or ``Template:`` page named
``*/sandbox`` or ``*/test``, the account being the one the wiki says is logged
in. The page must be **bot-only** (:mod:`~idleonwikibot.core.wiki.ledger`) and
**unused**: nothing links to it or transcludes it, whatever the linking page
is. The limit is checked here, in the client, against the wiki's own
normalisation of the title, so no caller and no argument can move it. It is
checked live at the moment of deletion. The maintainer's own pages are refused
by name as well, so an error in the ledger cannot expose them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.errors import Refused, WikiError
from idleonwikibot.core.wiki.ledger import Entry, Ledger, unaccounted

#: The namespaces a sandbox may be in, as MediaWiki numbers them.
USER_NAMESPACE = 2
TEMPLATE_NAMESPACE = 10
MODULE_NAMESPACE = 828

#: What an imported revision's author is prefixed with. A page imported from
#: another wiki credits ``imported>Name``, and is not the bot's work.
IMPORTED = "imported>"

#: The last part of a ``Module:`` or ``Template:`` sandbox's title.
SANDBOX_SUFFIXES = ("/sandbox", "/test")

#: The maintainer's own pages under the account, whatever the ledger says.
PROTECTED = (
    "",
    "/Sandbox",
    "/common.js",
    "/common.css",
    "/Calculator.js",
    "/sandbox",
    "/sandbox/quests",
)


class SandboxCalls:
    """The deletion calls of the wiki client."""

    #: Supplied by :class:`~idleonwikibot.core.wiki.client.Wiki`.
    _token: str | None
    account: str
    rights: frozenset[str]
    ledger: Ledger | None

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        raise NotImplementedError


    def sandbox(self) -> str:
        """``User:<account>/sandbox/``, the user sandbox :meth:`delete` reaches.

        Built from the account the wiki says is logged in, never from a name a
        caller supplies, so no argument can move the limit.

        Raises:
            WikiError: If nobody has logged in.
        """
        if not self.account:
            raise WikiError("not logged in")
        return f"User:{self.account}/sandbox/"

    def ledger_of_pages(self) -> Ledger:
        """The ledger of the pages the bot made, loaded once from its file."""
        if self.ledger is None:
            self.ledger = Ledger.load()
        return self.ledger

    def delete(self, title: str, reason: str) -> None:
        """Delete one unused sandbox page the bot made.

        **The limit is enforced here, and no argument widens it.** The title is
        normalised by the wiki first, so a lower-case or underscore spelling is
        judged as the page it names. A deletion is reversible:
        ``Special:Undelete`` restores the page and its history.

        Raises:
            Refused: If the page is not a sandbox (:func:`is_sandbox`), is one
                of the maintainer's own pages, is not in the ledger, has a
                revision the bot did not make, is linked to or transcluded by
                any page, or if the session holds no ``delete`` right. Checked
                live, at the moment of deletion.
            WikiError: If the page does not exist or the wiki refuses.
        """
        if self._token is None:
            raise WikiError("not logged in")
        page = self.sandbox_page(title)
        if "missing" in page:
            raise WikiError(f"{page['title']} does not exist")
        entry = self.ledger_of_pages().get(page["title"])
        refusals = sandbox_refusals(page, self.account, entry)
        if refusals:
            raise Refused(f"{page['title']}: {'; '.join(refusals)}")
        if "delete" not in self.rights:
            raise Refused(
                "this session holds no delete right: the bot password needs the "
                "grant 'Delete pages, revisions, and log entries'"
            )
        answer = self._call(
            {
                "action": "delete",
                "pageid": str(page["pageid"]),
                "reason": reason,
                "token": self._token,
            },
            post=True,
        )
        if "delete" not in answer:
            raise WikiError(f"delete refused for {page['title']}: {answer}")

    def sandbox_page(self, title: str) -> dict[str, Any]:
        """The wiki's record of one page, refused unless it is a sandbox.

        Returns:
            The page as ``prop=info|linkshere|transcludedin`` answers it, under
            its normalised title, with ``revisions`` added from its history.

        Raises:
            Refused: If the normalised title is not a sandbox
                (:func:`is_sandbox`).
            WikiError: If nobody has logged in.
        """
        account = self.account
        if not account:
            raise WikiError("not logged in")
        body = self._call(
            {
                "action": "query",
                "titles": title,
                "prop": "info|linkshere|transcludedin",
                "lhlimit": "max",
                "tilimit": "max",
            }
        )
        page: dict[str, Any] = next(iter(body["query"]["pages"].values()))
        named = str(page.get("title", title))
        if "invalid" in page or not is_sandbox(named, page.get("ns"), account):
            raise Refused(f"{title}: not a sandbox of {account}; the bot deletes nothing else")
        if "missing" not in page:
            page["revisions"] = self.revision_history(named)
        return page

    def revision_history(self, title: str) -> list[dict[str, Any]]:
        """Every revision of the page, with its id, author and summary."""
        found: list[dict[str, Any]] = []
        cont: dict[str, str] = {}
        while True:
            body = self._call(
                {
                    "action": "query",
                    "titles": title,
                    "prop": "revisions",
                    "rvprop": "ids|user|comment|timestamp",
                    "rvlimit": "max",
                    **cont,
                }
            )
            for page in body["query"]["pages"].values():
                found += page.get("revisions", [])
            if "continue" not in body:
                return found
            cont = body["continue"]


def is_sandbox(title: str, namespace: Any, account: str) -> bool:
    """Whether a normalised title is a sandbox the bot may ever delete.

    A subpage of ``User:<account>/sandbox/`` (the root itself excluded), or a
    ``Module:`` or ``Template:`` page ending ``/sandbox`` or ``/test``, or a
    subpage of one (``Module:<Name>/sandbox/data.json``). The maintainer's own
    pages are not sandboxes, whatever they are called.
    """
    if title in {f"User:{account}{one}" for one in PROTECTED}:
        return False
    if namespace == USER_NAMESPACE:
        prefix = f"User:{account}/sandbox/"
        return title.startswith(prefix) and len(title) > len(prefix)
    if namespace in (MODULE_NAMESPACE, TEMPLATE_NAMESPACE):
        return title.endswith(SANDBOX_SUFFIXES) and "/" in title or any(
            f"{suffix}/" in title for suffix in SANDBOX_SUFFIXES
        )
    return False


def sandbox_refusals(page: dict[str, Any], account: str, entry: Entry | None) -> list[str]:
    """Why a sandbox page may not be deleted, from the wiki's record of it.

    Args:
        page: One page as :meth:`SandboxCalls.sandbox_page` returns it.
        account: The logged-in account.
        entry: The page's ledger entry, ``None`` where it has none.

    Returns:
        Each reason, empty where the page may go: it is not in the ledger,
        a revision is not the bot's, or a page links to it or transcludes it.
        **Every linking page counts**, another sandbox included: a page used
        only by drafts is deleted after them.
    """
    reasons = []
    if entry is None:
        reasons.append("not in the ledger of pages the bot made")
    reasons += unaccounted(page.get("revisions", []), entry, account)
    for key, verb in (("linkshere", "linked"), ("transcludedin", "transcluded")):
        users = sorted(
            {str(one["title"]) for one in page.get(key, []) if one["title"] != page["title"]}
        )
        if users:
            more = f" and {len(users) - 3} more" if len(users) > 3 else ""
            reasons.append(f"{verb} from {', '.join(users[:3])}{more}")
    return reasons

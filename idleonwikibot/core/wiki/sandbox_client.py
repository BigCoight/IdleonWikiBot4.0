"""Deleting pages, confined to the logged-in account's own sandbox.

Part of :class:`~idleonwikibot.core.wiki.client.Wiki`, kept in its own module.
**The bot deletes only subpages of** ``User:<account>/sandbox/``, the account
being the one the wiki says is logged in. The limit is checked here, in the
client, against the wiki's own normalisation of the title, so no caller and no
argument can move it. A page another account edited, or one linked or
transcluded from outside the sandbox, is refused as well, checked live at the
moment of deletion.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.errors import Refused, WikiError

#: The namespace user pages live in, a MediaWiki default.
USER_NAMESPACE = 2

#: What an imported revision's author is prefixed with. A page imported from
#: another wiki credits ``imported>Name``; the same name is the same person.
IMPORTED = "imported>"


class SandboxCalls:
    """The deletion calls of the wiki client."""

    #: Supplied by :class:`~idleonwikibot.core.wiki.client.Wiki`.
    _token: str | None
    account: str
    rights: frozenset[str]

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        raise NotImplementedError

    def sandbox(self) -> str:
        """``User:<account>/sandbox/``, the only place :meth:`delete` reaches.

        Built from the account the wiki says is logged in, never from a name a
        caller supplies, so no argument can move the limit.

        Raises:
            WikiError: If nobody has logged in.
        """
        if not self.account:
            raise WikiError("not logged in")
        return f"User:{self.account}/sandbox/"

    def delete(self, title: str, reason: str) -> None:
        """Delete one subpage of the logged-in account's sandbox.

        **The limit is enforced here, and no argument widens it.** The title is
        normalised by the wiki first, so a lower-case or underscore spelling is
        judged as the page it names. A deletion is reversible:
        ``Special:Undelete`` restores the page and its history.

        Raises:
            Refused: If the page is not a subpage of :meth:`sandbox` (the root
                included), if another account has edited it, if a page outside
                the sandbox links to or transcludes it, or if the session holds
                no ``delete`` right. Checked live, at the moment of deletion.
            WikiError: If the page does not exist or the wiki refuses.
        """
        if self._token is None:
            raise WikiError("not logged in")
        page = self.sandbox_page(title)
        if "missing" in page:
            raise WikiError(f"{page['title']} does not exist")
        refusals = sandbox_refusals(page, self.account)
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
        """The wiki's record of one page, refused unless it is in the sandbox.

        Returns:
            The page as ``prop=info|contributors|linkshere|transcludedin``
            answers it, under its normalised title.

        Raises:
            Refused: If the normalised title is not a subpage of
                :meth:`sandbox`.
        """
        prefix = self.sandbox()
        body = self._call(
            {
                "action": "query",
                "titles": title,
                "prop": "info|contributors|linkshere|transcludedin",
                "pclimit": "max",
                "lhlimit": "max",
                "tilimit": "max",
            }
        )
        page: dict[str, Any] = next(iter(body["query"]["pages"].values()))
        named = str(page.get("title", title))
        if (
            "invalid" in page
            or page.get("ns") != USER_NAMESPACE
            or not named.startswith(prefix)
            or len(named) == len(prefix)
        ):
            raise Refused(f"{title}: not a subpage of {prefix}; the bot deletes nothing else")
        if page.get("anoncontributors"):
            page["editors"] = self.revision_authors(named)
        return page

    def revision_authors(self, title: str) -> list[str]:
        """Everyone credited with a revision of the page, in the page's history.

        ``prop=contributors`` counts an unregistered author -- an IP, or an
        imported revision's ``imported>Name`` -- without naming it, so where it
        counts one the history is read to say who.
        """
        found: set[str] = set()
        cont: dict[str, str] = {}
        while True:
            body = self._call(
                {
                    "action": "query",
                    "titles": title,
                    "prop": "revisions",
                    "rvprop": "user",
                    "rvlimit": "max",
                    **cont,
                }
            )
            for page in body["query"]["pages"].values():
                for revision in page.get("revisions", []):
                    found.add(str(revision.get("user", "a hidden user")))
            if "continue" not in body:
                return sorted(found)
            cont = body["continue"]


def sandbox_refusals(page: dict[str, Any], account: str) -> list[str]:
    """Why a sandbox page may not be deleted, from the wiki's record of it.

    Args:
        page: One page as ``prop=info|contributors|linkshere|transcludedin``
            answers it, with ``editors`` added from its history where it has
            unregistered authors (:meth:`SandboxCalls.revision_authors`).
        account: The logged-in account. Revisions credited to
            ``imported>`` + this name are the account's own.

    Returns:
        Each reason, empty where the page may go: another account or an IP
        edited it, or a page outside the account's sandbox links to or
        transcludes it.
    """
    root = f"User:{account}/sandbox"
    own = {account, IMPORTED + account}
    reasons = []
    editors = {str(one["name"]) for one in page.get("contributors", [])}
    editors |= set(page.get("editors", []))
    others = sorted(editors - own)
    if page.get("anoncontributors") and "editors" not in page:
        others.append(f"{page['anoncontributors']} unnamed author(s)")
    if others:
        reasons.append(f"edited by {', '.join(others)}")
    for key, verb in (("linkshere", "linked"), ("transcludedin", "transcluded")):
        outside = sorted(
            {
                str(one["title"])
                for one in page.get(key, [])
                if one["title"] != root and not str(one["title"]).startswith(root + "/")
            }
        )
        if outside:
            reasons.append(f"{verb} from {', '.join(outside)}")
    return reasons

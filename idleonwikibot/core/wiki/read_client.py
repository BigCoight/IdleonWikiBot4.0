"""Reading the wiki: page text, many pages at once, Cargo rows, revisions, what embeds a page, a text search and the file list.

Part of :class:`~idleonwikibot.core.wiki.client.Wiki`, kept in its own module.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.wiki.errors import WikiError as WikiError
from idleonwikibot.core.wiki.wiki_calls import WikiCalls
from idleonwikibot.models._core.types import spaced


class ReadCalls(WikiCalls):
    """The read calls of the wiki client."""


    def read(self, title: str) -> str | None:
        """One page's wikitext, or None where the page does not exist.

        Raises:
            WikiError: If the wiki refuses or answers something unreadable. A
                page that cannot be read is never treated as a page that is not
                there: that would turn a network fault into a page creation.
        """
        body = self._call(
            {
                "action": "query",
                "prop": "revisions",
                "rvprop": "content",
                "rvslots": "main",
                "titles": title,
            }
        )
        pages = body.get("query", {}).get("pages", {})
        for page in pages.values():
            if "missing" in page:
                return None
            revisions = page.get("revisions") or []
            if not revisions:
                return None
            content: str = revisions[0]["slots"]["main"]["*"]
            return content
        raise WikiError(f"no answer for {title}")

    def read_many(self, titles: Sequence[str]) -> dict[str, str | None]:
        """Up to :data:`BATCH` pages' wikitext in one call.

        The same read as :meth:`read`, asked once for many pages. Duplicate
        titles are asked for once -- two items can share a display name and so
        share a page -- and both spellings get the answer back.

        Args:
            titles: The page titles, in any order. At most :data:`BATCH`
                distinct ones.

        Returns:
            The wikitext by the title it was asked for, with None for a page
            that does not exist. **A title the wiki refuses as malformed is
            absent from the result rather than None**: not existing and not
            being a page name are different answers, and a caller that cannot
            tell them apart would report a broken title as a page to create.

        Raises:
            WikiError: If more than :data:`BATCH` distinct titles are asked
                for, or if the wiki refuses. Splitting the batch here would
                make one call quietly become two against somebody's server.
        """
        wanted = list(dict.fromkeys(titles))
        if len(wanted) > BATCH:
            raise WikiError(
                f"{len(wanted)} titles asked for at once; {BATCH} is the limit"
            )
        if not wanted:
            return {}
        body = self._call(
            {
                "action": "query",
                "prop": "revisions",
                "rvprop": "content",
                "rvslots": "main",
                "titles": "|".join(wanted),
            }
        )
        answered = _by_asked_title(body, wanted)
        return {title: answered[title] for title in titles if title in answered}

    def stored_by(self, module: str) -> list[str]:
        """The `Data:` pages whose parse fills a Cargo table from this module.

        Asked of the wiki rather than written down. A subject that outgrows one
        storing page gains another -- items took four, because MediaWiki's
        preprocessor runs out of memory long before the row count matters -- and
        a list kept here would be a second place to remember that.

        Args:
            module: The module's title, ``Module:Item``, without the data page's
                suffix.

        Returns:
            The titles, in the wiki's order. Empty where nothing stores from it,
            which is the ordinary case for a module that only draws.
        """
        return self.embedded_in(module, DATA_NAMESPACE)

    def revisions(self, titles: Sequence[str]) -> dict[str, Revision | None]:
        """The newest revision of each page: its id, its author and its text.

        Asked a few pages at a time, because a data page runs to 1.4 MB and a
        batch of fifty would be refused for size rather than count. **None is a
        page that does not exist**; a title the wiki calls malformed is absent.

        Args:
            titles: Any number of page titles; they are split into batches
                here, which is the one place this client does so, because the
                caller is reading *its own* pages and not asking for others'.
        """
        found: dict[str, Revision | None] = {}
        wanted = list(dict.fromkeys(titles))
        for at in range(0, len(wanted), REVISION_BATCH):
            batch = wanted[at : at + REVISION_BATCH]
            body = self._call(
                {
                    "action": "query",
                    "prop": "revisions",
                    "rvprop": "ids|user|content",
                    "rvslots": "main",
                    "titles": "|".join(batch),
                }
            )
            query = body.get("query", {})
            asked_for = {one["to"]: one["from"] for one in query.get("normalized", [])}
            for page in query.get("pages", {}).values():
                asked = asked_for.get(page.get("title", ""), page.get("title", ""))
                if "invalid" in page:
                    continue
                if "missing" in page or not page.get("revisions"):
                    found[asked] = None
                    continue
                latest = page["revisions"][0]
                found[asked] = Revision(
                    revid=int(latest["revid"]),
                    user=str(latest.get("user", "")),
                    text=str(latest["slots"]["main"]["*"]),
                )
        return {title: found[title] for title in wanted if title in found}

    def embedded_in(self, title: str, namespace: str | None = None) -> list[str]:
        """Every page that transcludes this one, or loads it as data."""
        asked = {"list": "embeddedin", "eititle": title, "eilimit": "500"}
        if namespace is not None:
            asked["einamespace"] = namespace
        return [one["title"] for one in self._listed(asked)]

    def search_text(self, word: str, namespaces: str) -> list[str]:
        """Titles whose text holds a word, in the given namespaces (``10|828``)."""
        found: list[str] = []
        offset = 0
        while True:
            body = self._call(
                {
                    "action": "query",
                    "list": "search",
                    "srsearch": word,
                    "srnamespace": namespaces,
                    "srlimit": "500",
                    "srwhat": "text",
                    "sroffset": str(offset),
                }
            )
            found += [one["title"] for one in body["query"]["search"]]
            if "continue" not in body:
                return found
            offset = int(body["continue"]["sroffset"])

    def file_list(self) -> list[tuple[str, str]]:
        """Every file the wiki holds, as (name, SHA-1), the name as its title writes it."""
        return [(spaced(one["name"]), one["sha1"])
                for one in self._listed({"list": "allimages", "ailimit": "500", "aiprop": "sha1"})]

    def file_redirects(self) -> list[str]:
        """Every ``File:`` redirect, by name without the namespace."""
        return [one["title"].partition(":")[2] for one in self._listed(
            {"list": "allpages", "apnamespace": "6", "apfilterredir": "redirects", "aplimit": "500"})]

    def _listed(self, params: dict[str, str]) -> list[dict[str, str]]:
        """Every row of a ``list=`` query, its continuations followed; each value as text."""
        found: list[dict[str, str]] = []
        params = {"action": "query", **params}
        while True:
            body = self._call(params)
            found += [{key: str(value) for key, value in one.items()} for one in body["query"][params["list"]]]
            if "continue" not in body:
                return found
            params = {**params, **{key: str(value) for key, value in body["continue"].items()}}


#: Sent on every call. A wiki asks bots to say who they are and where to
#: complain, and an unidentified bot is one that gets blocked.
#: The namespace the storing pages live in on this wiki. `Data:`, which is
#: local rather than a MediaWiki default, so it is a number rather than a name.
DATA_NAMESPACE = "3000"


#: How many pages one read may ask for. MediaWiki's own limit for an account
#: without the ``apihighlimits`` right, and asking for more is refused outright
#: rather than truncated. Reading every page this project writes is three
#: thousand requests one at a time and sixty at this size, on a wiki somebody
#: else pays for.
BATCH = 50


#: How many pages :meth:`Wiki.revisions` asks for with their text. Small,
#: because the largest data page is 1.4 MB.
REVISION_BATCH = 5


@dataclass(frozen=True)
class Revision:
    """A page's newest revision."""

    revid: int
    #: The account that saved it.
    user: str
    text: str


def _by_asked_title(
    body: dict[str, Any], wanted: Sequence[str]
) -> dict[str, str | None]:
    """One batched answer, keyed by the title the caller asked for.

    The wiki normalises a title before answering -- an underscore becomes a
    space, the first letter is capitalised -- and answers under the normalised
    spelling. It says which spelling it changed, and that mapping is followed
    back, because a caller matching on the returned title alone silently loses
    every page whose name it did not write the wiki's way.
    """
    query = body.get("query", {})
    asked_for = {one["to"]: one["from"] for one in query.get("normalized", [])}
    found: dict[str, str | None] = {}
    for page in query.get("pages", {}).values():
        title = page.get("title", "")
        asked = asked_for.get(title, title)
        if "invalid" in page:
            continue
        if "missing" in page:
            found[asked] = None
            continue
        revisions = page.get("revisions") or []
        found[asked] = revisions[0]["slots"]["main"]["*"] if revisions else None
    return {title: found[title] for title in wanted if title in found}

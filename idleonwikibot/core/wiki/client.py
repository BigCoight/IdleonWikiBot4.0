"""Talking to a MediaWiki, over its own API and nothing else.

Written against `urllib` rather than a library, because the whole of what this
needs is five calls -- read a page, read fifty, get a login token, log in, edit
-- and a dependency that can edit a public wiki is a large thing to take on for
five calls.

**Reading needs no account.** The dry run, which is the default, only reads, so
the ordinary case never authenticates at all and there is nothing to leak.

**Reading many pages is one call, not many.** Every page this project writes is
three thousand of them, and asking a wiki somebody else pays for three thousand
times over for what it will answer in sixty is not a thing to do twice.

The write path is deliberately dull: one page per call, a failure stops the run
rather than being retried, and the edit is marked as a bot edit so the wiki's
own tools can filter it.
"""

from __future__ import annotations

import json
import urllib.parse
import urllib.request
from collections.abc import Sequence
from dataclasses import dataclass, field
from http.cookiejar import CookieJar
from typing import Any

#: How long a read may take. A wiki that is not answering is a reason to stop,
#: not to wait.
TIMEOUT = 30

#: How long a write may take. Longer, because a write is not the same request:
#: a read asks for one page and a write hands one over, and the largest
#: changelog page this project produces is 78,511 characters. Uploading
#: `Changelog/1.20` timed out on exactly that page at 30 seconds, having
#: written the six before it.
WRITE_TIMEOUT = 120

#: Sent on every call. A wiki asks bots to say who they are and where to
#: complain, and an unidentified bot is one that gets blocked.
AGENT = "IdleonWikiBot/4.0 (generated page maintenance)"

#: The wiki this project is about. There is one, every command that talks to a
#: wiki talks to it, and typing the same URL at every invocation is a chance to
#: mistype it into a request that goes somewhere else.
DEFAULT_API = "https://idleon.wiki/api.php"

#: The environment variable naming a different one -- a test wiki, a mirror, a
#: local MediaWiki. Not a secret and not in the credentials file: which wiki a
#: run talks to is a thing worth printing, and the credentials file is refused
#: outright when it is kept somewhere unsafe, which is no way to answer a
#: question a read-only command has to ask.
API_VAR = "IDLEON_WIKI_API"

#: How many pages one read may ask for. MediaWiki's own limit for an account
#: without the ``apihighlimits`` right, and asking for more is refused outright
#: rather than truncated. Reading every page this project writes is three
#: thousand requests one at a time and sixty at this size, on a wiki somebody
#: else pays for.
BATCH = 50


class WikiError(RuntimeError):
    """The wiki refused, or answered something this cannot read."""


@dataclass
class Wiki:
    """One wiki, and a session against it.

    Args:
        api: The full URL of the wiki's ``api.php``.
    """

    api: str
    _opener: Any = field(default=None, repr=False)
    _token: str | None = field(default=None, repr=False)

    def __post_init__(self) -> None:
        if self._opener is None:
            self._opener = urllib.request.build_opener(
                urllib.request.HTTPCookieProcessor(CookieJar())
            )

    def _call(self, data: dict[str, str], post: bool = False) -> dict[str, Any]:
        payload = {**data, "format": "json"}
        if post:
            request = urllib.request.Request(
                self.api,
                data=urllib.parse.urlencode(payload).encode(),
                headers={"User-Agent": AGENT},
            )
        else:
            query = urllib.parse.urlencode(payload)
            request = urllib.request.Request(
                f"{self.api}?{query}", headers={"User-Agent": AGENT}
            )
        try:
            with self._opener.open(
                request, timeout=WRITE_TIMEOUT if post else TIMEOUT
            ) as answer:
                body: dict[str, Any] = json.loads(answer.read().decode("utf-8"))
        except OSError as error:
            # A timeout, a refused connection, a dropped socket. Raised as the
            # wiki refusing, because that is what a caller can act on: a run
            # half way through an upload has to report what it wrote and keep
            # its record, and an `OSError` climbing past the handler leaves
            # neither -- which is how six pages went up with nothing saying so.
            raise WikiError(f"{self.api}: {error}") from error
        if "error" in body:
            raise WikiError(str(body["error"].get("info", body["error"])))
        return body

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

    def edit(
        self, title: str, text: str, summary: str, content_model: str = ""
    ) -> None:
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

        Raises:
            WikiError: If the wiki refuses, or if nobody has logged in. A run
                that reaches here without a token is a bug rather than a
                condition to work around, and it stops.
        """
        if self._token is None:
            raise WikiError("not logged in")
        payload = {
            "action": "edit",
            "title": title,
            "text": text,
            "summary": summary,
            "bot": "1",
            "token": self._token,
        }
        if content_model:
            payload["contentmodel"] = content_model
        answer = self._call(payload, post=True)
        if answer.get("edit", {}).get("result") != "Success":
            raise WikiError(f"edit refused for {title}: {answer.get('edit')}")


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

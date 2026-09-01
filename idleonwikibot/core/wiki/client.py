"""Talking to a MediaWiki, over its own API and nothing else.

Written against `urllib` rather than a library, because the whole of what this
needs is four calls -- read a page, get a login token, log in, edit -- and a
dependency that can edit a public wiki is a large thing to take on for four
calls.

**Reading needs no account.** The dry run, which is the default, only reads, so
the ordinary case never authenticates at all and there is nothing to leak.

The write path is deliberately dull: one page per call, a failure stops the run
rather than being retried, and the edit is marked as a bot edit so the wiki's
own tools can filter it.
"""

from __future__ import annotations

import json
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from http.cookiejar import CookieJar
from typing import Any

#: How long any one call may take. A wiki that is not answering is a reason to
#: stop, not to wait.
TIMEOUT = 30

#: Sent on every call. A wiki asks bots to say who they are and where to
#: complain, and an unidentified bot is one that gets blocked.
AGENT = "IdleonWikiBot/4.0 (generated page maintenance)"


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
        with self._opener.open(request, timeout=TIMEOUT) as answer:
            body: dict[str, Any] = json.loads(answer.read().decode("utf-8"))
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

    def edit(self, title: str, text: str, summary: str) -> None:
        """Write one page.

        Raises:
            WikiError: If the wiki refuses, or if nobody has logged in. A run
                that reaches here without a token is a bug rather than a
                condition to work around, and it stops.
        """
        if self._token is None:
            raise WikiError("not logged in")
        answer = self._call(
            {
                "action": "edit",
                "title": title,
                "text": text,
                "summary": summary,
                "bot": "1",
                "token": self._token,
            },
            post=True,
        )
        if answer.get("edit", {}).get("result") != "Success":
            raise WikiError(f"edit refused for {title}: {answer.get('edit')}")

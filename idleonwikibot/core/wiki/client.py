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
import time
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Mapping
from dataclasses import dataclass, field
from http.cookiejar import CookieJar
from typing import Any, NotRequired, TypedDict

from pydantic import TypeAdapter, ValidationError

from idleonwikibot.core.extract.game_values import Json

# Re-exported: callers catch the client's errors from the client.
from idleonwikibot.core.wiki.errors import Refused as Refused
from idleonwikibot.core.wiki.errors import WikiError as WikiError
from idleonwikibot.core.wiki.files_client import FileCalls, multipart
from idleonwikibot.core.wiki.ledger import Ledger
from idleonwikibot.core.wiki.pacing import admit
from idleonwikibot.core.wiki.render_client import RenderCalls
from idleonwikibot.core.wiki.sandbox_client import SandboxCalls
from idleonwikibot.core.wiki.write_client import WriteCalls

#: How long a read may take. A wiki that is not answering is a reason to stop,
#: not to wait.
TIMEOUT = 30
#: The post-expand include size past which the wiki stops expanding a page, in bytes.
INCLUDE_CAP = 2_097_152

#: How long a write may take. Longer, because a write is not the same request:
#: a read asks for one page and a write hands one over, and the largest
#: changelog page this project produces is 78,511 characters. Uploading
#: `Changelog/1.20` timed out on exactly that page at 30 seconds, having
#: written the six before it.
WRITE_TIMEOUT = 120


#: Seconds waited before each retry of a call the server answered with a 5xx. A transient
#: server error (the wiki's PHP or database briefly failing) must not end a whole send.
RETRY_WAITS: tuple[float, ...] = (2.0, 5.0, 15.0, 30.0)

#: Actions not repeated after a 5xx: the first attempt may have done the work, and a
#: repeat would do it twice or fail in a way that hides whether it did. A repeated
#: edit or purge is safe: the same text saves nothing new, a second purge only re-renders.
UNREPEATABLE = frozenset({"upload", "delete", "move", "import", "protect", "cargorecreatetables"})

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


@dataclass
class Wiki(WriteCalls, RenderCalls, FileCalls, SandboxCalls):
    """One wiki, and a session against it.

    Args:
        api: The full URL of the wiki's ``api.php``.
    """

    api: str
    _opener: Any = field(default=None, repr=False)
    _token: str | None = field(default=None, repr=False)
    #: The account the credentials logged in as, from the wiki's own answer.
    #: Empty until :meth:`log_in`; the sandbox a deletion is confined to is
    #: built from it, never from a name a caller types.
    account: str = field(default="", repr=False)
    #: The rights the logged-in session holds. A bot password grants a subset
    #: of the account's rights, so a sysop's bot session may lack ``delete``.
    rights: frozenset[str] = field(default=frozenset(), repr=False)
    #: The pages the bot made; loaded from its file when first needed.
    ledger: Ledger | None = field(default=None, repr=False)

    def __post_init__(self) -> None:
        if self._opener is None:
            self._opener = urllib.request.build_opener(
                urllib.request.HTTPCookieProcessor(CookieJar())
            )

    def _listed(self, asked: Mapping[str, str]) -> list[Mapping[str, Json]]:
        """Every row of a ``list=`` query, its continuations followed."""
        params = {"action": "query", **asked}
        found: list[Mapping[str, Json]] = []
        while True:
            rows, more = _listed_page(self._call(params), asked["list"])
            found += rows
            if more is None:
                return found
            params = {**params, **more}

    def move(self, title: str, to: str, reason: str) -> int:
        """Move a page with its subpages and talk pages, each leaving a redirect.

        Returns:
            How many pages moved, subpages included.

        Raises:
            WikiError: If the wiki refuses the page or any subpage, or nobody has logged in.
        """
        if self._token is None:
            raise WikiError("not logged in")
        asked = {
            "action": "move", "from": title, "to": to, "reason": reason,
            "movetalk": "1", "movesubpages": "1", "token": self._token,
        }
        try:
            answer = _MOVED.validate_python(self._call(asked, post=True))["move"]
        except ValidationError as error:
            raise WikiError(f"move refused for {title}: {error}") from error
        subpages = answer.get("subpages", [])
        if refused := [one for one in subpages if "errors" in one]:
            raise WikiError(f"{title} moved, subpages refused: {refused}")
        return 1 + len(subpages)

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        payload = {**data, "format": "json"}
        # Writes and renders are paced across every process (core/wiki/pacing.py): the wiki's one server.
        admit(data)
        if upload is not None:
            encoded, boundary = multipart(payload, *upload)
            request = urllib.request.Request(
                self.api,
                data=encoded,
                headers={
                    "User-Agent": AGENT,
                    "Content-Type": f"multipart/form-data; boundary={boundary}",
                },
            )
        elif post:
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
        repeatable = upload is None and str(data.get("action", "")) not in UNREPEATABLE
        waits = list(RETRY_WAITS) if repeatable else []
        try:
            while True:
                try:
                    with self._opener.open(
                        request, timeout=WRITE_TIMEOUT if post or upload else TIMEOUT
                    ) as answer:
                        body: dict[str, Json] = json.loads(answer.read().decode("utf-8"))
                    break
                except urllib.error.HTTPError as error:
                    if error.code < 500 or not waits:
                        raise
                    pause = waits.pop(0)
                    print(f"  the wiki answered {error.code}; trying again in {pause:g} s", flush=True)
                    time.sleep(pause)
        except OSError as error:
            # A timeout, a refused connection, a dropped socket. Raised as the
            # wiki refusing, because that is what a caller can act on: a run
            # half way through an upload has to report what it wrote and keep
            # its record, and an `OSError` climbing past the handler leaves
            # neither -- which is how six pages went up with nothing saying so.
            raise WikiError(f"{self.api}: {error}") from error
        refused = body.get("error")
        if refused is not None:
            raise WikiError(str(refused.get("info", refused) if isinstance(refused, dict) else refused))
        return body


class _Subpage(TypedDict):
    errors: NotRequired[object]


#: The field is ``from``, so it is written in the functional form.
_Move = TypedDict("_Move", {"from": str, "subpages": NotRequired[list[_Subpage]]})


class _MoveAnswer(TypedDict):
    move: _Move


_MOVED = TypeAdapter(_MoveAnswer)


def _listed_page(body: Mapping[str, Json], listed: str) -> tuple[list[Mapping[str, Json]], dict[str, str] | None]:
    """One answer of a ``list=`` query: its rows, and the continuation it asks for, if any."""
    query = body.get("query")
    rows = query.get(listed) if isinstance(query, dict) else None
    more = body.get("continue")
    return ([one for one in rows if isinstance(one, dict)] if isinstance(rows, list) else [],
            {key: str(value) for key, value in more.items()} if isinstance(more, dict) else None)

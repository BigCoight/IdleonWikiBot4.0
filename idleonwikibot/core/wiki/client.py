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
from collections.abc import Sequence
from dataclasses import dataclass, field
from http.cookiejar import CookieJar
from typing import Any

# Re-exported: callers catch the client's errors from the client.
from idleonwikibot.core.wiki.errors import Refused as Refused
from idleonwikibot.core.wiki.errors import WikiError as WikiError
from idleonwikibot.core.wiki.files_client import FileCalls, multipart
from idleonwikibot.core.wiki.ledger import Entry, Ledger
from idleonwikibot.core.wiki.pacing import wait as pace
from idleonwikibot.core.wiki.sandbox_client import SandboxCalls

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

#: Sent on every call. A wiki asks bots to say who they are and where to
#: complain, and an unidentified bot is one that gets blocked.
#: The namespace the storing pages live in on this wiki. `Data:`, which is
#: local rather than a MediaWiki default, so it is a number rather than a name.
DATA_NAMESPACE = "3000"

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

#: How many pages one read may ask for. MediaWiki's own limit for an account
#: without the ``apihighlimits`` right, and asking for more is refused outright
#: rather than truncated. Reading every page this project writes is three
#: thousand requests one at a time and sixty at this size, on a wiki somebody
#: else pays for.
BATCH = 50

#: How many pages :meth:`Wiki.revisions` asks for with their text. Small,
#: because the largest data page is 1.4 MB.
REVISION_BATCH = 5

#: How many titles one purge call names.
PURGE_BATCH = 20


@dataclass(frozen=True)
class Revision:
    """A page's newest revision."""

    revid: int
    #: The account that saved it.
    user: str
    text: str


@dataclass
class Wiki(FileCalls, SandboxCalls):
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

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        if data.get("action") == "cargorecreatetables" and "createReplacement" in data:
            # Cargo reads any value of the parameter, "0" included, as yes: a staging table
            # is built beside the live one and waits for a switch nobody makes.
            raise Refused("a Cargo table is rebuilt in place: createReplacement is never sent")
        payload = {**data, "format": "json"}
        # Writes and renders are paced across every process (core/wiki/pacing.py): the wiki's one server.
        pace(str(data.get("action", "")))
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
                        body: dict[str, Any] = json.loads(answer.read().decode("utf-8"))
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
        found: list[str] = []
        cont: str | None = None
        while True:
            asked = {
                "action": "query",
                "list": "embeddedin",
                "eititle": module,
                "einamespace": DATA_NAMESPACE,
                "eilimit": "500",
            }
            if cont:
                asked["eicontinue"] = cont
            body = self._call(asked)
            found += [one["title"] for one in body["query"]["embeddedin"]]
            cont = body.get("continue", {}).get("eicontinue")
            if not cont:
                return found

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
        found: list[str] = []
        cont: str | None = None
        while True:
            asked = {
                "action": "query",
                "list": "embeddedin",
                "eititle": title,
                "eilimit": "500",
            }
            if namespace is not None:
                asked["einamespace"] = namespace
            if cont:
                asked["eicontinue"] = cont
            body = self._call(asked)
            found += [one["title"] for one in body["query"]["embeddedin"]]
            cont = body.get("continue", {}).get("eicontinue")
            if not cont:
                return found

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

    def rendered(self, title: str) -> str:
        """A page's rendered HTML, as a reader gets it."""
        body = self._call({"action": "parse", "page": title, "prop": "text"})
        return str(body["parse"]["text"]["*"])

    def rendered_with(self, title: str, text: str, swapped: str, swapped_text: str, model: str) -> str:
        """``text`` rendered as page ``title`` would render it were ``swapped``'s
        text ``swapped_text`` (TemplateSandbox): a page's render before a change
        to a page it reads is saved. Saves nothing."""
        body = self._call({
            "action": "parse", "text": text, "title": title, "prop": "text", "contentmodel": "wikitext",
            "templatesandboxtitle": swapped, "templatesandboxtext": swapped_text,
            "templatesandboxcontentmodel": model,
        }, post=True)
        return str(body["parse"]["text"]["*"])

    def console(self, title: str, content: str, question: str) -> str:
        """What ``question`` prints and returns when run against ``content`` as module
        ``title`` (Scribunto's console, ``p`` being the module): a draft module tried
        before it is saved, through functions no ``#invoke`` reaches. Needs a login;
        saves nothing.

        Raises:
            WikiError: If nobody has logged in, or the draft or the question fails.
        """
        if self._token is None:
            raise WikiError("not logged in")
        body = self._call({
            "action": "scribunto-console", "title": title, "content": content,
            "question": question, "clear": "1", "token": self._token,
        }, post=True)
        if body.get("type") == "error":
            raise WikiError(f"{title}: {body.get('message', body)}")
        return str(body.get("print", "")) + str(body.get("return", ""))

    def include_size(
        self, title: str, text: str, swapped: str = "", swapped_text: str = "", model: str = ""
    ) -> int:
        """The post-expand include size ``text`` renders to as page ``title``, in
        bytes, from the parser's limit report. The wiki stops expanding a page
        at :data:`INCLUDE_CAP`. With ``swapped``, rendered as though that page's
        text were ``swapped_text`` (TemplateSandbox, as :meth:`rendered_with`).
        Saves nothing."""
        query = {
            "action": "parse", "text": text, "title": title, "prop": "limitreportdata", "contentmodel": "wikitext",
        }
        if swapped:
            query |= {"templatesandboxtitle": swapped, "templatesandboxtext": swapped_text,
                      "templatesandboxcontentmodel": model}
        body = self._call(query, post=True)
        for one in body["parse"].get("limitreportdata", []):
            if one.get("name") == "limitreport-postexpandincludesize":
                return int(one["0"])
        raise WikiError(f"{title}: the parser reported no include size")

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
        self, title: str, text: str, summary: str, content_model: str = "", force: bool = False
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


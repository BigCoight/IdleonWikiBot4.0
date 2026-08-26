"""Serve the app: stdlib ``http.server``, jinja2 templates, one process.

Three HTML pages -- the changelog, the rule browser, the data browser -- each
backed by a small JSON API the page's own script fetches and searches
client-side (decision 42: a served page can hand a browser its own data; a
``file://`` one cannot). Every route calls straight into :mod:`app.views`,
which calls straight into the same modules the CLI does; nothing here computes
game data of its own.

Binds to localhost only. This is a single-user tool over a developer's own
archive, not a service anyone else reaches, so there is no authentication and
no option to bind wider.
"""

from __future__ import annotations

import json
import mimetypes
import webbrowser
from dataclasses import asdict
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit

from jinja2 import Environment, FileSystemLoader, select_autoescape

from idleonwikibot import paths
from idleonwikibot.app import build_status, views
from idleonwikibot.extract.images import NotAnImage
from idleonwikibot.store.archive import ARCHIVE_ROOT, Archive, MissingArtefact
from idleonwikibot.store.entry import Artefact
from idleonwikibot.store.images import picture_bytes

TEMPLATES_ROOT = paths.TEMPLATES_ROOT / "app"

_env = Environment(
    loader=FileSystemLoader(TEMPLATES_ROOT),
    autoescape=select_autoescape(["html"]),
)


def _html(name: str, **context: Any) -> bytes:
    return _env.get_template(name).render(**context).encode("utf-8")


def _json(payload: Any) -> bytes:
    """A dataclass, a list of them, or plain JSON data, as UTF-8 bytes.

    The archive's own JSON (``data.json``) is passed straight through; the
    dataclasses `app.views` builds are not JSON-serialisable on their own, so
    those get `dataclasses.asdict` first.
    """
    if hasattr(payload, "__dataclass_fields__"):
        payload = asdict(payload)
    elif isinstance(payload, list):
        payload = [asdict(item) if hasattr(item, "__dataclass_fields__") else item for item in payload]
    return json.dumps(payload).encode("utf-8")


class ArchiveServer(ThreadingHTTPServer):
    """A `ThreadingHTTPServer` carrying the one thing every route needs."""

    def __init__(
        self, address: tuple[str, int], handler: type[BaseHTTPRequestHandler], archive: Archive
    ) -> None:
        super().__init__(address, handler)
        self.archive = archive


class Handler(BaseHTTPRequestHandler):
    #: Narrows the base class's more general `socketserver.BaseServer` type --
    #: an `ArchiveServer` is the only kind this handler is ever attached to.
    server: ArchiveServer

    def log_message(self, format: str, *args: Any) -> None:
        pass  # noqa: A002 - stdlib's signature; a developer tool needs no access log

    def do_GET(self) -> None:
        """Serve one request, turning a missing thing into a 404 with its reason.

        The three caught exceptions are all "you asked for something that is not
        there" -- an unknown label, a bad query value, a capture that never held
        the artefact. Anything else propagates and reaches the terminal, because
        a local read-only app hiding its own bugs behind a 404 helps nobody.
        """
        split = urlsplit(self.path)
        query = {k: v[0] for k, v in parse_qs(split.query).items()}
        try:
            self._route(split.path, query)
        except (KeyError, ValueError, MissingArtefact) as error:
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", str(error).encode("utf-8"))

    def _route(self, path: str, query: dict[str, str]) -> None:
        archive = self.server.archive
        parts = [p for p in path.split("/") if p]

        if not parts:
            self._index(archive)
        elif parts[0] == "changelog" and len(parts) == 3:
            self._changelog_page(
                archive, query.get("old"), query.get("new"), parts[1], parts[2]
            )
        elif parts[0] == "changelog":
            self._changelog(archive, query.get("old"), query.get("new"))
        elif parts[0] == "rules" and len(parts) == 1:
            self._rules_page(archive, query.get("version"))
        elif parts[0] == "data" and len(parts) == 1:
            self._data_page(archive, query.get("version"), query.get("repo"))
        elif parts[0] == "api" and len(parts) >= 3 and parts[1] == "rules":
            self._api_rules(archive, parts[2])
        elif parts[0] == "api" and len(parts) == 4 and parts[1] == "data" and parts[3] == "links":
            self._api_data_links(archive, parts[2])
        elif parts[0] == "api" and len(parts) >= 3 and parts[1] == "data":
            self._api_data(archive, parts[2])
        elif parts[0] == "blob" and len(parts) == 2:
            self._blob(archive, parts[1])
        else:
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"Not found.")

    # ------------------------------------------------------------------
    # pages
    # ------------------------------------------------------------------

    def _index(self, archive: Archive) -> None:
        status = build_status.check(archive)
        body = _html("index.html", status=status, versions=archive.entries())
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _changelog(self, archive: Archive, old: str | None, new: str | None) -> None:
        context = views.changelog_context(archive, old, new)
        body = _html("changelog.html", context=context)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _changelog_page(
        self, archive: Archive, old: str | None, new: str | None, kind: str, slug: str
    ) -> None:
        """One repository's or one function's page of a patch.

        The pair travels in the query string exactly as it does on the index, so
        a link out of one page keeps the comparison it belongs to. A page for a
        pair that has none is a 404 through the `KeyError` the route already
        catches -- a page exists when something changed, so asking for one that
        does not is asking about something this patch did not touch.
        """
        context = views.changelog_page_context(archive, old, new, kind, slug)
        body = _html("changelog_page.html", context=context)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _rules_page(self, archive: Archive, version: str | None) -> None:
        label = views.resolve_label(archive, version, Artefact.RULES)
        body = _html("rules.html", label=label, versions=archive.entries())
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _data_page(self, archive: Archive, version: str | None, repo: str | None) -> None:
        label = views.resolve_label(archive, version, Artefact.DATA)
        body = _html("data.html", label=label, repo=repo, versions=archive.entries())
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    # ------------------------------------------------------------------
    # JSON APIs the page scripts search client-side
    # ------------------------------------------------------------------

    def _api_rules(self, archive: Archive, label: str) -> None:
        context = views.rule_browser_context(archive, label)
        payload = {"detailed": context.detailed, "rules": [asdict(r) for r in context.rules]}
        self._send(HTTPStatus.OK, "application/json", _json(payload))

    def _api_data(self, archive: Archive, label: str) -> None:
        data = archive.by_label(label).read(Artefact.DATA)
        self._send(HTTPStatus.OK, "application/json", _json(data))

    def _api_data_links(self, archive: Archive, label: str) -> None:
        links = views.linked_rules_by_repo(archive, label)
        self._send(HTTPStatus.OK, "application/json", _json(links))

    # ------------------------------------------------------------------
    # blobs
    # ------------------------------------------------------------------

    def _blob(self, archive: Archive, filename: str) -> None:
        """One stored image, as a picture rather than as the pak stored it.

        The pak keeps its contents compressed, so a blob read straight off disk
        is a gzip stream under a `.png` name -- all 16,232 of them (decision 66),
        which is why no preview in this app has ever rendered. `picture_bytes`
        unpacks and caches, so the second request for the same image is a file
        read.
        """
        digest, _, suffix = filename.partition(".")
        try:
            data = picture_bytes(
                archive, views.image_cache(), digest, f".{suffix}" if suffix else ""
            )
        except (FileNotFoundError, ValueError, NotAnImage):
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"No such blob.")
            return
        content_type = mimetypes.guess_type(filename)[0] or "application/octet-stream"
        self._send(HTTPStatus.OK, content_type, data)

    # ------------------------------------------------------------------

    def _send(self, status: HTTPStatus, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def serve(
    port: int = 8000, archive_root: Path = ARCHIVE_ROOT, open_browser: bool = True
) -> None:
    """Run the app until interrupted.

    Args:
        port: Where to listen, on localhost only.
        archive_root: The archive to serve.
        open_browser: Whether to open the index page once the server is up.
    """
    archive = Archive(archive_root)
    server = ArchiveServer(("127.0.0.1", port), Handler, archive)
    url = f"http://127.0.0.1:{port}/"
    print(f"Serving the archive at {archive_root} on {url}")
    print("Ctrl+C to stop.")
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()
    finally:
        server.server_close()

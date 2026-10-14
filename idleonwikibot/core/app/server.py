"""Serve the app: stdlib ``http.server``, jinja2 templates, one process.

Four things. Three HTML pages -- the changelog, the rule browser, the data
browser -- each backed by a small JSON API the page's own script fetches and
searches client-side -- a served page can hand a browser its own data and a
``file://`` one cannot. Every route calls straight into
:mod:`app.views`, which calls straight into the same modules the CLI does;
nothing here computes game data of its own.

The fourth is the command runner: a generated form per command and a streaming
run view. It computes nothing either -- :mod:`app.commands` reads the parser and
:mod:`app.runner` starts a subprocess, so what the app runs is the command line
it shows you.

The labelling screen (:mod:`app.labelling_view`) turns a game table into a
repository: it reads a build's sections, and its save writes the model, the
repository, a test and the side lists into this checkout. The capture view
(:mod:`app.capture_view`) does the same for a fact held in code: a click on the
code, holes named, and its save writes the declaration and a test.

Binds to localhost only. This is a single-user tool over a developer's own
archive, not a service anyone else reaches, so there is no authentication and
no option to bind wider. That was a small claim while the app only read; it is
the load-bearing one now that a POST to it can run ``update``.
"""

from __future__ import annotations

import json
import mimetypes
import webbrowser
from collections.abc import Iterable
from dataclasses import asdict
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlsplit

from jinja2 import Environment, FileSystemLoader, select_autoescape

from idleonwikibot import paths
from idleonwikibot.core.app import (
    build_status,
    capture_view,
    catalogue,
    commands,
    coverage_view,
    fact_code_view,
    facts_view,
    find,
    handlers_view,
    labelling_view,
    runner,
    views,
)
from idleonwikibot.core.diff import pictures
from idleonwikibot.core.export.find_index import INDEX_FILE
from idleonwikibot.core.extract.images import NotAnImage
from idleonwikibot.core.store.archive import ARCHIVE_ROOT, Archive, MissingArtefact
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.images import picture_bytes

TEMPLATES_ROOT = paths.TEMPLATES_ROOT

_env = Environment(
    loader=FileSystemLoader(TEMPLATES_ROOT),
    autoescape=select_autoescape(["html"]),
)


#: How much of a section no repository reads the data page draws.
RAW_ROWS = 500
RAW_TEXT = 200_000
#: Wider than this, with fewer rows than columns, a section is drawn turned.
RAW_WIDE = 12

#: Which top-level section each template belongs to, so the header can mark the
#: current one. Declared rather than derived from the URL: `/commands/update` and
#: `/changelog/data/ItemRepo` are both sub-pages, and a nav that lit up only on
#: the exact path would go dark exactly when you had navigated somewhere.
NAV_SECTION = {
    "changelog.html": "/changelog",
    "changelog_page.html": "/changelog",
    "rederiving.html": "/changelog",
    "rules.html": "/rules",
    "data.html": "/data",
    "find.html": "/find",
    "catalogue.html": "/catalogue",
    "catalogue_entry.html": "/catalogue",
    "review.html": "/review",
    "commands.html": "/commands",
    "command.html": "/commands",
    "not_yet_read_tables.html": "/not-yet-read/tables",
    "not_yet_read_code.html": "/not-yet-read/tables",
    "report.html": "/report",
    "label.html": "/label",
    "label_list.html": "/label",
    "facts.html": "/facts",
    "capture.html": "/capture",
    "fact_code.html": "/facts",
}


def _html(name: str, **context: Any) -> bytes:
    context.setdefault("nav_section", NAV_SECTION.get(name))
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


def _text(error: object) -> bytes:
    return str(error).encode("utf-8")


class ArchiveServer(ThreadingHTTPServer):
    """A `ThreadingHTTPServer` carrying the one thing every route needs."""

    def __init__(
        self,
        address: tuple[str, int],
        handler: type[BaseHTTPRequestHandler],
        archive: Archive,
        exported_root: Path = paths.EXPORTED_ROOT,
        sections_root: Path = paths.SECTIONS_ROOT,
    ) -> None:
        super().__init__(address, handler)
        self.archive = archive
        #: Where the handler page reads from: handlers are re-derived from the
        #: archived bundle, not archived themselves.
        self.exported_root = exported_root
        #: Where the labelling screen reads a build's sections, which a capture
        #: does not hold.
        self.sections_root = sections_root

    @property
    def roots(self) -> labelling_view.Roots:
        return labelling_view.Roots(self.sections_root, self.exported_root, self.archive.root)


class Handler(BaseHTTPRequestHandler):
    #: Narrows the base class's more general `socketserver.BaseServer` type --
    #: an `ArchiveServer` is the only kind this handler is ever attached to.
    server: ArchiveServer

    #: Chunked transfer encoding is an HTTP/1.1 feature, and the run view needs
    #: it: a ten-minute `update` has to appear while it runs, not at the end.
    #: The base class defaults to 1.0. Every other response goes through `_send`,
    #: which has always set an accurate `Content-Length`, so nothing else has to
    #: change for the connection to stay in sync.
    protocol_version = "HTTP/1.1"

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
        except (KeyError, ValueError, FileNotFoundError, MissingArtefact) as error:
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
        elif parts[0] == "handlers" and len(parts) == 1:
            self._handlers_page(archive, query.get("version"))
        elif parts[0] == "report" and len(parts) == 1:
            self._report_page(archive, query.get("version"))
        elif parts[0] == "not-yet-read" and len(parts) == 2 and parts[1] in ("tables", "code"):
            self._not_yet_read_page(
                archive, parts[1], query.get("version"), query.get("new") == "1"
            )
        elif parts[0] == "review" and len(parts) == 1:
            self._review_page(archive, query.get("version"))
        elif parts[0] == "data" and len(parts) == 1:
            self._data_page(
                archive,
                query.get("version"),
                query.get("repo"),
                query.get("section"),
            )
        elif parts[0] == "find" and len(parts) == 1:
            self._find_page(archive, query.get("version"), query.get("q", ""))
        elif parts[0] == "api" and len(parts) == 2 and parts[1] == "find":
            self._api_find(archive, query.get("version"), query.get("q", ""))
        elif parts[0] == "api" and len(parts) == 2 and parts[1] == "find-row":
            self._api_find_row(query.get("version", ""), query.get("repo", ""), query.get("key", ""))
        elif parts[0] == "catalogue" and len(parts) == 1:
            self._catalogue_page(query.get("q", ""))
        elif parts[0] == "catalogue" and len(parts) == 2:
            self._catalogue_entry(archive, unquote(parts[1]), query.get("version"))
        elif parts[0] == "api" and len(parts) >= 3 and parts[1] == "rules":
            self._api_rules(archive, parts[2])
        elif parts[0] == "api" and len(parts) >= 3 and parts[1] == "handlers":
            self._api_handlers(archive, unquote(parts[2]))
        elif parts[0] == "api" and len(parts) == 4 and parts[1] == "data" and parts[3] == "links":
            self._api_data_links(archive, parts[2])
        elif parts[0] == "api" and len(parts) >= 3 and parts[1] == "data":
            self._api_data(archive, parts[2])
        elif parts[0] == "api" and len(parts) == 2 and parts[1] == "running":
            self._api_running()
        elif parts[0] == "capture" and len(parts) == 1:
            self._capture_page(archive, query)
        elif parts == ["facts", "code"]:
            self._fact_code_page(archive, query)
        elif parts[0] == "facts" and len(parts) == 1:
            self._facts_page(query.get("fact"))
        elif parts[0] == "label" and len(parts) == 1:
            self._label_page(
                archive, query.get("version"), query.get("section"), query.get("repo")
            )
        elif parts[0] == "commands" and len(parts) == 1:
            self._commands_page()
        elif parts[0] == "commands":
            self._command_page(archive, [unquote(p) for p in parts[1:]])
        elif parts[0] == "blob" and len(parts) == 2:
            self._blob(archive, parts[1])
        elif parts[0] == "diff" and len(parts) == 3:
            self._picture_diff(archive, parts[1], parts[2])
        else:
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"Not found.")

    # ------------------------------------------------------------------
    # pages
    # ------------------------------------------------------------------

    def _index(self, archive: Archive) -> None:
        status = build_status.check(archive)
        body = _html(
            "index.html",
            status=status,
            releases=views.releases(archive),
            total=len(views.picker_versions(archive)),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _changelog(self, archive: Archive, old: str | None, new: str | None) -> None:
        try:
            context = views.changelog_context(archive, old, new)
        except views.NeedsRederiving as pending:
            self._rederiving(pending)
            return
        body = _html("changelog.html", context=context)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _rederiving(self, pending: views.NeedsRederiving) -> None:
        """The page that builds the comparison you asked for, and shows the wait.

        It does not run the pipeline itself. It renders, and its own script
        posts the real `changelog` command to `/run` -- the one route into the
        pipeline, which holds the single-run lock and records what it ran -- then
        loads the comparison once that exits. So a page view cannot start a
        rebuild that an `update` is unaware of, and what the app runs stays what
        you would have typed.
        """
        body = _html("rederiving.html", pending=pending.pending)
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
        try:
            context = views.changelog_page_context(archive, old, new, kind, slug)
        except views.NeedsRederiving as pending:
            self._rederiving(pending)
            return
        body = _html(
            "changelog_page.html",
            context=context,
            key=views.colour_key(),
            marks=True,
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _review_page(self, archive: Archive, version: str | None) -> None:
        """Every proposal for one capture, worst first.

        Building the table parses the whole bundle, so the first request for a
        label is slow and the rest are not: the archive's bundle for a label
        cannot change, so keeping the built table is keeping a fact rather than
        caching a guess.
        """
        context = views.review_context(archive, version)
        body = _html("review.html", context=context)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _rules_page(self, archive: Archive, version: str | None) -> None:
        label = views.resolve_label(archive, version, Artefact.RULES)
        body = _html(
            "rules.html",
            label=label,
            versions=views.picker_versions(archive),
            key=views.colour_key(),
            marks=False,
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _handlers_page(self, archive: Archive, version: str | None) -> None:
        """The rule browser's page over the handlers that read the game's tables."""
        exported = self.server.exported_root
        body = _html(
            "rules.html",
            kind="handlers",
            nav_section="/handlers",
            label=handlers_view.handler_label(archive, exported, version) or "",
            versions=handlers_view.handler_versions(archive, exported),
            key=views.colour_key(),
            marks=False,
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _report_page(self, archive: Archive, version: str | None) -> None:
        """What the last update of a build found: what broke, what is new, what changed."""
        page = coverage_view.report_page(archive, self.server.exported_root, version)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", _html("report.html", page=page))

    def _not_yet_read_page(
        self, archive: Archive, which: str, version: str | None, new_only: bool
    ) -> None:
        """One of the two "Not yet read" lists, optionally only what is new."""
        page = coverage_view.lists_page(archive, self.server.exported_root, version, new_only)
        body = _html(f"not_yet_read_{which}.html", page=page)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _data_page(
        self,
        archive: Archive,
        version: str | None,
        repo: str | None,
        section: str | None = None,
    ) -> None:
        """The data browser, optionally opened on one repository or one section.

        ``section`` is where a table read in a rule lands. It names a section
        rather than a repository because a section is not always one
        repository -- ``Research`` is built into three -- and the page lists
        what it found rather than choosing between them.
        """
        label = views.resolve_label(archive, version, Artefact.DATA)
        reading = views.repositories_for_section(archive, label, section)
        body = _html(
            "data.html",
            label=label,
            repo=repo,
            section=section,
            reading_section=reading,
            raw=self._raw_section(label, section) if section and not reading else None,
            versions=views.picker_versions(archive),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _raw_section(self, label: str, section: str) -> dict[str, Any] | None:
        """A section no repository reads, as the game ships it, for the page to show.

        Rows of values come back as a grid with the column numbers; any other
        shape as indented JSON. At most :data:`RAW_ROWS` rows are drawn.
        """
        path = self.server.sections_root / label / f"{section}.json"
        if not path.resolve().is_relative_to(self.server.sections_root.resolve()) or not path.is_file():
            return None
        content = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(content, list) and content and all(isinstance(row, list) for row in content):
            width = max(len(row) for row in content)
            if width > len(content) and width > RAW_WIDE:
                # A few very long rows read better turned: one line per column.
                turned = [
                    [str(row[i]) if i < len(row) else "" for row in content]
                    for i in range(min(width, RAW_ROWS))
                ]
                return {"rows": turned, "width": len(content), "total": width, "turned": True}
            return {
                "rows": [[str(cell) for cell in row] for row in content[:RAW_ROWS]],
                "width": width,
                "total": len(content),
                "turned": False,
            }
        text = json.dumps(content, indent=1, ensure_ascii=False)
        return {"text": text[:RAW_TEXT], "cut": len(text) > RAW_TEXT}

    def _indexed(self, archive: Archive, version: str | None) -> tuple[str, list[str]]:
        """The build a search means, and the builds that have an index."""
        exported = self.server.exported_root
        offered = [
            entry.label
            for entry in views.picker_versions(archive)
            if (exported / entry.label / INDEX_FILE).is_file()
        ]
        if version:
            archive.by_label(version)
            return version, offered
        if not offered:
            raise FileNotFoundError(
                "No build has a search index yet. "
                "`python -m idleonwikibot export` writes one."
            )
        return offered[0], offered

    def _find_page(self, archive: Archive, version: str | None, query: str) -> None:
        """Find a value anywhere the game keeps one."""
        try:
            label, offered = self._indexed(archive, version)
            result: find.Result | None = (
                find.search(self.server.exported_root / label, label, query) if query.strip() else None
            )
            problem = ""
        except FileNotFoundError as error:
            label, offered, result, problem = version or "", [], None, str(error)
        body = _html(
            "find.html",
            label=label,
            versions=offered,
            query=query,
            result=result,
            problem=problem,
            forms=find.FORMS,
            per_group=find.PER_GROUP,
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _api_find(self, archive: Archive, version: str | None, query: str) -> None:
        label, _ = self._indexed(archive, version)
        result = find.search(self.server.exported_root / label, label, query)
        self._send(HTTPStatus.OK, "application/json", _json(find.as_json(result)))

    def _api_find_row(self, label: str, repo: str, key: str) -> None:
        """A row a search hit names, flattened, for the hit to open in place."""
        directory = self.server.exported_root / label
        if not (directory / "repo" / f"{repo}.json").resolve().is_relative_to(directory.resolve()):
            raise KeyError(repo)
        self._send(HTTPStatus.OK, "application/json", _json(find.row_of(directory, repo, key)))

    def _catalogue_page(self, query: str) -> None:
        body = _html(
            "catalogue.html",
            query=query,
            found=catalogue.search(query),
            total=len(catalogue.entries()),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _catalogue_entry(self, archive: Archive, name: str, version: str | None) -> None:
        entry = catalogue.entries()[name]  # KeyError is the 404
        exported = self.server.exported_root
        labels = catalogue.builds(exported)
        label = version if version in labels else (labels[-1] if labels else "")
        body = _html(
            "catalogue_entry.html",
            entry=entry,
            label=label,
            health=catalogue.health(exported, name),
            reads=catalogue.reading_rules(exported, label, entry) if label else {"rules": [], "handlers": []},
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _label_page(
        self,
        archive: Archive,
        version: str | None,
        section: str | None,
        repo: str | None,
    ) -> None:
        """The labelling screen on one section or repository, or the list of sections."""
        label = views.resolve_label(archive, version, Artefact.DATA)
        versions = views.picker_versions(archive)
        roots = self.server.roots
        if not section and not repo:
            body = _html(
                "label_list.html",
                label=label,
                versions=versions,
                sections=labelling_view.section_rows(roots, label),
            )
        else:
            body = _html(
                "label.html",
                label=label,
                versions=versions,
                context=labelling_view.page_context(roots, label, section, repo),
            )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _capture_page(self, archive: Archive, query: dict[str, str]) -> None:
        """A body drawn to click, from a rule, a handler or a string it holds."""
        context = capture_view.page_context(archive, query) if query else {
            "label": "", "query": {}, "error": None, "found": []}
        body = _html("capture.html", context=context, systems=capture_view.systems(paths.REPO_ROOT))
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _fact_code_page(self, archive: Archive, query: dict[str, str]) -> None:
        """One fact drawn on the code it reads, on one build."""
        context = fact_code_view.page_context(archive, query)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", _html("fact_code.html", context=context))

    def _facts_page(self, fact: str | None) -> None:
        """Every fact's history over the archived builds, or one fact's."""
        detail = facts_view.detail(fact) if fact else None
        body = _html("facts.html", rows=facts_view.rows(), detail=detail)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    # ------------------------------------------------------------------
    # JSON APIs the page scripts search client-side
    # ------------------------------------------------------------------

    def _api_rules(self, archive: Archive, label: str) -> None:
        context = views.rule_browser_context(archive, label)
        payload = {"detailed": context.detailed, "rules": [asdict(r) for r in context.rules]}
        self._send(HTTPStatus.OK, "application/json", _json(payload))

    def _api_handlers(self, archive: Archive, label: str) -> None:
        """One capture's handlers, or none where they were never written.

        None is an answer and not a 404: the page says which command writes
        them, which is what a reader asking needs.
        """
        try:
            rows = handlers_view.handler_views(archive, self.server.exported_root, label)
        except FileNotFoundError:
            rows = []
        payload = {"detailed": True, "rules": [asdict(one) for one in rows]}
        self._send(HTTPStatus.OK, "application/json", _json(payload))

    def _api_data(self, archive: Archive, label: str) -> None:
        data = archive.by_label(label).read(Artefact.DATA)
        self._send(HTTPStatus.OK, "application/json", _json(data))

    def _api_data_links(self, archive: Archive, label: str) -> None:
        links = views.linked_rules_by_repo(archive, label)
        self._send(HTTPStatus.OK, "application/json", _json(links))

    # ------------------------------------------------------------------
    # commands
    # ------------------------------------------------------------------

    def _api_running(self) -> None:
        """What is running, for the strip every page shows.

        Deliberately tiny and deliberately uncached: it is polled every two
        seconds by every open tab, and the whole answer is a command line and a
        timestamp. `{}` when nothing is running, rather than a 404 -- "nothing
        is running" is an answer, and a 404 in the console every two seconds on
        an idle app is noise nobody can act on.
        """
        running = runner.current()
        payload = (
            {}
            if running is None
            else {"command": running.command_line, "started": running.started}
        )
        self._send(HTTPStatus.OK, "application/json", _json(payload))

    def _commands_page(self) -> None:
        body = _html(
            "commands.html",
            groups=commands.by_group(),
            withheld=commands.WITHHELD,
            running=runner.current(),
            runs=runner.recent_runs(),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _command_page(self, archive: Archive, parts: list[str]) -> None:
        """One command's generated form.

        An unknown name is the `KeyError` `do_GET` already turns into a 404, and
        a withheld command reports the reason it is withheld rather than reading
        as a typo.
        """
        spec = commands.find(" ".join(parts))
        # `--version` names an archived build, so the form offers the labels
        # rather than a free text box. What
        # each capture can actually serve goes with them: a label whose capture
        # holds no rules is a real answer to "why did that not work", and
        # showing it here is cheaper than finding out from a failed run.
        body = _html(
            "command.html",
            spec=spec,
            running=runner.current(),
            versions=views.version_choices(archive),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def do_POST(self) -> None:
        """Run a command, record a review decision, or preview or save labels.

        GET is every other route because the rest of the app reads. These
        change something on disk -- a subprocess, an override entry, the
        labelled table's files -- so they are POSTs, and they are the only
        places in the server a request can.
        """
        split = urlsplit(self.path)
        path = split.path.rstrip("/")
        if path not in ("/run", "/review/decide", "/label/preview", "/label/save", "/capture/offer", "/capture/save"):
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"Not found.")
            return
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode("utf-8")
        if path.startswith("/label/"):
            self._label(path, body)
            return
        if path.startswith("/capture/"):
            self._capture(path, body)
            return
        values = {k: v[0] for k, v in parse_qs(body, keep_blank_values=True).items()}
        if path == "/review/decide":
            self._decide(values)
            return
        self._run(values)

    def _label(self, path: str, body: str) -> None:
        """Preview or save the labels a labelling page posted, as JSON.

        A refusal -- labels with problems, a file in the way -- is an answer,
        not an error: it comes back with every reason, for the page to show.
        """
        try:
            payload = json.loads(body)
            roots = self.server.roots
            if path == "/label/preview":
                answer = labelling_view.preview_payload(roots, payload)
            else:
                answer = labelling_view.save_payload(roots, payload)
        except (KeyError, ValueError) as error:
            self._send(HTTPStatus.BAD_REQUEST, "text/plain; charset=utf-8", _text(error))
            return
        self._send(HTTPStatus.OK, "application/json", _json(answer))

    def _capture(self, path: str, body: str) -> None:
        """Offer shapes for a selection, or save one, as JSON.

        A save writes the declaration and its test into this checkout; a
        refusal comes back with its reasons and writes nothing.
        """
        try:
            payload = json.loads(body)
            archive = self.server.archive
            if path == "/capture/offer":
                answer = capture_view.offer_payload(archive, payload)
            else:
                answer = capture_view.save_payload(archive, payload, paths.REPO_ROOT)
        except (KeyError, ValueError, FileNotFoundError, MissingArtefact) as error:
            self._send(HTTPStatus.BAD_REQUEST, "text/plain; charset=utf-8", _text(error))
            return
        self._send(HTTPStatus.OK, "application/json", _json(answer))

    def _decide(self, values: dict[str, str]) -> None:
        """Confirm or reject **one** proposal.

        One key per request, and there is no shape of request that carries
        several. That is the "no bulk accept" rule as an absent code path rather
        than a remembered check: a page cannot grow a button the server will not
        answer.

        No typed confirmation: typing a label back is an act about *a whole
        capture*, and what is being asked here
        is already an act about one named thing with its evidence beside it. It
        writes one entry into a file under `overrides/`, which is in git and has
        a second copy; nothing here reaches `archive/`.
        """
        from idleonwikibot.core.naming.store import NotStorable

        try:
            written = views.record_decision(
                self.server.archive,
                values.get("version") or None,
                values.get("subject", ""),
                values.get("key", ""),
                values.get("verdict", ""),
            )
        except (KeyError, ValueError, NotStorable, MissingArtefact) as error:
            self._send(
                HTTPStatus.BAD_REQUEST, "text/plain; charset=utf-8", _text(error)
            )
            return
        self._send(HTTPStatus.OK, "text/plain; charset=utf-8", _text(written))

    def _run(self, values: dict[str, str]) -> None:
        """Check, claim the one run slot, and stream.

        The order matters. Everything that can refuse does so before a single
        byte of the response is written, because once the stream is open the
        status line is already sent and a refusal can only be prose in the
        output. So an unknown command is a 400, an unconfirmed one a 403, and a
        second concurrent run a 409 -- all of them before `execute` starts.
        """
        try:
            spec = commands.find(values.get("command", ""))
            runner.check_confirmation(spec, values)
            argv = runner.argv_for(spec, values)
        except (KeyError, runner.ArgumentError) as error:
            self._send(
                HTTPStatus.BAD_REQUEST, "text/plain; charset=utf-8", _text(error)
            )
            return
        except runner.ConfirmationError as error:
            self._send(HTTPStatus.FORBIDDEN, "text/plain; charset=utf-8", _text(error))
            return

        try:
            with runner.claim(runner.display(argv)):
                self._stream(runner.execute(argv))
        except runner.BusyError as error:
            self._send(HTTPStatus.CONFLICT, "text/plain; charset=utf-8", _text(error))

    def _stream(self, lines: Iterable[str]) -> None:
        """Send lines as they arrive, chunked.

        Buffering the whole run and sending it at the end would need no chunking
        and would defeat the point: `update` takes minutes, and a page that
        shows nothing until it finishes cannot be told from one that has hung.
        """
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Transfer-Encoding", "chunked")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        for line in lines:
            self._chunk(f"{line}\n".encode())
        self.wfile.write(b"0\r\n\r\n")
        self.wfile.flush()

    def _chunk(self, payload: bytes) -> None:
        self.wfile.write(f"{len(payload):x}\r\n".encode("ascii"))
        self.wfile.write(payload)
        self.wfile.write(b"\r\n")
        self.wfile.flush()

    # ------------------------------------------------------------------
    # blobs
    # ------------------------------------------------------------------

    def _blob(self, archive: Archive, filename: str) -> None:
        """One stored image, as a picture rather than as the pak stored it.

        The pak keeps its contents compressed, so a blob read straight off disk
        is a gzip stream under a `.png` name -- all 16,232 of them, which is
        why a preview reading one directly renders nothing. `picture_bytes`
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

    def _picture_diff(self, archive: Archive, old: str, filename: str) -> None:
        """The third pane for one redrawn picture: where its pixels changed.

        Computed rather than stored, so it cannot be a blob. A route rather
        than a `data:` URI in the page: eighteen pictures inside one document
        is about 1.5 MB of base64 that no browser can cache, built again on
        every page load.

        A pair of different sizes 409s rather than 404s. There is nothing
        missing -- both pictures are here -- and what cannot be done is laying
        one over the other; the page says so in words and never asks for this,
        so reaching it at all means somebody typed the URL.
        """
        new, _, suffix = filename.partition(".")
        suffix = f".{suffix}" if suffix else ""
        try:
            cache = views.image_cache()
            data = pictures.render(
                picture_bytes(archive, cache, old, suffix),
                picture_bytes(archive, cache, new, suffix),
            )
        except (FileNotFoundError, ValueError, NotAnImage, OSError) as error:
            if isinstance(error, pictures.Unalignable):
                self._send(
                    HTTPStatus.CONFLICT,
                    "text/plain; charset=utf-8",
                    str(error).encode("utf-8"),
                )
                return
            self._send(
                HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"No such pair."
            )
            return
        self._send(HTTPStatus.OK, "image/png", data)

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

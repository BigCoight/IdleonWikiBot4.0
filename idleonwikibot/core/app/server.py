"""Serve the app: stdlib ``http.server``, jinja2 templates, one process.

Four things. Three HTML pages -- the changelog, the rule browser, the data
browser -- each backed by a small JSON API the page's own script fetches and
searches client-side -- a served page can hand a browser its own data and a
``file://`` one cannot. Every route calls straight into
:mod:`app.views`, which calls straight into the same modules the CLI does;
nothing here computes game data of its own.

The fourth is the command runner: a generated form per command, run as a
background job (:mod:`app.jobs`) the page follows with a live bar, a cancel
button and a log. It computes nothing either -- :mod:`app.commands` reads the
parser and :mod:`app.runner` builds the argv, so what the app runs is the
command line it shows you. No request does long work inline: work that takes
more than a moment is a job, and the request that asks for it returns at once.
The job and commit routes live in :mod:`app.work_routes`.

A page whose artefact is not made yet says what is missing and offers the
command that makes it (:func:`render.missing`); a route that raises answers
with a page naming the error, and the traceback goes to the terminal.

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

import sys
import threading
import traceback
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlsplit

from idleonwikibot import paths
from idleonwikibot.core.app import (
    capture_view,
    catalogue,
    jobs,
    labelling_view,
    preparing,
    render,
)
from idleonwikibot.core.app.browse_routes import BrowseRoutes
from idleonwikibot.core.app.capture_routes import CaptureRoutes
from idleonwikibot.core.app.changelog_routes import ChangelogRoutes
from idleonwikibot.core.app.find_routes import FindRoutes
from idleonwikibot.core.app.subject_routes import SubjectRoutes
from idleonwikibot.core.app.update_routes import UpdateRoutes
from idleonwikibot.core.app.work_routes import WorkRoutes
from idleonwikibot.core.extract.fact_history import HISTORY_ROOT
from idleonwikibot.core.store import update_checklist
from idleonwikibot.core.store.archive import ARCHIVE_ROOT, Archive
from idleonwikibot.core.store.archived_version import MissingArtefact

TEMPLATES_ROOT = paths.TEMPLATES_ROOT


NAV_SECTION = render.NAV_SECTION
_env = render._env
_html = render.html
_json = render.json_bytes
_text = render.text


#: The first path parts :meth:`Handler._route_work` answers.
WORK = ("jobs", "commit", "capture", "facts", "label", "commands", "subjects", "blob", "diff")


class ArchiveServer(ThreadingHTTPServer):
    """A `ThreadingHTTPServer` carrying the one thing every route needs."""

    def __init__(
        self,
        address: tuple[str, int],
        handler: type[BaseHTTPRequestHandler],
        archive: Archive,
        exported_root: Path = paths.EXPORTED_ROOT,
        sections_root: Path = paths.SECTIONS_ROOT,
        job_logs: Path = paths.JOB_LOGS,
        run_log: Path = paths.RUN_LOG,
        repo_root: Path = paths.REPO_ROOT,
        updates_root: Path = update_checklist.UPDATES_ROOT,
        history_root: Path = HISTORY_ROOT,
    ) -> None:
        super().__init__(address, handler)
        self.archive = archive
        #: Where the handler page reads from: handlers are re-derived from the
        #: archived bundle, not archived themselves.
        self.exported_root = exported_root
        #: Where the labelling screen reads a build's sections, which a capture
        #: does not hold.
        self.sections_root = sections_root
        #: The checkout the commit view shows, and where jobs run.
        self.repo_root = repo_root
        #: Each build's checklist, publish plans and sandbox records.
        self.updates_root = updates_root
        #: Where the facts pages read each fact's history over the builds.
        self.history_root = history_root
        self.jobs = jobs.Jobs(job_logs, run_log, cwd=repo_root)
        #: The touched-tests job for each set of changes, by its fingerprint.
        self.test_runs: dict[str, str] = {}
        #: Set once the package's repositories, facts and commands are imported.
        #: Importing them takes seconds and happens once per process, so it is
        #: done here, beside the server, rather than in the first request
        #: that needs them.
        self.warm = threading.Event()
        threading.Thread(target=self._warm_up, name="warm-up", daemon=True).start()

    def _warm_up(self) -> None:
        from idleonwikibot.facts._core.registry import all_facts
        from idleonwikibot.repos._core.registry import all_repositories

        try:
            all_repositories()
            all_facts()
            catalogue.entries()
            render.nav()
        finally:
            self.warm.set()

    @property
    def roots(self) -> labelling_view.Roots:
        return labelling_view.Roots(self.sections_root, self.exported_root, self.archive.root)


class Handler(ChangelogRoutes, BrowseRoutes, FindRoutes, UpdateRoutes, CaptureRoutes, SubjectRoutes, WorkRoutes):
    #: Narrows the base class's more general `socketserver.BaseServer` type --
    #: an `ArchiveServer` is the only kind this handler is ever attached to.
    server: ArchiveServer

    #: Every response but an event stream goes through `_send`, which sets an
    #: accurate `Content-Length`, so the connection stays in sync and is kept.
    #: An event stream says `Connection: close` and ends the connection.
    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args: Any) -> None:
        pass  # noqa: A002 - stdlib's signature; a developer tool needs no access log

    def do_GET(self) -> None:
        """Serve one request; a missing thing is a page saying what makes it.

        An unknown name or a bad query value (``KeyError``, ``ValueError``) is a
        404: nothing answers at that address. A file not made yet
        (``FileNotFoundError``, ``MissingArtefact``) is the page that exists,
        saying what is missing and offering the command that makes it. Any
        other error is a 500 page naming it, with the traceback printed to the
        terminal: a local app hiding its own bugs helps nobody, and an empty
        response tells nobody anything. ``/api``, ``/blob`` and ``/diff`` are
        read by scripts and answer in plain text.
        """
        split = urlsplit(self.path)
        query = {k: v[0] for k, v in parse_qs(split.query).items()}
        plain = split.path.startswith(("/api/", "/blob/", "/diff/"))
        try:
            with preparing.answering():
                self._route(split.path, query)
        except (KeyError, ValueError, FileNotFoundError, MissingArtefact) as error:
            absent = isinstance(error, (KeyError, ValueError))
            status = HTTPStatus.NOT_FOUND if absent or plain else HTTPStatus.OK
            if plain:
                self._send(status, "text/plain; charset=utf-8", _text(error))
            else:
                body = render.missing(split.path, str(error), found=not absent)
                self._send(status, "text/html; charset=utf-8", body)
        except preparing.Preparing as pending:
            if plain:
                self._send(HTTPStatus.ACCEPTED, "application/json",
                           _json({"preparing": pending.what, **pending.progress()}))
            else:
                self._send(HTTPStatus.OK, "text/html; charset=utf-8",
                           _html("preparing.html", what=pending.what, progress=pending.progress(),
                                 nav_section=None))
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            return
        except Exception as error:  # noqa: BLE001 - answered with a page; printed in full
            traceback.print_exc(file=sys.stderr)
            self._send(
                HTTPStatus.INTERNAL_SERVER_ERROR,
                "text/html; charset=utf-8",
                render.failed(split.path, error),
            )

    def _route(self, path: str, query: dict[str, str]) -> None:
        archive = self.server.archive
        parts = [p for p in path.split("/") if p]

        if not parts:
            self._index(archive)
        elif parts[0] == "api":
            self._route_api(parts, query)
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
        elif parts[0] == "update-checklist" and len(parts) == 1:
            self._update_checklist_page(archive, query.get("version"))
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
        elif parts[0] == "catalogue" and len(parts) == 1:
            self._catalogue_page(query.get("q", ""))
        elif parts[0] == "catalogue" and len(parts) == 2:
            self._catalogue_entry(archive, unquote(parts[1]), query.get("version"))
        elif parts[0] in WORK:
            self._route_work(archive, parts, query)
        else:
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"Not found.")

    def _route_work(self, archive: Archive, parts: list[str], query: dict[str, str]) -> None:
        """The pages that start or show work: jobs, commits, captures, labels, commands, subjects."""
        if parts[0] == "jobs" and len(parts) == 1:
            self._jobs_page()
        elif parts[0] == "jobs" and len(parts) == 2:
            self._job_page(parts[1])
        elif parts[0] == "jobs" and len(parts) == 3 and parts[2] == "log":
            self._job_log(parts[1])
        elif parts[0] == "commit" and len(parts) == 1:
            self._commit_page()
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
        elif parts[0] == "subjects":
            self._subjects_get(parts, query)
        elif parts[0] == "blob" and len(parts) == 2:
            self._blob(archive, parts[1])
        elif parts[0] == "diff" and len(parts) == 3:
            self._picture_diff(archive, parts[1], parts[2])
        else:
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"Not found.")

    def _route_api(self, parts: list[str], query: dict[str, str]) -> None:
        """``/api/...``: the JSON a page reads after it loads."""
        archive = self.server.archive
        if len(parts) == 2 and parts[1] == "find":
            self._api_find(archive, query.get("version"), query.get("q", ""))
        elif len(parts) == 2 and parts[1] == "find-row":
            self._api_find_row(query.get("version", ""), query.get("repo", ""), query.get("key", ""))
        elif len(parts) >= 3 and parts[1] == "rules":
            self._api_rules(archive, parts[2])
        elif len(parts) >= 3 and parts[1] == "handlers":
            self._api_handlers(archive, unquote(parts[2]))
        elif len(parts) == 4 and parts[1] == "data" and parts[3] == "links":
            self._api_data_links(archive, parts[2])
        elif len(parts) >= 3 and parts[1] == "data":
            self._api_data(archive, parts[2])
        elif len(parts) == 2 and parts[1] == "jobs":
            self._api_jobs()
        elif len(parts) == 4 and parts[1] == "jobs" and parts[3] == "events":
            self._events(parts[2], query)
        elif len(parts) == 2 and parts[1] == "commit":
            self._api_commit()
        elif parts[1:] == ["capture", "marks"]:
            marks = capture_view.marks_payload(archive, query.get("version"))
            self._send(HTTPStatus.OK, "application/json", _json(marks))
        elif parts[:2] == ["api", "subjects"]:
            self._subjects_get(parts, query)
        else:
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"Not found.")


    def do_POST(self) -> None:
        """Start or cancel a job, record a review decision, save labels, or commit.

        GET is every other route because the rest of the app reads. These
        change something -- a job, an override entry, the labelled table's
        files, a commit -- so they are POSTs, and they are the only places in
        the server a request can.
        """
        split = urlsplit(self.path)
        path = split.path.rstrip("/")
        if path not in (
            "/run", "/jobs/cancel", "/review/decide", "/label/rows", "/label/preview", "/label/save",
            "/capture/offer", "/capture/save",
            "/commit", "/commit/undo", "/commit/push", "/commit/tests",
            "/subjects/draft", "/subjects/preview", "/subjects/write",
            "/updates/tick", "/questions/add",
        ):
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"Not found.")
            return
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode("utf-8")
        with preparing.answering():
            self._post(path, body)

    def _post(self, path: str, body: str) -> None:
        if path in ("/updates/tick", "/questions/add"):
            self._update_post(path, body)
            return
        if path.startswith("/subjects/"):
            self._subjects_post(path, body)
            return
        if path.startswith("/commit"):
            self._commit_post(path, body)
            return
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
        if path == "/jobs/cancel":
            self._cancel(values)
            return
        self._run(values)

    # ------------------------------------------------------------------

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

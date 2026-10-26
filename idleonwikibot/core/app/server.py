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

import json
import mimetypes
import sys
import threading
import traceback
import webbrowser
from dataclasses import asdict
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlsplit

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
    jobs,
    labelling_view,
    preparing,
    render,
    runner,
    update_view,
)
from idleonwikibot.core.app.subject_routes import SubjectRoutes
from idleonwikibot.core.app.views.asset_previews import image_cache
from idleonwikibot.core.app.views.changelog import (
    changelog_context,
    changelog_page_context,
    colour_key,
)
from idleonwikibot.core.app.views.common import picker_versions, resolve_label
from idleonwikibot.core.app.views.data import linked_rules_by_repo
from idleonwikibot.core.app.views.rederiving import NeedsRederiving
from idleonwikibot.core.app.views.review import record_decision, review_context
from idleonwikibot.core.app.views.rules import (
    repositories_for_section,
    rule_browser_context,
)
from idleonwikibot.core.app.views.versions import releases, version_choices
from idleonwikibot.core.app.work_routes import WorkRoutes
from idleonwikibot.core.diff import pictures
from idleonwikibot.core.export.find_index import INDEX_FILE
from idleonwikibot.core.extract.fact_history import HISTORY_ROOT
from idleonwikibot.core.extract.images import NotAnImage
from idleonwikibot.core.store import update_checklist
from idleonwikibot.core.store.archive import ARCHIVE_ROOT, Archive, MissingArtefact
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.images import picture_bytes

TEMPLATES_ROOT = paths.TEMPLATES_ROOT

#: How much of a section no repository reads the data page draws.
RAW_ROWS = 500
RAW_TEXT = 200_000
#: Wider than this, with fewer rows than columns, a section is drawn turned.
RAW_WIDE = 12

NAV_SECTION = render.NAV_SECTION
_env = render._env
_html = render.html
_json = render.json_bytes
_text = render.text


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
        from idleonwikibot.facts.registry import all_facts
        from idleonwikibot.repos.registry import all_repositories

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


class Handler(SubjectRoutes, WorkRoutes):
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
        elif parts[0] == "api" and len(parts) == 2 and parts[1] == "jobs":
            self._api_jobs()
        elif parts[0] == "api" and len(parts) == 4 and parts[1] == "jobs" and parts[3] == "events":
            self._events(parts[2], query)
        elif parts[0] == "api" and len(parts) == 2 and parts[1] == "commit":
            self._api_commit()
        elif parts[0] == "api" and parts[1:] == ["capture", "marks"]:
            marks = capture_view.marks_payload(archive, query.get("version"))
            self._send(HTTPStatus.OK, "application/json", _json(marks))
        elif parts[0] == "jobs" and len(parts) == 1:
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
        elif parts[0] == "subjects" or parts[:2] == ["api", "subjects"]:
            self._subjects_get(parts, query)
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
        """The update page while an update is due or half done; the captures otherwise.

        Due: a game is installed and its build is not captured. Half done: the
        newest build with a report has a publish step not ticked.
        """
        status = build_status.check(archive)
        page = coverage_view.report_page(archive, self.server.exported_root, None)
        if page.label is not None:
            update = self._update(page.label)
            if (status.found and not status.up_to_date) or update.publishing_left:
                self._send(HTTPStatus.OK, "text/html; charset=utf-8",
                           _html("report.html", page=page, update=update, status=status,
                                 wiki=update_view.page_url()))
                return
        body = _html(
            "index.html",
            status=status,
            releases=releases(archive),
            total=len(picker_versions(archive)),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _changelog(self, archive: Archive, old: str | None, new: str | None) -> None:
        held = len(picker_versions(archive))
        if held < 2:
            # Not made yet rather than not found: the next capture makes it.
            raise FileNotFoundError(
                f"The archive holds {held} capture(s) and a changelog compares two."
            )
        try:
            context = changelog_context(archive, old, new)
        except NeedsRederiving as pending:
            self._rederiving(pending)
            return
        body = _html("changelog.html", context=context)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _rederiving(self, pending: NeedsRederiving) -> None:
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
            context = changelog_page_context(archive, old, new, kind, slug)
        except NeedsRederiving as pending:
            self._rederiving(pending)
            return
        body = _html(
            "changelog_page.html",
            context=context,
            key=colour_key(),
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
        context = review_context(archive, version)
        body = _html("review.html", context=context)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _rules_page(self, archive: Archive, version: str | None) -> None:
        label = resolve_label(archive, version, Artefact.RULES)
        body = _html(
            "rules.html",
            label=label,
            versions=picker_versions(archive),
            key=colour_key(),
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
            key=colour_key(),
            marks=False,
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _report_page(self, archive: Archive, version: str | None) -> None:
        """What the last update of a build found: what broke, what is new, what changed."""
        page = coverage_view.report_page(archive, self.server.exported_root, version)
        update = self._update(page.label) if page.label else None
        self._send(HTTPStatus.OK, "text/html; charset=utf-8",
                   _html("report.html", page=page, update=update, status=None,
                         wiki=update_view.page_url()))

    def _update_checklist_page(self, archive: Archive, version: str | None) -> None:
        """The checklist ``update-checklist`` wrote for a build, as it wrote it."""
        label = version or coverage_view.report_page(archive, self.server.exported_root, None).label or ""
        path = self.server.repo_root / ".claude" / "context" / "updates" / f"{label}-checklist.md"
        text = path.read_text(encoding="utf-8") if label and path.is_file() else ""
        self._send(HTTPStatus.OK, "text/html; charset=utf-8",
                   _html("update_checklist.html", label=label, text=text, path=path.as_posix()))

    def _update(self, label: str) -> update_view.UpdatePage:
        return update_view.page(label, self.server.exported_root, self.server.repo_root, self.server.updates_root)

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
        label = resolve_label(archive, version, Artefact.DATA)
        reading = repositories_for_section(archive, label, section)
        body = _html(
            "data.html",
            label=label,
            repo=repo,
            section=section,
            reading_section=reading,
            raw=self._raw_section(label, section) if section and not reading else None,
            versions=picker_versions(archive),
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
            for entry in picker_versions(archive)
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
        label = resolve_label(archive, version, Artefact.DATA)
        versions = picker_versions(archive)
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
        context = fact_code_view.page_context(archive, query, self.server.history_root)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", _html("fact_code.html", context=context))

    def _facts_page(self, fact: str | None) -> None:
        """Every fact's history over the archived builds, or one fact's."""
        detail = facts_view.detail(fact, self.server.history_root) if fact else None
        body = _html("facts.html", rows=facts_view.rows(self.server.history_root), detail=detail)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    # ------------------------------------------------------------------
    # JSON APIs the page scripts search client-side
    # ------------------------------------------------------------------

    def _api_rules(self, archive: Archive, label: str) -> None:
        """One capture's rules laid out for the browser: seconds once, so prepared."""

        def make() -> bytes:
            context = rule_browser_context(archive, label)
            return _json({"detailed": context.detailed, "rules": [asdict(r) for r in context.rules]})

        held = archive.by_label(label).path(Artefact.RULES)
        stamp = held.stat().st_mtime if held.is_file() else None
        body = preparing.ready(
            "rules", (str(archive.root), label, stamp), f"Laying out the rules of {label}", make
        )
        self._send(HTTPStatus.OK, "application/json", body)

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
        links = linked_rules_by_repo(archive, label)
        self._send(HTTPStatus.OK, "application/json", _json(links))

    # ------------------------------------------------------------------
    # commands
    # ------------------------------------------------------------------

    def _commands_page(self) -> None:
        body = _html(
            "commands.html",
            groups=commands.by_group(),
            withheld=commands.WITHHELD,
            current=self.server.jobs.current(),
            waiting=self.server.jobs.waiting(),
            runs=self.server.jobs.recent_runs(),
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
            versions=version_choices(archive),
            nav_section=render.section_for(f"/commands/{spec.slug}"),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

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

    def _update_post(self, path: str, body: str) -> None:
        """Tick a stored checklist step by hand, or file a question; JSON either way.

        Measured steps are not ticked by hand: what they measure is the answer.
        """
        try:
            payload = json.loads(body)
            if not isinstance(payload, dict) or not payload:
                raise ValueError("an empty request does nothing here")
            if path == "/questions/add":
                answer: dict[str, Any] = {"filed": update_view.file_question(payload)}
            else:
                step = str(payload.get("step", ""))
                if step not in update_checklist.KEYS or any(
                    one.key == step and one.measured for one in update_checklist.STEPS
                ):
                    raise ValueError(f"{step!r} is not a step ticked by hand")
                label = str(payload.get("label", ""))
                self.server.archive.by_label(label)
                held = update_checklist.mark(label, step, payload.get("done") is True, self.server.updates_root)
                answer = {"ticked": held.ticked}
        except (KeyError, ValueError) as error:
            self._send(HTTPStatus.BAD_REQUEST, "text/plain; charset=utf-8", _text(error))
            return
        self._send(HTTPStatus.OK, "application/json", _json(answer))

    def _label(self, path: str, body: str) -> None:
        """Preview or save the labels a labelling page posted, as JSON.

        A refusal -- labels with problems, a file in the way -- is an answer,
        not an error: it comes back with every reason, for the page to show.
        """
        try:
            payload = json.loads(body)
            roots = self.server.roots
            if path == "/label/rows":
                answer = labelling_view.rows_payload(roots, payload)
            elif path == "/label/preview":
                answer = labelling_view.preview_payload(roots, payload)
            else:
                answer = labelling_view.save_payload(roots, payload)
                check = answer.pop("check", None)
                if check is not None:
                    job = self.server.jobs.submit("label check", check, runner.display(check))
                    answer["job"] = job.summary()
        except preparing.Preparing as pending:
            self._send(HTTPStatus.SERVICE_UNAVAILABLE, "text/plain; charset=utf-8",
                       _text(f"Still preparing: {pending.what}. Try again in a moment."))
            return
        except (KeyError, ValueError, jobs.Refused) as error:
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
        except preparing.Preparing as pending:
            self._send(HTTPStatus.SERVICE_UNAVAILABLE, "text/plain; charset=utf-8",
                       _text(f"Still preparing: {pending.what}. Try again in a moment."))
            return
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
            written = record_decision(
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
                archive, image_cache(), digest, f".{suffix}" if suffix else ""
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
            cache = image_cache()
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

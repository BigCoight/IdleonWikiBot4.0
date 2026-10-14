"""The routes that start, follow and cancel jobs, and the commit view's.

A request here never does long work itself. ``/run`` checks the form, queues
the command as a job and answers at once with the job; the page follows it over
``/api/jobs/<id>/events``, a server-sent event stream that ends when the job
does. An event's id is the next line's index, so a browser that reconnects
resumes where it stopped, and a page that reloads asks again from the start.

Every POST here refuses an empty body. A request that commits, resets, pushes
or starts a test run carries the field that says so, and nothing reached by
following a link can do any of them.
"""

from __future__ import annotations

import json
import sys
from dataclasses import asdict
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler
from typing import TYPE_CHECKING, Any

from idleonwikibot.core.app import child, commands, commit_view, jobs, render, runner

if TYPE_CHECKING:
    from idleonwikibot.core.app.server import ArchiveServer

#: How long an event stream waits for a change before sending a keep-alive.
KEEP_ALIVE = 15.0

_DISCONNECTED = (BrokenPipeError, ConnectionResetError, ConnectionAbortedError)


class WorkRoutes(BaseHTTPRequestHandler):
    """Job and commit routes, mixed into the app's request handler."""

    server: ArchiveServer

    # ------------------------------------------------------------------
    # sending

    def _send(self, status: HTTPStatus, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, payload: Any, status: HTTPStatus = HTTPStatus.OK) -> None:
        self._send(status, "application/json", render.json_bytes(payload))

    def _refuse(self, status: HTTPStatus, error: object) -> None:
        self._send(status, "text/plain; charset=utf-8", render.text(error))

    def _page(self, name: str, **context: Any) -> None:
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", render.html(name, **context))

    # ------------------------------------------------------------------
    # jobs

    def _run(self, values: dict[str, str]) -> None:
        """Check the form and queue the command; answer with the job.

        Everything that can refuse does so before the job exists: an unknown
        command is a 400, an unconfirmed one a 403, and an ``update`` while
        anything runs or waits a 409.
        """
        try:
            spec = commands.find(values.get("command", ""))
            runner.check_confirmation(spec, values)
            argv = runner.argv_for(spec, values)
            job = self.server.jobs.submit(spec.name, argv, runner.display(argv))
        except (KeyError, runner.ArgumentError) as error:
            self._refuse(HTTPStatus.BAD_REQUEST, error)
            return
        except runner.ConfirmationError as error:
            self._refuse(HTTPStatus.FORBIDDEN, error)
            return
        except jobs.Refused as error:
            self._refuse(HTTPStatus.CONFLICT, error)
            return
        self._send_json({"job": job.summary()}, HTTPStatus.ACCEPTED)

    def _cancel(self, values: dict[str, str]) -> None:
        if not values.get("job"):
            self._refuse(HTTPStatus.BAD_REQUEST, "which job? Send its id as `job`.")
            return
        try:
            job = self.server.jobs.cancel(values["job"])
        except KeyError as error:
            self._refuse(HTTPStatus.NOT_FOUND, f"no such job: {error}")
            return
        self._send_json({"job": job.summary()})

    def _api_jobs(self) -> None:
        """What runs, what waits, and what this process has run, for every page."""
        held = self.server.jobs
        current = held.current()
        self._send_json({
            "current": current.summary() if current is not None else None,
            "waiting": [one.summary() for one in held.waiting()],
            "held": [one.summary() for one in held.held()[:20]],
        })

    def _jobs_page(self) -> None:
        held = self.server.jobs
        self._page(
            "jobs.html",
            current=held.current(),
            waiting=held.waiting(),
            held=held.held(),
            runs=held.recent_runs(),
            kept=child.KEPT_LOGS,
            # A run whose log was pruned is listed without a link to it.
            logs={one.name for one in held.log_root.glob("*.log")},
        )

    def _job_page(self, job_id: str) -> None:
        """One job, live if this process holds it, else its log from disk.

        Raises:
            KeyError: For an id with neither.
        """
        try:
            job: jobs.Job | None = self.server.jobs.get(job_id)
            log = None
        except KeyError:
            job = None
            log = child.read_log(self.server.jobs.log_root, f"{job_id}.log")
        self._page("job.html", job=job, job_id=job_id, log=log)

    def _job_log(self, job_id: str) -> None:
        log = child.read_log(self.server.jobs.log_root, f"{job_id}.log")
        self._send(HTTPStatus.OK, "text/plain; charset=utf-8", log.encode("utf-8"))

    def _events(self, job_id: str, query: dict[str, str]) -> None:
        """Stream a job's lines and progress until it ends.

        Raises:
            KeyError: For a job this process does not hold.
        """
        held = self.server.jobs
        held.get(job_id)
        cursor = int(self.headers.get("Last-Event-ID") or query.get("from") or 0)
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True
        seen = -1
        try:
            while True:
                update = held.follow(job_id, cursor, seen, KEEP_ALIVE)
                if update.version == seen and not update.final:
                    self.wfile.write(b": keep-alive\n\n")
                    self.wfile.flush()
                    continue
                seen = update.version
                cursor = update.start + len(update.lines)
                payload = {"lines": update.lines, "start": update.start, "job": update.job}
                self.wfile.write(f"id: {cursor}\ndata: {json.dumps(payload)}\n\n".encode())
                if update.final:
                    self.wfile.write(b"event: end\ndata: {}\n\n")
                self.wfile.flush()
                if update.final:
                    return
        except _DISCONNECTED:
            return

    # ------------------------------------------------------------------
    # the commit view

    def _commit_page(self) -> None:
        self._page("commit.html")

    def _api_commit(self) -> None:
        """The changes, the last commit and whether Undo may take it back."""
        root = self.server.repo_root
        try:
            changed = commit_view.changes(root)
        except commit_view.Refused as error:
            self._refuse(HTTPStatus.CONFLICT, f"{root} is not a git checkout the app can read: {error}")
            return
        last = commit_view.head(root)
        tests = commit_view.touched_tests(root, [one.path for one in changed])
        self._send_json({
            "branch": commit_view.branch(root),
            "blocked": commit_view.blocked(root),
            "files": [asdict(one) for one in changed],
            "head": None if last is None else {
                "sha": last.sha[:12], "subject": last.subject,
                "by_app": last.by_app, "pushed": last.pushed, "undoable": last.undoable,
            },
            "tests": tests,
            "fingerprint": commit_view.fingerprint(root),
        })

    def _commit_post(self, path: str, body: str) -> None:
        """Commit, undo, push, or start the touched tests, from a JSON body."""
        try:
            values = json.loads(body) if body.strip() else {}
        except json.JSONDecodeError as error:
            self._refuse(HTTPStatus.BAD_REQUEST, error)
            return
        if not isinstance(values, dict) or not values:
            self._refuse(HTTPStatus.BAD_REQUEST, "an empty request does nothing here")
            return
        root = self.server.repo_root
        try:
            if path == "/commit":
                sha = commit_view.commit(root, str(values.get("message", "")),
                                         [str(one) for one in values.get("files", [])])
                self._send_json({"sha": sha[:12]})
            elif path == "/commit/undo":
                self._undo(values)
            elif path == "/commit/push":
                self._push(values)
            else:
                self._tests(values)
        except commit_view.Refused as error:
            self._refuse(HTTPStatus.CONFLICT, error)
        except jobs.Refused as error:
            self._refuse(HTTPStatus.CONFLICT, error)

    def _undo(self, values: dict[str, Any]) -> None:
        if values.get("confirm") != "undo":
            self._refuse(HTTPStatus.BAD_REQUEST, 'Undo is confirmed with {"confirm": "undo"}.')
            return
        undone = commit_view.undo(self.server.repo_root)
        self._send_json({"undone": undone.sha[:12], "subject": undone.subject})

    def _push(self, values: dict[str, Any]) -> None:
        if values.get("confirm") != "push":
            self._refuse(HTTPStatus.BAD_REQUEST, 'Push is confirmed with {"confirm": "push"}.')
            return
        job = self.server.jobs.submit("push", ["git", "push"], "git push")
        self._send_json({"job": job.summary()}, HTTPStatus.ACCEPTED)

    def _tests(self, values: dict[str, Any]) -> None:
        """Run the touched tests once per set of changes; the job, or none."""
        if values.get("start") is not True:
            self._refuse(HTTPStatus.BAD_REQUEST, 'Tests are started with {"start": true}.')
            return
        root = self.server.repo_root
        tests = commit_view.touched_tests(root, [one.path for one in commit_view.changes(root)])
        if not tests:
            self._send_json({"job": None, "tests": []})
            return
        key = commit_view.fingerprint(root)
        known = self.server.test_runs.get(key)
        if known is not None:
            try:
                job = self.server.jobs.get(known)
                self._send_json({"job": job.summary(), "tests": tests})
                return
            except KeyError:
                pass
        argv = [sys.executable, "-m", "pytest", "-q", "-n0", *tests]
        job = self.server.jobs.submit("tests", argv, runner.display(argv))
        self.server.test_runs[key] = job.id
        self._send_json({"job": job.summary(), "tests": tests}, HTTPStatus.ACCEPTED)


__all__ = ["KEEP_ALIVE", "WorkRoutes"]

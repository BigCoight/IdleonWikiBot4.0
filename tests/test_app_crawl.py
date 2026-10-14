"""Every page, every link and every form target: no dead end, no crash, no wait.

The app is started on a fixture and crawled from ``/``: each address any page
links to, loads as a script, or sends a form to is requested. The crawl fails on
a 404 -- a page that leads somewhere that does not exist -- on any 5xx, and on
any response slower than :data:`LIMIT`. A page whose artefact is not made yet
answers with the page that says what makes it, which is not a dead end.

Each POST route is sent an empty body and must refuse it in words: a request
reached by following a link must never commit, push, run or save anything.
"""

from __future__ import annotations

import html
import json
import re
import subprocess
import threading
import time
from collections.abc import Iterator
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest

from idleonwikibot.core.app.server import ArchiveServer, Handler
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact, VersionEntry

#: The slowest any response may be, in seconds.
LIMIT = 2.0

MANIFEST = {"version": "1.19", "sections": [{"name": "S", "status": "extracted", "entries": 1}]}
RULES = {"Fn.R": {"formula": "return 1", "calls": [], "state": [], "params": []}}
DATA = {"Cat/Repo": {"k": {"field": 1}}}
HANDLERS = {
    "ActorEvents_548.init": {
        "formula": "this._GenINFO[102].push(len(CustomLists.ChipDesc))",
        "calls": [], "state": [], "tables": ["ChipDesc"], "params": [],
    }
}

#: The routes that only take a POST. A page's script sends to them; the
#: crawl sends each an empty body instead of a GET.
POSTS = (
    "/run", "/jobs/cancel", "/review/decide", "/label/rows", "/label/preview", "/label/save",
    "/capture/offer", "/capture/save", "/commit", "/commit/undo", "/commit/push",
    "/commit/tests", "/subjects/draft", "/subjects/preview", "/subjects/write",
    "/updates/tick", "/questions/add",
)

#: An address a page links to, loads, or sends a form to. A template literal
#: (`${...}`) is built by the page's script and is not an address on its own.
_TARGET = re.compile(r"""(?:href|src|action)="(/[^"$]*)"|fetch\(["'](/[^"'$]*)["']""")


def _archive(root: Path, *, empty: bool) -> Archive:
    archive = Archive(root / "archive")
    archive.root.mkdir(parents=True)
    if empty:
        return archive
    directory = archive.root / "1.19"
    directory.mkdir()
    for artefact, payload in ((Artefact.MANIFEST, MANIFEST), (Artefact.RULES, RULES),
                              (Artefact.DATA, DATA)):
        (directory / artefact.filename).write_text(json.dumps(payload), encoding="utf-8")
    archive.record(VersionEntry(
        sha256="aa", captured="2026-08-25 00:00:00", directory="1.19", label="1.19"
    ))
    logic = root / "exported" / "1.19" / "logic"
    logic.mkdir(parents=True)
    (logic / "_handlers.json").write_text(json.dumps(HANDLERS), encoding="utf-8")
    return archive


@pytest.fixture(params=["one build", "empty"])
def base(request: pytest.FixtureRequest, tmp_path: Path) -> Iterator[str]:
    repo = tmp_path / "checkout"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    archive = _archive(tmp_path, empty=request.param == "empty")
    server = ArchiveServer(
        ("127.0.0.1", 0), Handler, archive,
        exported_root=tmp_path / "exported", sections_root=tmp_path / "sections",
        job_logs=tmp_path / "jobs", run_log=tmp_path / "runs.jsonl", repo_root=repo,
        history_root=tmp_path / "facts",
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    # The limit is on a running app: the imports it does once, at start, are
    # not a request's.
    assert server.warm.wait(120)
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def _get(url: str) -> tuple[int, str, str, float]:
    started = time.monotonic()
    try:
        with urlopen(url, timeout=30) as response:
            body = response.read().decode("utf-8", errors="replace")
            status, kind = response.status, response.headers.get("Content-Type", "")
    except HTTPError as error:
        body = error.read().decode("utf-8", errors="replace")
        status, kind = error.code, error.headers.get("Content-Type", "")
    return status, kind, body, time.monotonic() - started


def _targets(page: str) -> set[str]:
    found = set()
    for match in _TARGET.finditer(page):
        address = html.unescape(match.group(1) or match.group(2)).split("#")[0]
        if address and address not in POSTS and not address.startswith("/api/jobs/"):
            found.add(address)
    return found


def test_every_page_and_everything_it_links_to_answers(base: str) -> None:
    seen: set[str] = set()
    queue = ["/"]
    failures = []
    while queue:
        address = queue.pop()
        if address in seen:
            continue
        seen.add(address)
        status, kind, body, took = _get(base + address)
        if status == 404 or status >= 500:
            failures.append(f"{address}: {status} {body[:200]!r}")
        if took > LIMIT:
            failures.append(f"{address}: took {took:.1f}s")
        if kind.startswith("text/html"):
            queue.extend(sorted(_targets(body) - seen))
    assert not failures, "\n".join(failures)
    # A guard on the crawl itself: a pattern that stopped matching links would
    # pass over three pages and prove nothing.
    assert len(seen) > 40, sorted(seen)


@pytest.mark.parametrize("route", POSTS)
def test_an_empty_post_is_refused_in_words(base: str, route: str) -> None:
    request = Request(base + route, data=b"", method="POST")
    with pytest.raises(HTTPError) as refused:
        urlopen(request, timeout=30)
    assert 400 <= refused.value.code < 500 and refused.value.code != 404, refused.value.code
    assert refused.value.read().strip(), "a refusal must say why"

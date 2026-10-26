"""Every route on the real archive answers in under :data:`LIMIT` once its cache is warm.

The fixture crawl (``test_app_crawl``) runs on a few rows, where every page is
fast; this one runs on the checkout's own archive and export, where a page that
computes inside its request shows. The crawl takes up to :data:`PER_ROUTE`
addresses of each route's shape, so a thousand repository pages are three.

It warms first: the newest pair's comparison is built and kept as the job
would keep it, and every page answering "still preparing" is asked again until
it has its value. Then each address is timed once.
"""

from __future__ import annotations

import html
import re
import threading
import time
from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import urlopen

import pytest

from idleonwikibot import paths
from idleonwikibot.core.app.server import ArchiveServer, Handler
from idleonwikibot.core.app.views.common import picker_versions
from idleonwikibot.core.app.views.comparison import keep_comparison, kept_comparison
from idleonwikibot.core.app.views.rederiving import NeedsRederiving, comparable
from idleonwikibot.core.store.archive import Archive

#: Minutes: it warms every cache on the real archive. Run at merge, not while iterating.
pytestmark = [pytest.mark.archive, pytest.mark.slow]

#: The slowest any warm response may be, in seconds.
LIMIT = 2.0
#: Addresses crawled per route shape.
PER_ROUTE = 3
#: How long warming may wait for every "still preparing" page, in seconds.
WARM_FOR = 900

POSTS = frozenset({
    "/run", "/jobs/cancel", "/review/decide", "/label/preview", "/label/save", "/capture/offer",
    "/capture/save", "/commit", "/commit/undo", "/commit/push", "/commit/tests", "/subjects/draft",
    "/subjects/preview", "/subjects/write", "/updates/tick", "/questions/add",
})
_TARGET = re.compile(r"""(?:href|src|action)="(/[^"$]*)"|fetch\(["'](/[^"'$]*)["']""")
#: A character reference closed by its semicolon: the only kind a browser
#: decodes before a letter, so ``&section=`` stays a query and is not ``§ion=``.
_REFERENCE = re.compile(r"&#?\w+;")


def _address(raw: str) -> str:
    return _REFERENCE.sub(lambda found: html.unescape(found.group(0)), raw).split("#")[0]


@pytest.fixture(scope="module")
def base(tmp_path_factory: pytest.TempPathFactory) -> Iterator[str]:
    archive = Archive(paths.ARCHIVE_ROOT)
    held = [one.label for one in picker_versions(archive)]
    if len(held) < 2 or not (paths.EXPORTED_ROOT / held[0]).is_dir():
        pytest.skip("needs the checkout's archive and the newest build's export (the main checkout)")
    try:
        _comparison, old, new, mode = kept_comparison(archive, None, None)
    except NeedsRederiving:
        old, new = archive.resolve_pair(None, None)
        try:
            old, new, mode = comparable(archive, None, None)
        except NeedsRederiving:
            pytest.skip(f"re-derive first: python -m idleonwikibot changelog {old.label} {new.label} --app-cache")
        keep_comparison(archive, old, new, mode)
    scratch = tmp_path_factory.mktemp("crawl")
    server = ArchiveServer(
        ("127.0.0.1", 0), Handler, archive,
        job_logs=scratch / "jobs", run_log=scratch / "runs.jsonl", updates_root=scratch / "updates",
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    assert server.warm.wait(300)
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def _get(url: str) -> tuple[int, str, str, float]:
    # A page may link an address holding a character outside ASCII, as a browser sends it.
    url = quote(url, safe=":/?&=%#+,;@!$'()*~[]")
    started = time.monotonic()
    try:
        with urlopen(url, timeout=WARM_FOR) as response:
            body = response.read().decode("utf-8", errors="replace")
            status, kind = response.status, response.headers.get("Content-Type", "")
    except HTTPError as error:
        body, status, kind = error.read().decode("utf-8", errors="replace"), error.code, error.headers.get("Content-Type", "")
    return status, kind, body, time.monotonic() - started


def _shape(address: str) -> str:
    path, _, query = address.partition("?")
    parts = [one for one in path.split("/") if one]
    keys = sorted(one.split("=")[0] for one in query.split("&") if one)
    return f"/{'/'.join(parts[:2])}#{len(parts)}?{','.join(keys)}"


def _preparing(status: int, body: str) -> bool:
    """A page answering that its value is still being made, which it reloads to get."""
    return status in (202, 503) or "<title>Preparing" in body


def _crawl(base: str) -> list[str]:
    """The addresses reached from ``/``, at most :data:`PER_ROUTE` of each shape."""
    counts: dict[str, int] = defaultdict(int)
    seen: set[str] = set()
    kept: list[str] = []
    queue = ["/"]
    while queue:
        address = queue.pop(0)
        if address in seen:
            continue
        seen.add(address)
        if counts[_shape(address)] >= PER_ROUTE:
            continue
        counts[_shape(address)] += 1
        kept.append(address)
        status, kind, body, _took = _get(base + address)
        deadline = time.monotonic() + WARM_FOR
        while _preparing(status, body) and time.monotonic() < deadline:
            time.sleep(2)
            status, kind, body, _took = _get(base + address)
        if kind.startswith("text/html"):
            for match in _TARGET.finditer(body):
                found = _address(match.group(1) or match.group(2))
                if found and found not in POSTS and not found.startswith("/api/jobs/"):
                    queue.append(found)
    return kept


def test_every_route_answers_in_under_two_seconds_once_warm(base: str) -> None:
    addresses = _crawl(base)
    # Speed and crashes. A 404 is the fixture crawl's to catch; on the real
    # archive the Label list links repositories its screen refuses.
    slow, broken = [], []
    for address in addresses:
        status, _kind, body, took = _get(base + address)
        if took > LIMIT:
            slow.append(f"{address}: {took:.1f}s")
        if status >= 500:
            broken.append(f"{address}: {status} {body[:120]!r}")
    assert not slow, "\n".join(slow)
    assert not broken, "\n".join(broken)
    assert len(addresses) > 100, len(addresses)


def test_the_changelog_never_builds_inside_a_request(base: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # With nothing kept, the first visit is the page that runs the job: fast, and a bar.
    from idleonwikibot.core.app import page_cache

    monkeypatch.setattr(page_cache, "PAGES_ROOT", tmp_path)
    status, _kind, body, took = _get(base + "/changelog")
    assert status == 200 and took < LIMIT, took
    assert "app_cache" in body and "job-panel" in body

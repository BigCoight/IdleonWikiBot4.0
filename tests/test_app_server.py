"""The `http.server` wiring itself: routing, JSON encoding, error handling.

`app.views` is exercised on its own in `test_app_views.py`; this file only
checks that the server dispatches to it correctly and turns the results (or
the errors it raises) into the right HTTP response.
"""

from __future__ import annotations

import json
import threading
from collections.abc import Iterator
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

import pytest

from idleonwikibot.app.server import ArchiveServer, Handler
from idleonwikibot.store.archive import Archive
from idleonwikibot.store.entry import Artefact, VersionEntry

MANIFEST = {"version": "1.19", "sections": [{"name": "S", "status": "extracted", "entries": 1}]}
RULES = {"Fn.R": {"formula": "return 1", "calls": [], "state": [], "params": []}}
DATA = {"Cat/Repo": {"k": {"field": 1}}}


@pytest.fixture
def running_server(tmp_path: Path) -> Iterator[str]:
    archive = Archive(tmp_path / "archive")
    directory = archive.root / "1.19"
    directory.mkdir(parents=True)
    (directory / Artefact.MANIFEST.filename).write_text(json.dumps(MANIFEST), encoding="utf-8")
    (directory / Artefact.RULES.filename).write_text(json.dumps(RULES), encoding="utf-8")
    (directory / Artefact.DATA.filename).write_text(json.dumps(DATA), encoding="utf-8")
    archive.record(VersionEntry(
        sha256="aa", captured="2026-08-25 00:00:00", directory="1.19", label="1.19"
    ))

    server = ArchiveServer(("127.0.0.1", 0), Handler, archive)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_the_index_page_serves(running_server: str) -> None:
    with urlopen(running_server + "/") as response:
        assert response.status == 200
        assert "IdleonWikiBot" in response.read().decode("utf-8")


def test_the_rules_api_returns_what_the_view_built(running_server: str) -> None:
    with urlopen(f"{running_server}/api/rules/1.19") as response:
        payload = json.loads(response.read())
    assert payload["detailed"] is True
    assert [r["name"] for r in payload["rules"]] == ["Fn.R"]


def test_the_data_api_proxies_the_archived_json_unchanged(running_server: str) -> None:
    with urlopen(f"{running_server}/api/data/1.19") as response:
        assert json.loads(response.read()) == DATA


def test_the_data_links_api_covers_every_repository(running_server: str) -> None:
    with urlopen(f"{running_server}/api/data/1.19/links") as response:
        payload = json.loads(response.read())
    assert set(payload) == {"Cat/Repo"}


def test_an_unknown_label_is_reported_not_found(running_server: str) -> None:
    with pytest.raises(HTTPError) as excinfo:
        urlopen(f"{running_server}/api/rules/9.9")
    assert excinfo.value.code == 404


def test_a_missing_blob_is_reported_not_found(running_server: str) -> None:
    with pytest.raises(HTTPError) as excinfo:
        urlopen(f"{running_server}/blob/deadbeef.png")
    assert excinfo.value.code == 404


def test_an_unknown_route_is_reported_not_found(running_server: str) -> None:
    with pytest.raises(HTTPError) as excinfo:
        urlopen(f"{running_server}/nonsense")
    assert excinfo.value.code == 404

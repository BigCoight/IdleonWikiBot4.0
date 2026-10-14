"""The `http.server` wiring itself: routing, JSON encoding, error handling.

`app.views` is exercised on its own in `test_app_views.py`; this file only
checks that the server dispatches to it correctly and turns the results (or
the errors it raises) into the right HTTP response.
"""

from __future__ import annotations

import gzip
import io
import json
import sys
import threading
from collections.abc import Iterator
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import pytest

from idleonwikibot.core.app import commands
from idleonwikibot.core.app.server import ArchiveServer, Handler
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact, VersionEntry

MANIFEST = {"version": "1.19", "sections": [{"name": "S", "status": "extracted", "entries": 1}]}
RULES = {"Fn.R": {"formula": "return 1", "calls": [], "state": [], "params": []}}
DATA = {"Cat/Repo": {"k": {"field": 1}}}
HANDLERS = {
    "ActorEvents_548.init": {
        "formula": "this._GenINFO[102].push(len(CustomLists.ChipDesc))",
        "calls": [],
        "state": [],
        "tables": ["ChipDesc"],
        "params": [],
    }
}


@pytest.fixture
def served(tmp_path: Path) -> Iterator[ArchiveServer]:
    """The app over a one-build archive, its jobs and run log under ``tmp_path``.

    The run log is redirected because the suite would otherwise append to the
    developer's own ``generated/runs.jsonl``, which is a record of what they
    ran and not a scratch file.
    """
    archive = Archive(tmp_path / "archive")
    directory = archive.root / "1.19"
    directory.mkdir(parents=True)
    (directory / Artefact.MANIFEST.filename).write_text(json.dumps(MANIFEST), encoding="utf-8")
    (directory / Artefact.RULES.filename).write_text(json.dumps(RULES), encoding="utf-8")
    (directory / Artefact.DATA.filename).write_text(json.dumps(DATA), encoding="utf-8")
    archive.record(VersionEntry(
        sha256="aa", captured="2026-08-25 00:00:00", directory="1.19", label="1.19"
    ))

    exported = tmp_path / "exported"
    (exported / "1.19" / "logic").mkdir(parents=True)
    (exported / "1.19" / "logic" / "_handlers.json").write_text(
        json.dumps(HANDLERS), encoding="utf-8"
    )

    server = ArchiveServer(
        ("127.0.0.1", 0), Handler, archive, exported_root=exported,
        job_logs=tmp_path / "jobs", run_log=tmp_path / "runs.jsonl", repo_root=tmp_path,
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


@pytest.fixture
def running_server(served: ArchiveServer) -> str:
    return f"http://127.0.0.1:{served.server_port}"


def test_the_index_page_serves(running_server: str) -> None:
    with urlopen(running_server + "/") as response:
        assert response.status == 200
        assert "IdleonWikiBot" in response.read().decode("utf-8")


def test_the_rules_api_returns_what_the_view_built(running_server: str) -> None:
    with urlopen(f"{running_server}/api/rules/1.19") as response:
        payload = json.loads(response.read())
    assert payload["detailed"] is True
    assert [r["name"] for r in payload["rules"]] == ["Fn.R"]


def test_the_handlers_page_and_api_serve_the_exported_handlers(running_server: str) -> None:
    # Handlers are read from the export, not the archive: they are re-derived
    # from the archived bundle rather than archived themselves.
    with urlopen(f"{running_server}/handlers") as response:
        page = response.read().decode("utf-8")
    assert "Handlers -- 1.19" in page
    with urlopen(f"{running_server}/api/handlers/1.19") as response:
        payload = json.loads(response.read())
    [row] = payload["rules"]
    assert (row["name"], row["function"], row["tables"]) == (
        "ActorEvents_548.init",
        "ActorEvents_548",
        ["ChipDesc"],
    )


def test_a_capture_with_no_handlers_written_answers_with_none(running_server: str) -> None:
    with urlopen(f"{running_server}/api/handlers/9.9") as response:
        assert json.loads(response.read())["rules"] == []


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


# ----------------------------------------------------------------------
# running commands
# ----------------------------------------------------------------------


@pytest.fixture
def quiet_run_log(tmp_path: Path, served: ArchiveServer) -> Path:
    return served.jobs.run_log


def _post(base: str, fields: dict[str, str]) -> Any:
    request = Request(
        base + "/run",
        data=urlencode(fields).encode("utf-8"),
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    return urlopen(request)


def test_the_commands_page_lists_every_offered_command(running_server: str) -> None:
    with urlopen(running_server + "/commands") as response:
        page = response.read().decode("utf-8")
    for spec in commands.offered_commands():
        assert f"/commands/{spec.slug}" in page, f"{spec.name} is not linked"


def test_a_withheld_command_has_no_page_and_says_why(running_server: str) -> None:
    with pytest.raises(HTTPError) as caught:
        urlopen(running_server + "/commands/archive/forget")
    assert caught.value.code == 404
    assert "no second copy" in caught.value.read().decode("utf-8")


def _events(base: str, job_id: str) -> list[dict[str, Any]]:
    """Every event a job's stream sends, until it ends."""
    found: list[dict[str, Any]] = []
    with urlopen(f"{base}/api/jobs/{job_id}/events", timeout=60) as response:
        assert response.headers.get("Content-Type", "").startswith("text/event-stream")
        for raw in response:
            line = raw.decode("utf-8").rstrip("\n")
            if line.startswith("data: ") and line != "data: {}":
                found.append(json.loads(line[len("data: "):]))
            if line == "event: end":
                break
    return found


def test_a_run_answers_at_once_and_its_events_carry_it_to_the_end(
    running_server: str, quiet_run_log: Path
) -> None:
    # The request returns before the command does: no request does long work
    # inline. The page follows the job over the event stream instead.
    with _post(running_server, {"command": "game"}) as response:
        assert response.status == 202
        job = json.loads(response.read())["job"]
    assert job["command"] == "python -m idleonwikibot game"

    events = _events(running_server, job["id"])
    lines = [line for event in events for line in event["lines"]]
    assert lines[0] == "$ python -m idleonwikibot game"
    assert lines[-1].startswith("[exit ")
    assert events[-1]["job"]["status"] in ("done", "failed")
    assert json.loads(quiet_run_log.read_text(encoding="utf-8"))["command"] == (
        "python -m idleonwikibot game"
    )


def test_a_reload_reattaches_to_a_job_from_its_first_line(
    running_server: str, quiet_run_log: Path
) -> None:
    # A second follower -- a reloaded page -- gets every line from the start.
    with _post(running_server, {"command": "game"}) as response:
        job = json.loads(response.read())["job"]
    first = _events(running_server, job["id"])
    again = _events(running_server, job["id"])
    assert [line for event in again for line in event["lines"]] == [
        line for event in first for line in event["lines"]
    ]


def test_an_archive_command_without_its_typed_confirmation_does_not_run(
    running_server: str, quiet_run_log: Path
) -> None:
    with pytest.raises(HTTPError) as caught:
        # `version`, not `label`: the field is renamed and the
        # behaviour is not. Posting an unknown field would now be refused as an
        # unknown field, which would pass this test for the wrong reason.
        _post(running_server, {"command": "update", "version": "9.99"})
    assert caught.value.code == 403
    assert "9.99" in caught.value.read().decode("utf-8")
    # Nothing ran, so nothing was logged. A refusal that still started the
    # subprocess would be no refusal at all.
    assert not quiet_run_log.exists()


def test_a_field_the_command_does_not_have_is_refused(running_server: str) -> None:
    with pytest.raises(HTTPError) as caught:
        _post(running_server, {"command": "game", "invented": "x"})
    assert caught.value.code == 400


def test_an_update_while_a_job_runs_is_refused(
    served: ArchiveServer, running_server: str, tmp_path: Path
) -> None:
    gate = tmp_path / "go"
    blocker = served.jobs.submit(
        "export",
        [sys.executable, "-c",
         f"import pathlib, time\nwhile not pathlib.Path({str(gate)!r}).exists(): time.sleep(0.02)"],
        "python -m idleonwikibot export --version 1.21",
    )
    try:
        with pytest.raises(HTTPError) as caught:
            _post(running_server, {"command": "update", "version": "1.21", "confirm": "1.21"})
        assert caught.value.code == 409
        assert "export --version 1.21" in caught.value.read().decode("utf-8")
    finally:
        gate.write_text("", encoding="utf-8")
    _events(running_server, blocker.id)


def test_only_the_writing_routes_answer_a_post(running_server: str) -> None:
    # Every other route reads. `/run` starts a subprocess, `/review/decide`
    # writes one override entry, and `/label/preview` and `/label/save` plan and
    # write a labelled table; those are the only places a request can change
    # something on disk, and it should stay that way.
    request = Request(
        running_server + "/commands",
        data=urlencode({"command": "game"}).encode("utf-8"),
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    with pytest.raises(HTTPError) as caught:
        urlopen(request)
    assert caught.value.code == 404


def test_a_decision_takes_one_key_and_there_is_no_route_that_takes_a_list(
    running_server: str,
) -> None:
    # The "no bulk accept" rule, as a shape of request that does not exist
    # rather than a check somebody has to remember. A page cannot grow a button
    # the server will not answer.
    request = Request(
        running_server + "/review/decide",
        data=urlencode(
            {"version": "1.19", "subject": "save slot", "key": "save.X[0]",
             "verdict": "confirmed"}
        ).encode("utf-8"),
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    with pytest.raises(HTTPError) as caught:
        urlopen(request)
    # 400 rather than 404: the route is there and this capture has no bundle to
    # judge anything from, which is a different answer from "no such route".
    assert caught.value.code == 400

    for route in ("/review/decide/all", "/review/accept", "/review"):
        with pytest.raises(HTTPError) as refused:
            urlopen(
                Request(
                    running_server + route,
                    data=b"verdict=confirmed",
                    headers={"Content-Type": "application/x-www-form-urlencoded"},
                )
            )
        assert refused.value.code == 404, route


def _png(size: tuple[int, int], colour: tuple[int, int, int, int]) -> bytes:
    from PIL import Image

    out = io.BytesIO()
    Image.new("RGBA", size, colour).save(out, format="PNG")
    return out.getvalue()


def test_the_diff_route_draws_a_third_pane(running_server: str, tmp_path: Path) -> None:
    """Computed rather than stored, so it cannot be a blob.

    The alternative was eighteen `data:` URIs inside the changelog page --
    about 1.5 MB of base64 in one document that nothing can cache, rebuilt on
    every page load.
    """
    archive = Archive(tmp_path / "archive")
    archive.blobs.add("d1", ".png", gzip.compress(_png((4, 4), (0, 0, 0, 255))))
    archive.blobs.add("d2", ".png", gzip.compress(_png((4, 4), (255, 255, 255, 255))))

    with urlopen(running_server + "/diff/d1/d2.png") as response:
        assert response.status == 200
        assert response.headers["Content-Type"] == "image/png"
        assert response.read().startswith(bytes.fromhex("89504e470d0a1a0a"))


def test_the_diff_route_refuses_a_resized_pair_rather_than_stretching_it(
    running_server: str, tmp_path: Path
) -> None:
    """409 and not 404. Nothing is missing -- both pictures are here.

    What cannot be done is laying one over the other, and the page never asks
    for this pair, so reaching it at all means somebody typed the URL. They
    get the two sizes and the reason.
    """
    archive = Archive(tmp_path / "archive")
    archive.blobs.add("e1", ".png", gzip.compress(_png((4, 4), (0, 0, 0, 255))))
    archive.blobs.add("e2", ".png", gzip.compress(_png((6, 6), (0, 0, 0, 255))))

    with pytest.raises(HTTPError) as raised:
        urlopen(running_server + "/diff/e1/e2.png")
    assert raised.value.code == 409
    said = raised.value.read().decode("utf-8")
    assert "4x4" in said and "6x6" in said


def test_an_unknown_diff_pair_is_a_404(running_server: str) -> None:
    with pytest.raises(HTTPError) as raised:
        urlopen(running_server + "/diff/nope/alsonope.png")
    assert raised.value.code == 404


def test_find_and_the_catalogue_serve(running_server: str, tmp_path: Path) -> None:
    with urlopen(running_server + "/catalogue?q=bonus") as response:
        assert "StatBonusRepo" in response.read().decode("utf-8")
    with urlopen(running_server + "/catalogue/StatBonusRepo") as response:
        assert "Health across the exported builds" in response.read().decode("utf-8")
    with pytest.raises(HTTPError) as missing:
        urlopen(running_server + "/catalogue/NoSuchRepo")
    assert missing.value.code == 404
    with urlopen(running_server + "/find?q=54") as response:
        assert "No build has a search index" in response.read().decode("utf-8")


def test_find_answers_from_a_builds_index(tmp_path: Path) -> None:
    from idleonwikibot.core.export.find_index import build_index

    archive = Archive(tmp_path / "archive")
    (archive.root / "1.19").mkdir(parents=True)
    (archive.root / "1.19" / Artefact.MANIFEST.filename).write_text(json.dumps(MANIFEST), encoding="utf-8")
    archive.record(VersionEntry(
        sha256="aa", captured="2026-08-25 00:00:00", directory="1.19", label="1.19"
    ))
    exported = tmp_path / "exported" / "1.19"
    (exported / "repo" / "Cat").mkdir(parents=True)
    (exported / "repo" / "Cat" / "Repo.json").write_text(
        json.dumps({"row": {"name": "Spiritlord_Horn_Chain", "chance": 0.54}}), encoding="utf-8"
    )
    build_index("1.19", None, exported)
    server = ArchiveServer(("127.0.0.1", 0), Handler, archive, exported_root=tmp_path / "exported")
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_port}"
    try:
        with urlopen(f"{base}/find?q=54") as response:
            page = response.read().decode("utf-8")
        assert "Cat/Repo" in page and "fraction" in page
        with urlopen(f"{base}/api/find?q=horn%20chain") as response:
            payload = json.loads(response.read())
        assert payload["total"] == 1
        with urlopen(f"{base}/api/find-row?version=1.19&repo=Cat/Repo&key=row") as response:
            assert json.loads(response.read()) == {"name": "Spiritlord_Horn_Chain", "chance": 0.54}
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)

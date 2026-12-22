"""The labelling screen's routes: the list, the page, and preview.

Save is not exercised here: it writes into the package this test runs from.
What it writes is the plan preview computes, which `test_labelling_existing.py`
checks file by file.
"""

from __future__ import annotations

import json
import threading
from collections.abc import Iterator
from pathlib import Path
from typing import Any
from urllib.request import Request, urlopen

import pytest

from idleonwikibot.core.app.server import ArchiveServer, Handler
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact, VersionEntry

ROWS = [
    ["52", "2500", "bin_a", "JELLY_JOY_PACK:"],
    ["53", "3400", "bin_b", "KOISOME_PACK:"],
]


@pytest.fixture
def running_server(tmp_path: Path) -> Iterator[str]:
    archive = Archive(tmp_path / "archive")
    directory = archive.root / "1.22"
    directory.mkdir(parents=True)
    (directory / Artefact.DATA.filename).write_text("{}", encoding="utf-8")
    archive.record(VersionEntry(
        sha256="aa", captured="2026-10-06 00:00:00", directory="1.22", label="1.22"
    ))
    sections = tmp_path / "sections" / "1.22"
    sections.mkdir(parents=True)
    (sections / "EvolvingBundles.json").write_text(json.dumps(ROWS), encoding="utf-8")
    (sections / "NobodyReadsThis.json").write_text(json.dumps(ROWS), encoding="utf-8")
    (sections / "KeyedThing.json").write_text(json.dumps({"not": "rows"}), encoding="utf-8")
    exported = tmp_path / "exported"
    (exported / "1.22" / "repo").mkdir(parents=True)

    server = ArchiveServer(
        ("127.0.0.1", 0), Handler, archive, exported_root=exported,
        sections_root=tmp_path / "sections",
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def _get(url: str) -> str:
    with urlopen(url) as response:
        return str(response.read().decode("utf-8"))


def _preview(base: str, labels: dict[str, Any]) -> Any:
    body = json.dumps({"label": "1.22", "mode": "new", "labels": labels}).encode("utf-8")
    request = Request(base + "/label/preview", data=body, headers={"Content-Type": "application/json"})
    with urlopen(request) as response:
        return json.loads(response.read().decode("utf-8"))


def _labels(**changes: Any) -> dict[str, Any]:
    columns = [
        {"index": 0, "name": "shop_item", "type": "Count", "comment": "a shop slot", "asked": True},
        {"index": 1, "exported": False},
        {"index": 2, "name": "code", "type": "str", "comment": "key of BundlesReceived"},
        {"index": 3, "name": "name", "type": "DisplayText", "comment": "drawn on the panel"},
    ]
    labels = {
        "name": "LabellingRouteProbe", "section": "EvolvingBundles", "about": "One bundle.",
        "area": "general", "category": "Misc", "key": "code", "width": 4, "columns": columns,
    }
    return labels | changes


def test_the_list_offers_row_shaped_sections_only(running_server: str) -> None:
    page = _get(running_server + "/label?version=1.22")
    assert "EvolvingBundles" in page
    assert "KeyedThing" not in page


def test_a_section_opens_with_every_column_undecided_and_no_type_chosen(running_server: str) -> None:
    # A section no repository reads: one that is read opens its repository.
    page = _get(running_server + "/label?version=1.22&section=NobodyReadsThis")
    context = json.loads(page.split("const CTX = ", 1)[1].split(";\n", 1)[0])
    assert context["mode"] == "new"
    assert [one["type"] for one in context["labels"]["columns"]] == ["", "", "", ""]
    assert context["evidence"]["columns"][1]["suggestion"]["type"] == "Count"


def test_a_preview_of_undecided_labels_lists_every_reason(running_server: str) -> None:
    labels = _labels()
    labels["columns"][1] = {"index": 1}
    answer = _preview(running_server, labels)
    assert answer == {
        "ok": False,
        "problems": ["Column 1 is undecided: name it, or mark it not exported"],
    }


def test_a_preview_shows_the_files_and_the_rows_and_writes_nothing(running_server: str) -> None:
    answer = _preview(running_server, _labels())
    assert answer["ok"]
    assert sorted(answer["diffs"]) == [
        ".claude/changes/labelled-labelling-route-probe.md",
        "idleonwikibot/models/general/labelling_route_probe.py",
        "idleonwikibot/repos/general/labelling_route_probe_repo.py",
        "tests/test_labelling_route_probe.py",
    ]
    assert list(json.loads(answer["preview"]["json"])) == ["bin_a", "bin_b"]
    assert not Path(__file__).with_name("test_labelling_route_probe.py").exists()


def test_a_save_makes_the_repository_list_be_read_again() -> None:
    from idleonwikibot.core.app.labelling_view import forget_repositories
    from idleonwikibot.repos._core.registry import all_repositories, walked_repositories

    all_repositories()
    assert walked_repositories.cache_info().currsize == 1
    forget_repositories()
    assert walked_repositories.cache_info().currsize == 0

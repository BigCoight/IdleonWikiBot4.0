"""The "Not yet read" pages and the update report, served."""

from __future__ import annotations

import threading
from collections.abc import Iterator
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest

from idleonwikibot.core.app.server import ArchiveServer, Handler
from idleonwikibot.core.coverage import not_yet_read as nyr
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.update_report import Change, UpdateReport, write_report

LISTS = nyr.NotYetRead(
    label="1.22",
    previous="1.21",
    compared=["sections", "columns", "rules", "handlers"],
    sections=[
        nyr.UnreadSection("JellyUPG", 12, 4, ["ActorEvents_741._customEvent_JellyStuff"], [], True),
        nyr.UnreadSection("AFKcode", 3, None, [], ["AFKcode.Forge"], False),
    ],
    columns=[
        nyr.UnreadColumn(
            "IslandInfobox", "IslandInfobox[*][5]", 1, 5, 17, ["ActorEvents_548.init"],
            ["SailingIslandRepo"], False,
        )
    ],
    code=[nyr.CodeEntry("chain", 50, "5>x?1:2", ["Tower2Stats.BaseTowerCost"], [], True)],
    read_by_facts=138,
    positions=23,
)


@pytest.fixture
def served(tmp_path: Path) -> Iterator[str]:
    archive = Archive(tmp_path / "archive")
    for label, sha in (("1.21", "aa"), ("1.22", "bb")):
        (archive.root / label).mkdir(parents=True)
        archive.record(VersionEntry(
            sha256=sha, captured="2026-09-22 00:00:00", directory=label, label=label
        ))
    exported = tmp_path / "exported"
    nyr.write(LISTS, exported)
    write_report(
        UpdateReport(
            label="1.22",
            previous="1.21",
            refused_facts={"anvil_point_costs": "_customBlock_RunCodeOfType is not in this build"},
            new_sections=["JellyUPG"],
            totals={"sections": 2, "columns": 1, "unnamed": 0, "code": 1},
            changes=[Change("1. SECTIONS -- what the bundle gained or lost",
                            "1 new sections, 0 removed, 0 newly failing", True)],
        ),
        exported,
    )
    server = ArchiveServer(("127.0.0.1", 0), Handler, archive, exported_root=exported)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def _page(url: str) -> str:
    with urlopen(url) as response:
        assert response.status == 200
        return str(response.read().decode("utf-8"))


def test_the_tables_page_lists_each_part_with_its_links(served: str) -> None:
    page = _page(f"{served}/not-yet-read/tables")
    assert "JellyUPG" in page and "AFKcode" in page
    assert "/data?version=1.22&amp;section=JellyUPG" in page
    assert "/handlers?version=1.22&amp;q=ActorEvents_548.init" in page
    assert "/rules?version=1.22&amp;q=AFKcode.Forge" in page


def test_new_only_keeps_the_entries_new_in_this_build(served: str) -> None:
    page = _page(f"{served}/not-yet-read/tables?version=1.22&new=1")
    assert "JellyUPG" in page
    assert "section=AFKcode" not in page
    assert "IslandInfobox[*][5]" not in page and "[5]</span>" not in page


def test_the_code_page_shows_what_was_set_aside(served: str) -> None:
    page = _page(f"{served}/not-yet-read/code")
    assert "Tower2Stats.BaseTowerCost" in page
    assert "<strong>138</strong> read by a fact" in page


def test_the_report_lists_every_refusing_fact(served: str) -> None:
    page = _page(f"{served}/report")
    assert "anvil_point_costs" in page
    assert "1 new sections" in page


def test_a_build_with_no_lists_says_which_command_writes_them(served: str) -> None:
    page = _page(f"{served}/not-yet-read/code?version=1.21")
    assert "not-yet-read --version 1.21" in page


def test_the_index_links_the_report_and_both_lists(served: str) -> None:
    page = _page(f"{served}/")
    for href in ("/report", "/not-yet-read/tables", "/not-yet-read/code"):
        assert f'href="{href}"' in page


def test_the_report_is_the_update_page_with_its_checklist(served: str) -> None:
    page = _page(f"{served}/report")
    assert "Checklist" in page and "Publish to the wiki" in page
    assert 'href="/not-yet-read/code"' in page


def test_a_measured_step_is_not_ticked_by_hand(served: str) -> None:
    request = Request(f"{served}/updates/tick", data=b'{"label": "1.22", "step": "captured", "done": true}', method="POST")
    with pytest.raises(HTTPError) as refused:
        urlopen(request)
    assert refused.value.code == 400

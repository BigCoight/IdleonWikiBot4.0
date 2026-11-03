"""The subject builder's routes: a draft saved, refused, previewed as a job, and written.

The server runs on a checkout made in a temporary folder, so a write lands
there; jobs are recorded rather than run, which keeps a render off the wiki
and a test run out of this suite.
"""

from __future__ import annotations

import json
import threading
from collections.abc import Iterator
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest

from idleonwikibot import paths
from idleonwikibot.core.app.server import ArchiveServer, Handler
from idleonwikibot.core.cli import new_subject
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.wiki.subject_draft import SubjectDraft

DRAFT = {
    "name": "GuildBonuses", "build": "1.22",
    "tables": [{
        "name": "bonuses", "repo": "GuildBonusRepo", "key": "name",
        "options": {"caption": "Guild Bonuses", "collapsible": True},
        "columns": [
            {"kind": "name", "head": "Bonus", "field": "name", "sample": "Guild_Gifts"},
            {"kind": "text", "head": "Effect", "field": "bonus"},
            {"kind": "amount", "head": "Max Level", "field": "max_level"},
            {"kind": "amount", "head": "Scaling X1", "field": "scaling.x1"},
        ],
    }],
}
PUBLISHING = "| Page | Store |\n|---|---|\n| `Module:Divinity/data.json` | none: drawn from the JSON |\n"


def _checkout(root: Path) -> Path:
    (root / "docs").mkdir(parents=True)
    (root / "docs" / "publishing-to-the-wiki.md").write_text(PUBLISHING, encoding="utf-8")
    (root / "wiki").mkdir()
    (root / "wiki" / "_pages.json").write_text("[]\n", encoding="utf-8")
    return root


@pytest.fixture
def app(tmp_path: Path) -> Iterator[tuple[str, Path, list[list[str]]]]:
    root = _checkout(tmp_path / "checkout")
    archive = Archive(tmp_path / "archive")
    archive.root.mkdir()
    server = ArchiveServer(("127.0.0.1", 0), Handler, archive, exported_root=tmp_path / "exported",
                           sections_root=tmp_path / "sections", job_logs=tmp_path / "jobs",
                           run_log=tmp_path / "runs.jsonl", repo_root=root)
    asked: list[list[str]] = []

    def submit(title: str, argv: Any, line: str) -> Any:
        asked.append(list(argv))
        return type("Job", (), {"summary": lambda self: {"id": "job", "title": title, "status": "queued"}})()

    server.jobs.submit = submit  # type: ignore[method-assign,assignment]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    assert server.warm.wait(120)
    try:
        yield f"http://127.0.0.1:{server.server_port}", root, asked
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def _post(url: str, payload: Any) -> tuple[int, str]:
    request = Request(url, data=json.dumps(payload).encode("utf-8"), method="POST")
    try:
        with urlopen(request, timeout=30) as answer:
            return answer.status, answer.read().decode("utf-8")
    except HTTPError as error:
        return error.code, error.read().decode("utf-8")


def test_a_saved_draft_is_kept_where_git_does_not_look(app: tuple[str, Path, list[list[str]]]) -> None:
    base, root, _asked = app
    status, said = _post(base + "/subjects/draft", DRAFT)
    assert (status, json.loads(said)["saved"]) == (200, "generated/subject_drafts/GuildBonuses.json")
    with urlopen(base + "/api/subjects/draft/GuildBonuses", timeout=30) as answer:
        assert json.loads(answer.read())["tables"][0]["repo"] == "GuildBonusRepo"


def test_a_draft_that_cannot_make_a_subject_is_refused_in_words(app: tuple[str, Path, list[list[str]]]) -> None:
    base, root, _asked = app
    broken = json.loads(json.dumps(DRAFT))
    broken["tables"][0]["columns"][2]["options"] = {"commas": True}
    status, said = _post(base + "/subjects/draft", broken)
    assert status == 400 and "amount takes no option commas" in said
    assert not paths.generated_of(root).exists()


def test_a_preview_is_a_job_that_renders_without_writing_to_the_wiki(
        app: tuple[str, Path, list[list[str]]]) -> None:
    base, _root, asked = app
    status, said = _post(base + "/subjects/preview", DRAFT)
    assert status == 200 and json.loads(said)["job"]["title"] == "wiki-preview"
    argv = asked[0]
    assert argv[argv.index("wiki-preview") + 1] == "GuildBonuses"
    # Without --upload the command sends nothing; with --draft it never logs in.
    assert "--draft" in argv and "--render" in argv and "--upload" not in argv


def test_the_app_writes_what_new_subject_writes_for_the_same_draft(
        app: tuple[str, Path, list[list[str]]], tmp_path: Path) -> None:
    base, root, asked = app
    status, said = _post(base + "/subjects/write", DRAFT)
    assert status == 200, said
    written = json.loads(said)["written"]
    other = _checkout(tmp_path / "command")
    by_command = new_subject.write(SubjectDraft.of(DRAFT), other)
    assert written == [one.relative_to(other).as_posix() for one in by_command]
    for path in [*written, "docs/publishing-to-the-wiki.md", "wiki/_pages.json"]:
        assert (root / path).read_text(encoding="utf-8") == (other / path).read_text(encoding="utf-8"), path
    # The draft has become the module; its test is what runs next.
    assert not (paths.generated_of(root) / "subject_drafts" / "GuildBonuses.json").exists()
    assert asked[-1][-1] == "tests/test_subject_guild_bonuses.py"


def test_nothing_is_overwritten(app: tuple[str, Path, list[list[str]]]) -> None:
    base, root, _asked = app
    assert _post(base + "/subjects/write", DRAFT)[0] == 200
    status, said = _post(base + "/subjects/write", DRAFT)
    assert status == 409 and "idleonwikibot" in said and "nothing is overwritten" in said


def test_the_render_is_framed_with_the_site_styles(app: tuple[str, Path, list[list[str]]]) -> None:
    base, root, _asked = app
    folder = paths.generated_of(root) / "subject_drafts" / "render"
    folder.mkdir(parents=True)
    (folder / "GuildBonuses.html").write_text('<div class="gt-card">Guild Gifts</div>', encoding="utf-8")
    (folder / "GuildBonuses.css").write_text(":root{--base-2:#eee}", encoding="utf-8")
    with urlopen(base + "/subjects/rendered/GuildBonuses", timeout=30) as answer:
        page = answer.read().decode("utf-8")
    assert '<div class="gt-card">Guild Gifts</div>' in page and "--base-2:#eee" in page

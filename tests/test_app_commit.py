"""The commit view: what changed, committing on a press, and undoing the app's commit.

Every test works in a git repository made under ``tmp_path``; nothing here
touches this checkout.
"""

from __future__ import annotations

import json
import subprocess
import threading
from collections.abc import Iterator
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest

from idleonwikibot.core.app import commit_view
from idleonwikibot.core.app.server import ArchiveServer, Handler
from idleonwikibot.core.store.archive import Archive


def _git(root: Path, *arguments: str) -> str:
    return subprocess.run(
        ["git", *arguments], cwd=root, check=True, capture_output=True, text=True
    ).stdout


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "checkout"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    _git(root, "config", "user.email", "test@example.com")
    _git(root, "config", "user.name", "Test")
    (root / "README.md").write_text("start\n", encoding="utf-8")
    _git(root, "add", "README.md")
    _git(root, "commit", "-q", "-m", "start")
    return root


def _saved(root: Path) -> None:
    """What a label save writes: a model, a repository and its test."""
    (root / "idleonwikibot" / "models" / "bug").mkdir(parents=True)
    (root / "idleonwikibot" / "models" / "bug" / "__init__.py").write_text(
        "class Bug:\n    pass\n", encoding="utf-8"
    )
    (root / "tests").mkdir()
    (root / "tests" / "test_bug.py").write_text(
        "from idleonwikibot.models.bug import Bug\n", encoding="utf-8"
    )


def test_every_changed_file_is_listed_and_the_workspace_is_not_ticked(repo: Path) -> None:
    _saved(repo)
    (repo / "README.md").write_text("changed\n", encoding="utf-8")
    (repo / ".claude").mkdir()
    (repo / ".claude" / "launch.json").write_text("{}", encoding="utf-8")
    listed = {one.path: one for one in commit_view.changes(repo)}
    assert set(listed) == {
        "README.md", ".claude/launch.json",
        "idleonwikibot/models/bug/__init__.py", "tests/test_bug.py",
    }
    assert not listed[".claude/launch.json"].ticked
    assert listed["README.md"].ticked
    assert "+changed" in listed["README.md"].diff
    # An untracked file's diff is the whole file, so a new file is read too.
    assert "+class Bug:" in listed["idleonwikibot/models/bug/__init__.py"].diff


def test_the_touched_tests_are_the_changed_tests_and_those_naming_a_changed_module(
    repo: Path,
) -> None:
    _saved(repo)
    (repo / "tests" / "test_other.py").write_text("import json\n", encoding="utf-8")
    _git(repo, "add", "tests/test_other.py")
    _git(repo, "commit", "-q", "-m", "other")
    changed = ["idleonwikibot/models/bug/__init__.py"]
    assert commit_view.touched_tests(repo, changed) == ["tests/test_bug.py"]
    assert commit_view.module_of("idleonwikibot/models/bug/__init__.py") == "idleonwikibot.models.bug"


def test_a_commit_takes_only_the_ticked_files_and_carries_the_trailer(repo: Path) -> None:
    _saved(repo)
    (repo / "README.md").write_text("changed\n", encoding="utf-8")
    commit_view.commit(repo, "Label Bug", ["idleonwikibot/models/bug/__init__.py", "tests/test_bug.py"])
    assert _git(repo, "log", "-1", "--format=%B").strip().endswith(commit_view.TRAILER)
    assert [one.path for one in commit_view.changes(repo)] == ["README.md"]


@pytest.mark.parametrize(("message", "files"), [("", ["README.md"]), ("Label", [])])
def test_a_commit_without_a_message_or_files_is_refused(
    repo: Path, message: str, files: list[str]
) -> None:
    (repo / "README.md").write_text("changed\n", encoding="utf-8")
    with pytest.raises(commit_view.Refused):
        commit_view.commit(repo, message, files)


def test_a_file_that_has_not_changed_is_not_committed(repo: Path) -> None:
    (repo / "README.md").write_text("changed\n", encoding="utf-8")
    with pytest.raises(commit_view.Refused, match="Not changed"):
        commit_view.commit(repo, "Label", ["README.md", "nothing.py"])


def test_undo_takes_back_the_apps_commit_and_keeps_its_changes(repo: Path) -> None:
    _saved(repo)
    commit_view.commit(repo, "Label Bug", ["idleonwikibot/models/bug/__init__.py", "tests/test_bug.py"])
    undone = commit_view.undo(repo)
    assert undone.subject == "Label Bug"
    assert _git(repo, "log", "-1", "--format=%s").strip() == "start"
    assert {one.path for one in commit_view.changes(repo)} == {
        "idleonwikibot/models/bug/__init__.py", "tests/test_bug.py",
    }


def test_undo_leaves_a_commit_the_app_did_not_make(repo: Path) -> None:
    # Undo resets; a commit somebody made by hand is theirs to take back.
    with pytest.raises(commit_view.Refused, match="not made by the app"):
        commit_view.undo(repo)


def test_undo_leaves_a_pushed_commit(repo: Path, tmp_path: Path) -> None:
    # A pushed commit is history other people may have; resetting it rewrites it.
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "-q", "--bare", str(remote))
    _git(repo, "remote", "add", "origin", str(remote))
    _saved(repo)
    commit_view.commit(repo, "Label Bug", ["tests/test_bug.py"])
    _git(repo, "push", "-q", "origin", "main")
    _git(repo, "fetch", "-q", "origin")
    with pytest.raises(commit_view.Refused, match="remote branch"):
        commit_view.undo(repo)


def test_a_detached_head_takes_no_commit(repo: Path) -> None:
    _git(repo, "checkout", "-q", "--detach")
    (repo / "README.md").write_text("changed\n", encoding="utf-8")
    assert commit_view.blocked(repo)
    with pytest.raises(commit_view.Refused, match="detached"):
        commit_view.commit(repo, "Label", ["README.md"])


# ----------------------------------------------------------------------
# through the app
# ----------------------------------------------------------------------


@pytest.fixture
def base(repo: Path, tmp_path: Path) -> Iterator[str]:
    server = ArchiveServer(
        ("127.0.0.1", 0), Handler, Archive(tmp_path / "archive"),
        job_logs=tmp_path / "jobs", run_log=tmp_path / "runs.jsonl", repo_root=repo,
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def _post(base: str, route: str, body: dict[str, Any]) -> Any:
    request = Request(base + route, data=json.dumps(body).encode("utf-8"), method="POST")
    with urlopen(request, timeout=30) as response:
        return json.loads(response.read())


def _state(base: str) -> Any:
    with urlopen(base + "/api/commit", timeout=30) as response:
        return json.loads(response.read())


def test_a_saved_table_shows_commits_on_the_press_and_is_undone(base: str, repo: Path) -> None:
    _saved(repo)
    state = _state(base)
    paths = [one["path"] for one in state["files"]]
    assert "idleonwikibot/models/bug/__init__.py" in paths
    assert state["tests"] == ["tests/test_bug.py"]
    # Opening the view commits nothing; the press does.
    assert _git(repo, "log", "-1", "--format=%s").strip() == "start"

    committed = _post(base, "/commit", {"message": "Label Bug", "files": paths})
    assert _git(repo, "rev-parse", "HEAD").startswith(committed["sha"])
    after = _state(base)
    assert after["files"] == []
    assert after["head"]["undoable"]

    undone = _post(base, "/commit/undo", {"confirm": "undo"})
    assert undone["subject"] == "Label Bug"
    assert {one["path"] for one in _state(base)["files"]} == set(paths)


def test_undo_and_push_ask_again(base: str) -> None:
    for route in ("/commit/undo", "/commit/push"):
        with pytest.raises(HTTPError) as refused:
            _post(base, route, {"confirm": "yes"})
        assert refused.value.code == 400

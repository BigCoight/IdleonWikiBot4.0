"""``move-places``: a place's folder, the rewrite of a moved module's names, the reads trace."""

from __future__ import annotations

import subprocess
from pathlib import Path

from idleonwikibot.core.tools.move_places import plan as planning
from idleonwikibot.core.tools.move_places.plan import Move, folder_path, shared_folder
from idleonwikibot.core.tools.move_places.rewrite import apply, moved_to, rewrite_text

MOVED = {
    "idleonwikibot.repos.world5.bell_repo": "idleonwikibot.repos.world_5.the_caverns.the_bell.bell_repo",
    "idleonwikibot.repos.world5.cove_repo": "idleonwikibot.repos.world_5.the_caverns.cove.cove_repo",
}


def test_a_place_is_its_folder_in_snake_case() -> None:
    assert folder_path("World 5/The Caverns/The Bell") == "world_5/the_caverns/the_bell"
    assert folder_path("Items") == "items"
    assert shared_folder(["world_5/gaming/a", "world_5/gaming", "world_5/gaming/b"]) == "world_5/gaming"
    assert shared_folder(["items", "world_1/anvil"]) == ""


def test_every_name_of_a_moved_module_is_rewritten() -> None:
    text = (
        "from idleonwikibot.repos.world5.bell_repo import BellRepo\r\n"
        "from idleonwikibot.repos.world5 import bell_repo, cove_repo as cove, other\r\n"
        "def f():\r\n"
        "    import idleonwikibot.repos.world5.bell_repo as b\r\n"
        "    patch('idleonwikibot.repos.world5.cove_repo.load')\r\n"
        "    return 'idleonwikibot.repos.world5.bell_repo_two', Path('idleonwikibot/repos/world5/bell_repo.py')\r\n"
    )
    new = rewrite_text(text, MOVED, python=True)
    assert new == (
        "from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_repo import BellRepo\r\n"
        "from idleonwikibot.repos.world_5.the_caverns.the_bell import bell_repo\r\n"
        "from idleonwikibot.repos.world_5.the_caverns.cove import cove_repo as cove\r\n"
        "from idleonwikibot.repos.world5 import other\r\n"
        "def f():\r\n"
        "    import idleonwikibot.repos.world_5.the_caverns.the_bell.bell_repo as b\r\n"
        "    patch('idleonwikibot.repos.world_5.the_caverns.cove.cove_repo.load')\r\n"
        "    return 'idleonwikibot.repos.world5.bell_repo_two', "
        "Path('idleonwikibot/repos/world_5/the_caverns/the_bell/bell_repo.py')\r\n"
    )


def test_a_reads_trace_path_finds_where_its_module_went() -> None:
    current = {
        "idleonwikibot.subjects.world_5.the_caverns.page",
        "idleonwikibot.subjects.world_7.spelunking.page",
        "idleonwikibot.repos._core.base",
        "idleonwikibot.repos.world_5.the_caverns.the_bell.bell_repo",
    }
    assert moved_to("idleonwikibot.repos.world5.bell_repo", current) == "idleonwikibot.repos.world_5.the_caverns.the_bell.bell_repo"
    assert moved_to("idleonwikibot.repos.base", current) == "idleonwikibot.repos._core.base"
    assert moved_to("idleonwikibot.subjects.caverns.page", current) is None
    current.add("idleonwikibot.subjects.world_5.the_caverns.caverns.page")
    assert moved_to("idleonwikibot.subjects.caverns.page", current) == "idleonwikibot.subjects.world_5.the_caverns.caverns.page"


def test_a_move_carries_the_file_its_package_and_its_importers(tmp_path: Path) -> None:
    for name, text in {
        "idleonwikibot/repos/__init__.py": "",
        "idleonwikibot/repos/world5/__init__.py": '"""World 5."""\n',
        "idleonwikibot/repos/world5/bell_repo.py": "X = 1\n",
        "idleonwikibot/models/use.py": "from idleonwikibot.repos.world5 import bell_repo\n",
    }.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
    old, new = "idleonwikibot/repos/world5/bell_repo.py", "idleonwikibot/repos/world_5/the_caverns/the_bell/bell_repo.py"
    apply([Move(old, new, title="World 5 / The Caverns / The Bell")], tmp_path)
    assert (tmp_path / new).read_text(encoding="utf-8") == "X = 1\n"
    assert not (tmp_path / "idleonwikibot/repos/world5").exists()
    assert (tmp_path / "idleonwikibot/repos/world_5/the_caverns/the_bell/__init__.py").read_text(encoding="utf-8") == (
        '"""Repositories: World 5 / The Caverns / The Bell."""\n'
    )
    assert (tmp_path / "idleonwikibot/models/use.py").read_text(encoding="utf-8") == (
        "from idleonwikibot.repos.world_5.the_caverns.the_bell import bell_repo\n"
    )


def test_no_two_modules_are_bound_for_one_path() -> None:
    moves = planning.plan()
    assert len({one.new for one in moves}) == len(moves)

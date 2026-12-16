"""``move-places``: a place's folder, the rewrite of a moved module's names, the reads trace."""

from __future__ import annotations

import subprocess
from pathlib import Path

from idleonwikibot.core.tools.move_places import plan as planning
from idleonwikibot.core.tools.move_places.plan import Move, shared_folder
from idleonwikibot.core.tools.move_places.rewrite import apply, moved_to, rewrite_text
from idleonwikibot.repos._core.places import folder_path

MOVED = {
    "idleonwikibot.repos.oldplace.bell_example": "idleonwikibot.repos.world_5.the_caverns.the_bell.bell_example",
    "idleonwikibot.repos.oldplace.cove_example": "idleonwikibot.repos.world_5.the_caverns.cove.cove_example",
}


def test_a_place_is_its_folder_in_snake_case() -> None:
    assert folder_path("World 5/The Caverns/The Bell") == "world_5/the_caverns/the_bell"
    assert folder_path("Items") == "items"
    assert shared_folder(["world_5/gaming/a", "world_5/gaming", "world_5/gaming/b"]) == "world_5/gaming"
    assert shared_folder(["items", "world_1/anvil"]) == ""


def test_every_name_of_a_moved_module_is_rewritten() -> None:
    text = (
        "from idleonwikibot.repos.oldplace.bell_example import BellExample\r\n"
        "from idleonwikibot.repos.oldplace import bell_example, cove_example as cove, other\r\n"
        "def f():\r\n"
        "    import idleonwikibot.repos.oldplace.bell_example as b\r\n"
        "    patch('idleonwikibot.repos.oldplace.cove_example.load')\r\n"
        "    return 'idleonwikibot.repos.oldplace.bell_example_two', Path('idleonwikibot/repos/oldplace/bell_example.py')\r\n"
    )
    new = rewrite_text(text, MOVED, python=True)
    assert new == (
        "from idleonwikibot.repos.world_5.the_caverns.the_bell.bell_example import BellExample\r\n"
        "from idleonwikibot.repos.world_5.the_caverns.the_bell import bell_example\r\n"
        "from idleonwikibot.repos.world_5.the_caverns.cove import cove_example as cove\r\n"
        "from idleonwikibot.repos.oldplace import other\r\n"
        "def f():\r\n"
        "    import idleonwikibot.repos.world_5.the_caverns.the_bell.bell_example as b\r\n"
        "    patch('idleonwikibot.repos.world_5.the_caverns.cove.cove_example.load')\r\n"
        "    return 'idleonwikibot.repos.oldplace.bell_example_two', "
        "Path('idleonwikibot/repos/world_5/the_caverns/the_bell/bell_example.py')\r\n"
    )


def test_a_reads_trace_path_finds_where_its_module_went() -> None:
    current = {
        "idleonwikibot.subjects.world_5.the_caverns.page",
        "idleonwikibot.subjects.world_7.spelunking.page",
        "idleonwikibot.repos._core.example_helper",
        "idleonwikibot.repos.world_5.the_caverns.the_bell.bell_example",
    }
    assert moved_to("idleonwikibot.repos.oldplace.bell_example", current) == "idleonwikibot.repos.world_5.the_caverns.the_bell.bell_example"
    assert moved_to("idleonwikibot.repos.example_helper", current) == "idleonwikibot.repos._core.example_helper"
    assert moved_to("idleonwikibot.subjects.oldpack.page", current) is None
    current.add("idleonwikibot.subjects.world_5.the_caverns.oldpack.page")
    assert moved_to("idleonwikibot.subjects.oldpack.page", current) == "idleonwikibot.subjects.world_5.the_caverns.oldpack.page"


def test_a_move_carries_the_file_its_package_and_its_importers(tmp_path: Path) -> None:
    for name, text in {
        "idleonwikibot/repos/__init__.py": "",
        "idleonwikibot/repos/oldplace/__init__.py": '"""World 5."""\n',
        "idleonwikibot/repos/oldplace/bell_example.py": "X = 1\n",
        "idleonwikibot/models/use.py": "from idleonwikibot.repos.oldplace import bell_example\n",
    }.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
    old, new = "idleonwikibot/repos/oldplace/bell_example.py", "idleonwikibot/repos/world_5/the_caverns/the_bell/bell_example.py"
    apply([Move(old, new, title="World 5 / The Caverns / The Bell")], tmp_path)
    assert (tmp_path / new).read_text(encoding="utf-8") == "X = 1\n"
    assert not (tmp_path / "idleonwikibot/repos/oldplace").exists()
    assert (tmp_path / "idleonwikibot/repos/world_5/the_caverns/the_bell/__init__.py").read_text(encoding="utf-8") == (
        '"""Repositories: World 5 / The Caverns / The Bell."""\n'
    )
    assert (tmp_path / "idleonwikibot/models/use.py").read_text(encoding="utf-8") == (
        "from idleonwikibot.repos.world_5.the_caverns.the_bell import bell_example\n"
    )


def test_every_module_sits_in_its_place() -> None:
    assert [f"{one.old} -> {one.new}" for one in planning.plan(fold=False)] == []


def test_a_folder_of_one_module_is_folded_into_its_parent(tmp_path: Path) -> None:
    layer = tmp_path / "repos"
    lone, pair, index = layer / "w5/caverns/bell/bell.py", layer / "w5/caverns/cove/a.py", layer / "w5/caverns/index.py"
    targets = {lone: lone, pair: pair, pair.with_name("b.py"): pair.with_name("b.py"), index: index,
               layer / "w5/caverns/well/caverns.py": layer / "w5/caverns/well/caverns.py",
               layer / "w5/caverns/caverns.py": layer / "w5/caverns/caverns.py"}
    folded = planning.folded(targets, tmp_path)
    assert folded[lone] == layer / "w5/caverns/bell.py"
    assert folded[pair] == pair and folded[index] == index
    # A fold that would meet a module of its name is not made.
    assert folded[layer / "w5/caverns/well/caverns.py"] == layer / "w5/caverns/well/caverns.py"


def test_the_count_of_one_module_folders_reads_the_tree(tmp_path: Path) -> None:
    for name in ("repos/w5/caverns/bell/bell.py", "repos/w5/caverns/cove/a.py", "repos/w5/caverns/cove/b.py",
                 "repos/w5/caverns/index.py", "repos/w5/caverns/x.py"):
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text("", encoding="utf-8")
    assert [one.relative_to(tmp_path).as_posix() for one in planning.one_module_folders(tmp_path)] == ["repos/w5/caverns/bell"]

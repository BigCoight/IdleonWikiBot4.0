"""Stored work is reused exactly while the code and the inputs that made it are unchanged."""

from __future__ import annotations

import ast
import json
import sys
from collections.abc import Callable, Generator, Iterable
from contextlib import contextmanager
from pathlib import Path

import pytest
from pydantic import BaseModel

from idleonwikibot import paths
from idleonwikibot.core.export import run
from idleonwikibot.core.export.cache import MACHINERY
from idleonwikibot.core.export.run import export_all
from idleonwikibot.core.extract import kept_facts
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.core.extract.facts_pass import answers_for
from idleonwikibot.core.store import code_reach, generated_files, kept_outputs
from idleonwikibot.core.store.code_reach import CodeReach, named, package_reach
from idleonwikibot.core.wiki import page_build
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.read_inputs import digest_of, note_file, note_part
from idleonwikibot.repos._core.reads import Reads, recording
from idleonwikibot.repos._core.registry import all_repositories, by_name
from idleonwikibot.repos._core.version import Version

PACKAGE = {
    "__init__.py": "",
    "base.py": "",
    "stone.py": "from idleonwikibot import base\nNAME = 'stone_list'\n",
    "wall.py": "def build():\n    from idleonwikibot.stone import NAME\n    return NAME\n",
    "tree.py": "from typing import TYPE_CHECKING\nfrom .base import x\nif TYPE_CHECKING:\n    from idleonwikibot.stone import NAME\n",
    "overrides/names/stone_list.toml": "a = 1\n",
    "overrides/names/other_list.toml": "a = 1\n",
}


@pytest.fixture(name="package")
def _package(tmp_path: Path) -> Path:
    for name, text in PACKAGE.items():
        path = tmp_path / "package" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return tmp_path / "package"


def digests(package: Path) -> dict[str, str]:
    reach = CodeReach(package, kept=package.parent / "reach.json")
    return {one: reach.digest(f"idleonwikibot.{one}") for one in ("base", "stone", "wall", "tree")}


def edited(package: Path, name: str) -> set[str]:
    """The modules whose digest an edit to one file changes."""
    before = digests(package)
    (package / name).write_text((package / name).read_text(encoding="utf-8") + "\n# edited\n", encoding="utf-8")
    after = digests(package)
    return {one for one in before if before[one] != after[one]}


def test_an_edit_changes_the_module_and_everything_that_imports_it(package: Path) -> None:
    assert edited(package, "stone.py") == {"stone", "wall"}
    assert edited(package, "base.py") == {"base", "stone", "wall", "tree"}


def test_an_override_file_is_reached_by_the_module_that_names_it(package: Path) -> None:
    assert edited(package, "overrides/names/stone_list.toml") == {"stone", "wall"}
    assert edited(package, "overrides/names/other_list.toml") == set()


def test_a_name_that_never_runs_is_not_reached() -> None:
    source = "__all__ = ['stone_list']\nif TYPE_CHECKING:\n    import idleonwikibot.stone\n"
    assert named(source, "idleonwikibot.wall") == code_reach.Named((), ())


def test_a_package_named_by_its_places_changes_only_when_a_module_comes_or_goes(package: Path) -> None:
    def places() -> str:
        return CodeReach(package, kept=package.parent / "reach.json").digest("idleonwikibot.?")

    before = places()
    (package / "stone.py").write_text("NAME = 1\n", encoding="utf-8")
    assert places() == before
    (package / "stone.py").rename(package / "rock.py")
    assert places() != before


def _asked_only(module: str) -> list[str]:
    """The uses of a repository ``module`` imports that are not an ask of a loader, a source or an annotation."""
    tree = ast.parse(package_reach().files[module].read_text(encoding="utf-8"))
    imported = {
        one.name for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module is not None
        and node.module.startswith(code_reach.REPOSITORIES) and not node.module.startswith(code_reach.MACHINERY)
        for one in node.names
    }
    asked = {
        id(one) for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in {"repo", "get"}
        for one in node.args
    } | {
        # The loader builds what a repository's class declares, and gives a function what its parameters are.
        id(one) for node in ast.walk(tree) if isinstance(node, (ast.AnnAssign, ast.arg)) and node.annotation is not None
        for one in ast.walk(node.annotation)
    }
    assert imported
    return [one.id for one in ast.walk(tree) if isinstance(one, ast.Name) and one.id in imported and id(one) not in asked]


@pytest.mark.parametrize("module", code_reach.ASKS_ONLY)
def test_a_module_left_out_of_recorded_work_only_asks_for_the_repositories_it_imports(module: str) -> None:
    assert _asked_only(module) == []


def test_a_repository_no_other_reads_is_reached_by_no_other_recorded_work() -> None:
    """The machinery of an export and of a page reaches no repository, so an edit to one rebuilds it and its readers only."""
    reached = package_reach().modules([*MACHINERY, page_build.__name__], recorded=True)
    assert [one for one in reached if one.startswith(code_reach.REPOSITORIES) and not one.startswith(code_reach.MACHINERY)] == []


def test_an_unknown_module_is_refused(package: Path) -> None:
    with pytest.raises(KeyError):
        CodeReach(package, kept=None).digest("idleonwikibot.gone")


# ---------------------------------------------------------------- the export


def fresh(version: Version) -> Version:
    """``version`` with nothing built yet: the shared one's repositories were built outside the recorder."""
    return Version(version.version, version.sections_root)


def readers_of(name: str, results: dict[str, set[str]]) -> set[str]:
    """``name`` and every repository that reads it, at any depth."""
    found = {name}
    while more := {one for one, read in results.items() if one not in found and found & read}:
        found |= more
    return found


def beneath(names: Iterable[str], build: Version) -> dict[str, set[str]]:
    """Each of ``names`` and every repository beneath them, to those it reads."""
    reads = Loader.for_version(build).repo_reads
    found: dict[str, set[str]] = {}
    waiting = list(names)
    while waiting:
        if (name := waiting.pop()) not in found:
            by_name(name).load(build)
            found[name] = set(reads[name].repositories)
            waiting += found[name]
    return found


def edit(module: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """Every code key taken from now on is as it would be with ``module`` edited."""
    reach = package_reach()
    held = reach.digest

    def digest(*entries: str, recorded: bool = False) -> str:
        return held(*entries, recorded=recorded) + ("edited" if module in reach.modules(entries, recorded=recorded) else "")

    monkeypatch.setattr(reach, "digest", digest)


def test_one_repositorys_edit_rebuilds_it_and_its_readers(newest: Callable[[], Version], tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    build = newest()
    below = beneath(["ArcadeBonusRepo", "RandoListRepo"], fresh(build))
    some = [by_name(name) for name in sorted(below)]
    monkeypatch.setattr(run, "all_repositories", lambda: some)

    def reused(into: str) -> set[str]:
        return set(export_all(fresh(build), tmp_path / into, cache=tmp_path / "cache", newest=False).reused)

    assert reused("first") == set()
    assert reused("second") == set(below)
    module = by_name("RandoListRepo").__module__
    importing = {one.__name__ for one in some if module in package_reach().modules([one.__module__], recorded=True)}
    edit(module, monkeypatch)
    expected: set[str] = set[str]().union(*(readers_of(one, below) for one in importing))
    assert "RandoListRepo" in expected
    assert reused("third") == set(below) - expected


# ---------------------------------------------------------------- unrecorded reads


_opened: list[str] | None = None
_hooked: list[bool] = []


def _audit(event: str, args: tuple[object, ...]) -> None:
    if _opened is not None and event == "open" and isinstance(args[0], str):
        _opened.append(args[0])


@contextmanager
def opened() -> Generator[list[str]]:
    """Every file opened inside the block."""
    global _opened  # noqa: PLW0603 -- an audit hook cannot be removed, so it is switched
    if not _hooked:
        sys.addaudithook(_audit)
        _hooked.append(True)
    _opened = []
    try:
        yield _opened
    finally:
        _opened = None


@pytest.mark.slow
def test_no_repository_opens_a_file_its_key_does_not_hold(newest: Callable[[], Version]) -> None:
    """The newest build's repositories, each on what it says it read: a file it opened and did not record
    would leave its stored export standing after that file changed."""
    build = fresh(newest())
    sections = {paths.reading(one).resolve() for one in (build.directory, build.directory / "x")}
    folders = {one if one.is_dir() else one.parent for one in sections}
    reach = package_reach()
    faults: list[str] = []
    for repository in all_repositories():
        if not repository(build).sections_present():
            continue
        with opened() as files:
            repository.load(build)
        ours = {one for one in (Path(file).resolve() for file in files)
                if one.suffix not in {".py", ".pyc"} and one.parent not in folders
                and (one.is_relative_to(paths.REPO_ROOT) or one.is_relative_to(paths.SHARED_GENERATED_ROOT))}
        if not ours:
            continue
        name = repository.__name__
        below = _closure(name, build)
        entries = [by_name(one).__module__ for one in below]
        coded = {one.resolve() for one in reach.reached(entries)}
        recorded = {_named_file(one) for one in {one for held in below.values() for one in held.inputs}}
        faults += [f"{name} opened {one}" for one in sorted(ours - coded - recorded)]
    assert faults == []


def _closure(name: str, build: Version) -> dict[str, Reads]:
    """What ``name`` read and what every repository it read did, at any depth."""
    reads = Loader.for_version(build).repo_reads
    found: dict[str, Reads] = {}
    waiting = [name]
    while waiting:
        if (one := waiting.pop()) not in found:
            found[one] = reads.get(one, Reads())
            waiting += found[one].repositories
    return found


def _named_file(name: str) -> Path | None:
    """The file an input is, or is a part of."""
    if name.startswith("file "):
        place = name.removeprefix("file ")
    elif name.startswith("part "):
        place = name.removeprefix("part ").partition("|")[0]
    else:
        return None
    kind, _, relative = place.partition(":")
    if kind == "generated":
        found = generated_files.located(paths.GENERATED_ROOT / relative)
        return None if found is None else found.resolve()
    return (paths.REPO_ROOT / relative if kind == "checkout" else Path(place)).resolve()


def test_a_recorded_file_is_digested_by_its_content(tmp_path: Path) -> None:
    file = tmp_path / "history.json"
    reads = Reads()
    with recording(reads):
        note_file(file)
    (name,) = reads.inputs
    absent = digest_of(name)
    file.write_text("[1]", encoding="utf-8")
    one = digest_of(name)
    file.write_text("[2, 3]", encoding="utf-8")
    assert len({absent, one, digest_of(name)}) == 3
    assert "inputs" not in reads.as_json()


# ---------------------------------------------------------------- facts and stages


def test_a_part_of_a_file_is_an_input_without_the_rest(tmp_path: Path) -> None:
    path = tmp_path / "change.json"
    reads = Reads()

    def now(code: str, held: dict[str, int]) -> str:
        change: dict[str, str | dict[str, int]] = {"code": code, "repos": held}
        path.write_text(json.dumps(change), encoding="utf-8")
        return digest_of(next(iter(reads.inputs)))

    with recording(reads):
        note_part(path, "repos", "One")
    first = now("a", {"One": 1, "Two": 1})
    assert now("b", {"One": 1, "Two": 2}) == first
    assert now("b", {"One": 2, "Two": 2}) != first
    assert now("b", {"Two": 2}) != first


def test_a_fact_is_read_once_per_bundle_and_code(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from idleonwikibot.facts._core.registry import fact_named

    monkeypatch.setattr(kept_facts, "KEPT", tmp_path)
    fact = fact_named("god_rank_terms")
    assert isinstance(fact, Fact) and fact.at == WHOLE_FILE
    source = b"var a = 1;"
    first = answers_for(None, source, (fact,), workers=1)
    entry = next(tmp_path.glob("*/god_rank_terms.*.json"))
    said = first.refused[fact.name]
    entry.write_text(entry.read_text(encoding="utf-8").replace(json.dumps(said, ensure_ascii=False), '"kept"'), encoding="utf-8")
    assert first.refused != {fact.name: "kept"}
    assert answers_for(None, source, (fact,), workers=1).refused == {fact.name: "kept"}
    assert answers_for(None, source + b" ", (fact,), workers=1).refused == first.refused
    edit(answers_for.__module__, monkeypatch)
    assert answers_for(None, source, (fact,), workers=1).refused == first.refused


def test_a_stage_runs_again_only_when_an_input_changes(tmp_path: Path) -> None:
    ran: list[str] = []

    class Said(BaseModel):
        said: str

    def stage(inputs: str, into: Path) -> str:
        def work() -> tuple[list[Path], Said]:
            ran.append(inputs)
            into.mkdir(parents=True, exist_ok=True)
            (into / "page.md").write_text(inputs, encoding="utf-8")
            return [into / "page.md"], Said(said=inputs)

        return kept_outputs.kept("stage", [inputs], ("idleonwikibot.paths",), into, Said, work, tmp_path / "kept").said

    assert [stage("a", tmp_path / "one"), stage("a", tmp_path / "two"), stage("b", tmp_path / "three")] == ["a", "a", "b"]
    assert ran == ["a", "b"]
    assert (tmp_path / "two" / "page.md").read_text(encoding="utf-8") == "a"

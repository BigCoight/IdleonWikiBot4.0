"""Measuring how much of 3.0 has been ported, and refusing to guess at it."""

from __future__ import annotations

import ast
import importlib
import json
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.tools.port import port
from idleonwikibot.core.tools.port.port_coverage import TriageError, load_map, verify


def tree(root: Path, repos: dict[str, str], sections: str = "", models: str = "") -> Path:
    """A minimal 3.0 tree: a CodeReader, some repositories and their definitions."""
    (root / "helpers").mkdir(parents=True)
    (root / "helpers/CodeReader.py").write_text(sections, encoding="utf-8")
    (root / "definitions").mkdir()
    (root / "definitions/Models.py").write_text(models, encoding="utf-8")
    for name, body in repos.items():
        path = root / "repositories/area" / f"{name}.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    return root


CODE_READER = """
\t\tself.codeReader.addSection("Bribes = function ()", "Bribes")
\t\tself.codeReader.addSection("scripts.MonsterDefinitions", "Enemies", "});")
"""

MODELS = """
class Bribe(IdleonModel):
\tname: str
\tcost: Integer
"""

BRIBE_REPO = """
class BribeRepo(Repository[Bribe]):
\t@classmethod
\tdef getSections(cls): return ["Bribes"]
\t@classmethod
\tdef generateRepo(cls):
\t\tfor bribe in data:
\t\t\tcls.add(bribe[0], Bribe(name = bribe[0], cost = bribe[1]))
"""

JOINED_REPO = """
class JoinedRepo(Repository[Bribe]):
\t@classmethod
\tdef initDependencies(cls, log = True):
\t\tBribeRepo.initialise(cls.codeReader, log)
\t@classmethod
\tdef getSections(cls): return ["Bribes"]
"""

ENEMY_REPO = """
class EnemyDetailsRepo(Repository[Bribe]):
\t@classmethod
\tdef getSections(cls): return ["Enemies"]
"""


def rows(root: Path, version: str, name: str, data: list[list[str]]) -> None:
    path = root / f"sections/{version}/{name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data), encoding="utf-8")


# ----------------------------------------------------------------------
# The survey


def test_every_candidate_is_either_generated_or_given_a_reason(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # This is the defect the whole report existed to hide. The survey used to
    # `continue` past a repository with a dependency, or two sections, or a
    # nested section, leaving no trace -- 127 of 165 vanished that way, and the
    # tracker read as though the other 38 were all that was left.
    source = tree(
        tmp_path / "fork",
        {"BribeRepo": BRIBE_REPO, "JoinedRepo": JOINED_REPO, "EnemyDetailsRepo": ENEMY_REPO},
        CODE_READER,
        MODELS,
    )
    monkeypatch.setattr(port, "NEW", tmp_path / "new")
    rows(tmp_path / "new", "1.19", "Bribes", [["a", "1"], ["b", "2"]])

    made, blocked = port.survey(source, "1.19")
    assert {spec.repo for spec in made} | set(blocked) == {
        "BribeRepo",
        "JoinedRepo",
        "EnemyDetailsRepo",
    }


def test_a_dependency_is_recorded_with_what_it_depends_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    source = tree(tmp_path / "fork", {"JoinedRepo": JOINED_REPO}, CODE_READER, MODELS)
    monkeypatch.setattr(port, "NEW", tmp_path / "new")

    _, blocked = port.survey(source, "1.19")
    assert blocked["JoinedRepo"] == "depends on 1 repository: BribeRepo"


def test_a_section_alias_that_is_already_a_section_name_resolves(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # `addSection("scripts.MonsterDefinitions", "Enemies")` names the section
    # outright rather than as `X = function ()`. Missing that form left
    # EnemyDetailsRepo looking sectionless, which is enough to hide the fact that
    # 4.0's MonsterRepo is the same table -- and a rename that cannot be
    # evidenced is a rename that gets recorded as missing.
    source = tree(tmp_path / "fork", {"EnemyDetailsRepo": ENEMY_REPO}, CODE_READER, MODELS)
    monkeypatch.setattr(port, "NEW", tmp_path / "new")

    found = port.candidates(source)
    assert found[0].sections == ("scripts.MonsterDefinitions",)


def test_a_source_without_repositories_raises_rather_than_reporting_none(
    tmp_path: Path,
) -> None:
    # An empty survey renders as full coverage, which is the plausible-looking
    # answer the first principle forbids. A mistyped --source must not do that.
    with pytest.raises(FileNotFoundError):
        port.candidates(tmp_path)


# ----------------------------------------------------------------------
# The triage


class FakeRepo:
    sections: tuple[str, ...] = ("Bribes",)
    section_prefix: str | None = None


def triage(**tables: Any) -> dict[str, Any]:
    return {"renamed": {}, "dropped": {}, "note": {}, **tables}


def test_a_rename_must_name_a_repository_that_exists() -> None:
    claim = triage(
        renamed={"OldRepo": {"to": "NoSuchRepo", "section": "Bribes", "evidence": "x"}}
    )
    with pytest.raises(TriageError, match="not a\n?.*4.0 repository"):
        verify(claim, {"OldRepo"}, {"BribeRepo": FakeRepo})


def test_a_rename_must_share_a_section_with_its_target() -> None:
    # The whole point. `EnemyRepo` -> `MonsterRepo` and `PostOfficeOrderRepo` ->
    # `PostOfficeUpgradeRepo` were both plausible from the names and both wrong;
    # accepting either would have recorded a missing repository as finished.
    claim = triage(
        renamed={"OldRepo": {"to": "BribeRepo", "section": "SomethingElse", "evidence": "x"}}
    )
    with pytest.raises(TriageError, match="shared\n?.*section"):
        verify(claim, {"OldRepo"}, {"BribeRepo": FakeRepo})


def test_a_rename_needs_its_evidence_written_down() -> None:
    claim = triage(renamed={"OldRepo": {"to": "BribeRepo", "section": "Bribes"}})
    with pytest.raises(TriageError, match="no evidence"):
        verify(claim, {"OldRepo"}, {"BribeRepo": FakeRepo})


def test_a_repository_ported_under_its_own_name_cannot_also_be_renamed() -> None:
    # Otherwise it lands in two buckets and the coverage number overcounts.
    claim = triage(
        renamed={"BribeRepo": {"to": "BribeRepo", "section": "Bribes", "evidence": "x"}}
    )
    with pytest.raises(TriageError, match="counted twice"):
        verify(claim, {"BribeRepo"}, {"BribeRepo": FakeRepo})


def test_a_drop_needs_both_a_decision_and_evidence() -> None:
    with pytest.raises(TriageError, match="no decision"):
        verify(triage(dropped={"OldRepo": {"evidence": "x"}}), {"OldRepo"}, {})
    with pytest.raises(TriageError, match="no evidence"):
        verify(triage(dropped={"OldRepo": {"reason": "decision 3"}}), {"OldRepo"}, {})


def test_the_triage_cannot_name_a_repository_the_source_does_not_have() -> None:
    # A stale entry would otherwise sit in the file forever, excusing a
    # repository that has since been renamed upstream.
    claim = triage(dropped={"GoneRepo": {"reason": "d3", "evidence": "x"}})
    with pytest.raises(TriageError, match="not in the source tree"):
        verify(claim, {"BribeRepo"}, {})


def test_a_prefix_repository_is_matched_by_its_prefix() -> None:
    class PrefixRepo:
        sections: tuple[str, ...] = ()
        section_prefix: str | None = "scripts.ItemDefinitions"

    claim = triage(
        renamed={
            "OldRepo": {
                "to": "PrefixRepo",
                "section": "scripts.ItemDefinitions",
                "evidence": "x",
            }
        }
    )
    verify(claim, {"OldRepo"}, {"PrefixRepo": PrefixRepo})


def test_the_shipped_port_map_verifies_against_the_real_repositories() -> None:
    # Runs without the 3.0 tree on disk, so the source-tree half is satisfied
    # from the map's own keys. What it does check for real is the half that can
    # silently mislead: every rename target exists in 4.0 and declares the
    # section the map claims they share.
    from idleonwikibot.repos._core.registry import all_repositories

    claim = load_map()
    named = {
        name
        for table in ("renamed", "dropped", "note")
        for name in claim.get(table, {})
    }
    verify(claim, named, {repo.__name__: repo for repo in all_repositories()})


# ----------------------------------------------------------------------
# The generator


def test_the_generator_still_writes_the_same_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # `survey` and `emit` used to pass a bare dict between them. Moving to a
    # dataclass was meant to change nothing a generated file can see, and the
    # generator is the one path in this module the coverage report never
    # exercises -- it has nothing left to generate.
    monkeypatch.setattr(port, "NEW", tmp_path)
    monkeypatch.setattr(port, "DRY_RUN", False)
    port.emit(
        port.Spec(
            concept="Bribe",
            model="Bribe",
            repo="BribeRepo",
            area="general",
            category="Worlds/1",
            section="BribeDescriptions",
            fields=[("name", "str"), ("cost", "Integer")],
            columns={"name": 0, "cost": 1},
            width=2,
            key_col=0,
            key_template=None,
            entries=12,
        )
    )
    model = (tmp_path / "models/general/bribe.py").read_text(encoding="utf-8")
    assert "name: DisplayText = column(0)" in model
    assert "cost: Count = column(1)" in model
    assert 'match_on = "name"' in model

    repo = (tmp_path / "repos/general/bribe_repo.py").read_text(encoding="utf-8")
    assert 'rows = Section(Bribe, "BribeDescriptions")' in repo
    assert "self.add(str(row.name), row)" in repo


def test_generated_files_import_from_the_package(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The generator builds its imports out of string literals, so nothing type
    # checks them and no test that only reads field lines would notice. The
    # collapse into one package moved every one of these and left
    # the generator emitting `from models.base import Model` -- code that has not
    # been importable since. Every import it writes is checked against what the
    # process can actually import.
    monkeypatch.setattr(port, "NEW", tmp_path)
    monkeypatch.setattr(port, "DRY_RUN", False)
    port.emit(
        port.Spec(
            concept="Bribe",
            model="Bribe",
            repo="BribeRepo",
            area="general",
            category="Worlds/1",
            section="BribeDescriptions",
            fields=[("name", "str"), ("cost", "Integer")],
            columns={"name": 0, "cost": 1},
            width=2,
            key_col=0,
            key_template=None,
            entries=12,
        )
    )
    written = [
        tmp_path / "models/general/bribe.py",
        tmp_path / "repos/general/bribe_repo.py",
    ]
    for path in written:
        source = path.read_text(encoding="utf-8")
        modules = [
            node.module
            for node in ast.walk(ast.parse(source))
            if isinstance(node, ast.ImportFrom) and node.module != "__future__"
        ]
        assert modules, f"{path.name} imports nothing"
        for module in modules:
            assert module is not None
            assert module.startswith("idleonwikibot."), (
                f"{path.name} imports {module}, which is not in the package"
            )
            if module == "idleonwikibot.models.general.bribe":
                continue  # the model written beside it, in tmp_path
            importlib.import_module(module)

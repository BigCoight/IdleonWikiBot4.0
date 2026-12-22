"""A merged branch's builds move to the shared folder where the update would keep them, and nowhere else."""

from __future__ import annotations

import os
import time
from functools import partial
from pathlib import Path

import pytest

from idleonwikibot.core.store.overlay_promotion import (
    Overlay,
    Promoted,
    builds_in,
    files_of,
)
from idleonwikibot.core.store.steps import RECORD, Outcome, Step, run_steps
from idleonwikibot.core.store.update import EXPORT, LATEST

_BUILD = "9.9"


def _write(path: Path, text: str) -> str:
    (path / "deep").mkdir(parents=True, exist_ok=True)
    (path / "deep" / "one.json").write_text(text, encoding="utf-8")
    return text


def _steps(generated: Path, says: str, changed: str = "") -> list[Step]:
    """Three steps, each reading the one before; ``changed`` names the one whose code is another's."""
    folder = generated / "exported" / _BUILD
    order = ["a", "b", "c"]
    return [
        Step(name, partial(_write, folder / name, f"{name} {says}"), reads=tuple(order[max(at - 1, 0):at]),
             outputs=(folder / name,), source="other" if name == changed else "")
        for at, name in enumerate(order)
    ]


@pytest.fixture(name="overlay")
def _overlay(tmp_path: Path) -> Overlay:
    """A build run on the branch, over an older run of the same build in the shared folder."""
    shared, root = tmp_path / "generated", tmp_path / "generated" / "branches" / "one"
    for generated, says in ((shared, "old"), (root, "new")):
        run_steps(_steps(generated, says), generated / "exported" / _BUILD)
    return Overlay(root, shared, _BUILD, _steps(shared, "again"))


def _said(overlay: Overlay) -> dict[str, str]:
    folder = overlay.shared / "exported" / _BUILD
    return {name: (folder / name / "deep" / "one.json").read_text(encoding="utf-8") for name in "abc"}


def _outcomes(overlay: Overlay, steps: list[Step]) -> list[Outcome]:
    return [one.outcome for one in run_steps(steps, overlay.shared / "exported" / _BUILD)]


def test_what_the_branch_ran_with_the_same_code_is_not_run_again(overlay: Overlay) -> None:
    assert overlay.promote() == Promoted(_BUILD, taken=["a", "b", "c"])
    assert _said(overlay) == {"a": "a new", "b": "b new", "c": "c new"}
    assert _outcomes(overlay, overlay.steps) == [Outcome.KEPT] * 3
    assert overlay.promote().taken == []


def test_a_step_whose_code_differs_stays_and_so_does_every_reader(overlay: Overlay) -> None:
    steps = _steps(overlay.shared, "again", changed="b")
    found = Overlay(overlay.root, overlay.shared, _BUILD, steps).promote()
    assert found.taken == ["a"]
    assert found.left == {"b": "its code changed", "c": "b ran again"}
    assert found.remaining == len(["b", "c"])
    assert _said(overlay) == {"a": "a new", "b": "b old", "c": "c old"}
    assert _outcomes(overlay, steps) == [Outcome.KEPT, Outcome.DONE, Outcome.DONE]


def test_output_written_again_after_its_step_is_left(overlay: Overlay) -> None:
    file = overlay.folder / "b" / "deep" / "one.json"
    later = time.time() + 5
    os.utime(file, (later, later))
    found = overlay.promote()
    assert found.taken == ["a"]
    assert found.left["b"] == "one.json was written again after it finished"


def test_a_dry_run_says_the_same_and_moves_nothing(overlay: Overlay) -> None:
    before = {one: one.read_bytes() for one in files_of(overlay.shared)}
    assert overlay.promote(dry_run=True).taken == ["a", "b", "c"]
    assert {one: one.read_bytes() for one in files_of(overlay.shared)} == before


def test_an_output_two_steps_write_moves_once_and_one_inside_another_moves_with_it(tmp_path: Path) -> None:
    shared, root = tmp_path / "generated", tmp_path / "branch"

    def steps(generated: Path) -> list[Step]:
        whole = generated / "exported" / _BUILD / "whole"
        inside = whole / "inside"
        return [
            Step("outer", partial(_write, whole, "outer"), outputs=(whole,)),
            Step("inner", partial(_write, inside, "inner"), reads=("outer",), outputs=(inside,)),
            Step("last", partial(_write, inside, "last"), reads=("inner",), outputs=(inside,)),
        ]

    run_steps(steps(root), root / "exported" / _BUILD)
    assert Overlay(root, shared, _BUILD, steps(shared)).promote().taken == ["outer", "inner", "last"]
    whole = shared / "exported" / _BUILD / "whole"
    assert (whole / "deep" / "one.json").read_text(encoding="utf-8") == "outer"
    assert (whole / "inside" / "deep" / "one.json").read_text(encoding="utf-8") == "last"


def test_an_export_moves_with_what_it_writes_over_and_latest_is_left_to_the_update(tmp_path: Path) -> None:
    shared, root = tmp_path / "generated", tmp_path / "branch"

    def steps(generated: Path) -> list[Step]:
        folder = generated / "exported" / _BUILD
        return [
            Step(EXPORT, partial(_write, folder / "repo", "rows"), outputs=(folder / "_export.json",)),
            Step(LATEST, partial(_write, folder / "mirror", "copy"), reads=(EXPORT,)),
        ]

    run_steps(steps(root), root / "exported" / _BUILD)
    assert builds_in(root) == [_BUILD]
    found = Overlay(root, shared, _BUILD, steps(shared)).promote()
    assert (found.taken, found.left, found.remaining) == ([EXPORT], {}, 1)
    assert (shared / "exported" / _BUILD / "repo" / "deep" / "one.json").is_file()
    assert (shared / "exported" / _BUILD / RECORD).is_file()

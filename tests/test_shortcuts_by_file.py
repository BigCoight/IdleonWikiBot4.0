"""The shortcuts a declaration replaces, held per file: a file never gains one.

`core/tools/checks/shortcuts.py` names them (a lookup, a method beyond a `Shown` column,
game code in a string, a formula built from strings, rounding or a blank fallback, a
``lambda``, a ``pending`` value, an untyped read, a copied row; in repositories, a rule run by
hand; anywhere, a table of the game's values typed out by hand, an `isinstance` or a model read as a dict; outside the model layer, the extractor and the rule layer, a raw section read; in repositories, game text worked on by hand; in repositories and models, a load of an override under `overrides/wiki/`). A total would let a file gain shortcuts while another loses them; each file's count
here only falls, and a file not listed holds none. Today's counts are `shortcut_cases.toml`.
"""

from __future__ import annotations

import tomllib
from collections import Counter
from pathlib import Path

import pytest

from idleonwikibot.core.tools.checks import shortcuts

pytestmark = pytest.mark.guard

#: Per layer, per file, per shortcut: today's counts. Only shrink.
LISTED: dict[str, dict[str, dict[str, int]]] = tomllib.loads((Path(__file__).parent / "shortcut_cases.toml").read_text(encoding="utf-8"))


def found() -> dict[str, dict[str, Counter[str]]]:
    return {"subjects": shortcuts.scan_subjects(), "repositories": shortcuts.scan_repositories(), "models": shortcuts.scan_models(),
            "raw sections": shortcuts.scan_raw_sections(), "repository text": shortcuts.scan_repository_text(),
            "wiki overrides": shortcuts.scan_wiki_overrides(), "hand rebuilds": shortcuts.scan_hand_rebuilds(),
            "views": shortcuts.scan_views()}


def test_no_file_gains_a_shortcut() -> None:
    wrong = [
        f"{rel}: {kind} x{count} -- {shortcuts.HOMES[kind]}"
        for layer, files in found().items()
        for rel, kinds in files.items()
        for kind, count in kinds.items()
        if count > LISTED.get(layer, {}).get(rel, {}).get(kind, 0)
    ]
    assert not wrong, "a shortcut where a declaration belongs:\n" + "\n".join(wrong)


@pytest.mark.lists
def test_a_listed_shortcut_that_went_leaves_the_list() -> None:
    now = found()
    loose = [
        f"{layer} {rel}: {kind} listed {count}, found {now[layer].get(rel, Counter()).get(kind, 0)}"
        for layer, files in LISTED.items()
        for rel, kinds in files.items()
        for kind, count in kinds.items()
        if now[layer].get(rel, Counter()).get(kind, 0) < count
    ]
    assert not loose, "lower or remove these rows:\n" + "\n".join(loose)

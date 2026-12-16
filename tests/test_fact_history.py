"""Every fact's value per build: kept incrementally, and changes flagged."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from idleonwikibot.core.app.facts_view import runs
from idleonwikibot.core.extract.fact_history import (
    BuildRead,
    History,
    _imported_files,
    _merged,
    canonical,
    declaration_hash,
    digest,
    read_as_declared,
    save,
    wanted,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.world_3.construction.tiny_cog_roll import TINY_COG_ROLL

BUILDS = [("1.20", "a" * 64), ("1.21", "b" * 64), ("1.22", "c" * 64)]


def test_a_changed_value_is_flagged_between_the_builds_that_read_it() -> None:
    # 1.21 refused; the change is between the builds that read, 1.20 and 1.22.
    history = History("x", "d", [
        BuildRead("1.20", "a", "v1"), BuildRead("1.21", "b", None, "gone"), BuildRead("1.22", "c", "v2"),
    ])
    assert history.changes() == [("1.20", "1.22")]


def test_a_refusal_after_a_read_is_a_lost_build_and_one_before_is_not() -> None:
    # Before the first read the system was not in the game yet; after it, the
    # reader lost code it once matched.
    history = History("x", "d", [
        BuildRead("1.19", "z", None, "absent"), BuildRead("1.20", "a", "v1"), BuildRead("1.21", "b", None, "moved"),
    ])
    assert history.lost() == ["1.21"]


def test_only_the_builds_not_yet_read_are_wanted(tmp_path: Path) -> None:
    held = History(TINY_COG_ROLL.name, declaration_hash(TINY_COG_ROLL), [BuildRead("1.20", "a" * 12, None, "absent")])
    save(held, tmp_path)
    assert wanted((TINY_COG_ROLL,), BUILDS, tmp_path) == {"1.21": ["tiny_cog_roll"], "1.22": ["tiny_cog_roll"]}


def test_a_changed_declaration_reads_every_build_again(tmp_path: Path) -> None:
    save(History(TINY_COG_ROLL.name, "an older declaration", [BuildRead("1.20", "a" * 12, None, "x")]), tmp_path)
    assert set(wanted((TINY_COG_ROLL,), BUILDS, tmp_path)) == {"1.20", "1.21", "1.22"}


def test_new_reads_merge_with_what_is_held_and_a_value_is_kept_once(tmp_path: Path) -> None:
    record = {"startCap": 2}
    save(History(TINY_COG_ROLL.name, declaration_hash(TINY_COG_ROLL),
                 [BuildRead("1.20", "a" * 12, digest(record))], {digest(record): record}), tmp_path)
    results: dict[str, tuple[str, dict[str, Any], dict[str, str]]] = {"1.21": ("b" * 64, {"tiny_cog_roll": record}, {}), "1.22": ("c" * 64, {"tiny_cog_roll": record}, {})}
    merged = _merged(TINY_COG_ROLL, BUILDS, results, tmp_path, again=False)
    assert [one.label for one in merged.builds] == ["1.20", "1.21", "1.22"]
    assert list(merged.values) == [digest(record)]


def test_the_page_shows_builds_that_read_one_value_as_one_run() -> None:
    history = History("x", "d", [
        BuildRead("1.20", "a", "v1"), BuildRead("1.21", "b", "v1"), BuildRead("1.22", "c", "v2"),
    ])
    assert [(one.first, one.last, one.value) for one in runs(history)] == [("1.20", "1.21", "v1"), ("1.22", "1.22", "v2")]


def test_a_module_importing_the_package_itself_is_hashed(tmp_path: Path) -> None:
    module = tmp_path / "facts_module.py"
    module.write_text("import idleonwikibot\nfrom idleonwikibot.paths import REPO_ROOT\n", encoding="utf-8")
    found = _imported_files(module)
    assert any(one.name == "__init__.py" and one.parent.name == "idleonwikibot" for one in found)
    assert any(one.name == "paths.py" for one in found)


def test_renamed_locals_and_a_moved_offset_are_not_a_change() -> None:
    before = {"rule": 't.h.Bon=i,a.engine.x("DNSM")[0|e]', "draw": {"random": "rand", "at": 7712582}}
    after = {"rule": 'n.h.Bon=r,o.engine.x("DNSM")[0|t]', "draw": {"random": "rand", "at": 7712538}}
    values = {digest(before): before, digest(after): after}
    history = History("x", "d", [BuildRead("1.00", "a", digest(before)), BuildRead("1.00a", "b", digest(after))], values)
    assert history.changes() == []


def test_canonical_keeps_what_the_code_means() -> None:
    # Two locals swapped, a property renamed and quoted text changed are each a change.
    assert canonical("a-b") != canonical("a-a")
    assert canonical("a.hp") != canonical("a.mp")
    assert canonical('x("Ab")') != canonical('x("Cd")')
    assert canonical("Hats,_and_FREE_chocolate") != canonical("Hats,_and_FREE_sushi")


def test_a_facts_declaration_counts_only_the_code_that_decides_its_value() -> None:
    from idleonwikibot.core.extract.fact_history import (
        VALUE_PARTS,
        _closure,
        declaring_module,
    )
    from idleonwikibot.paths import PACKAGE_ROOT

    closure = _closure(Path(declaring_module(TINY_COG_ROLL).__file__ or ""))
    parts = {one.relative_to(PACKAGE_ROOT).as_posix() for one in closure}
    assert parts and all(one == "__init__.py" or one.startswith(VALUE_PARTS) for one in parts)


def test_a_record_is_as_declared_only_where_the_current_history_holds_its_value(tmp_path: Path) -> None:
    record: Json = {"startCap": 2}
    other: Json = {"startCap": 3}
    save(History(TINY_COG_ROLL.name, declaration_hash(TINY_COG_ROLL), [BuildRead("1.20", "a" * 12, digest(record))]), tmp_path)
    assert read_as_declared(TINY_COG_ROLL, "1.20", record, tmp_path)
    assert not read_as_declared(TINY_COG_ROLL, "1.20", other, tmp_path)
    assert not read_as_declared(TINY_COG_ROLL, "1.21", record, tmp_path)
    save(History(TINY_COG_ROLL.name, "an older declaration", [BuildRead("1.20", "a" * 12, digest(record))]), tmp_path)
    assert not read_as_declared(TINY_COG_ROLL, "1.20", record, tmp_path)

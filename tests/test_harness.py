"""Running the game's own code without the game.

Most of these are unit tests on small synthetic bundles, because the real one is
24 MB and the point being pinned is a rule about *shape*. The two at the foot
run Node against the installed game and are marked slow; they skip where Node is
not installed, which is allowed because nothing else in this project needs it.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace

import pytest

from idleonwikibot import paths
from idleonwikibot.core.bonuses.property_run import emptied
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.harness import run
from idleonwikibot.core.harness.environment import _assemble
from idleonwikibot.core.harness.inject import NoScope, receivers, scope_offset
from idleonwikibot.core.save.state import Fragment
from idleonwikibot.core.tools.checks.harness_oracle import (
    at_the_recording,
    calls_for,
    game_and_account,
    judge,
)
from idleonwikibot.core.tools.checks.oracle import read_answers, unwrap
from idleonwikibot.repos._core.version import Version

#: A bundle the shape the real one is: an outer function that declares nothing,
#: an inner one that declares the receiver, and a rule hung on it.
SHAPED = (
    b"lime.$scripts.N=function(K,fa){(function(K,T){"
    b"var m={},a={};"
    b"m._customBlock_Thing=function(e){return a.engine.getGameAttribute('X')[e]};"
    b"})(1,2)};"
)


def test_the_objects_carrying_rule_functions_are_discovered_not_named() -> None:
    # The compiler renames them every build -- `v k m p q x Xe` in the build
    # this was written against. A tool that knew the letters would find nothing
    # after patch day and say so by reporting zero rules.
    tree = parse(SHAPED)
    assert receivers(tree, SHAPED) == {"m": 1}


def test_the_accessor_goes_in_the_scope_that_declares_the_receiver() -> None:
    # Not the nearest enclosing function: two functions enclose the assignment
    # and only the inner one declares `m`. Injecting into the outer one puts the
    # accessor somewhere it cannot see the module, and every lookup returns
    # undefined -- which looks like an empty game rather than a bad offset.
    tree = parse(SHAPED)
    at = scope_offset(tree, SHAPED)
    assert SHAPED[at - 1 : at + 1] == b"{v"


def test_a_bundle_with_no_rule_functions_is_a_finding_not_a_default() -> None:
    source = b"var a = 1;"
    with pytest.raises(NoScope):
        scope_offset(parse(source), source)


def test_every_alias_of_the_engine_is_found_and_not_just_the_first() -> None:
    # Each module has its own name for the same Stencyl class. Taking one left
    # 308 of 353 recorded calls throwing on `getGameAttribute`.
    source = b"a.engine.getGameAttribute('X');b.engine.getGameAttribute('Y');"
    assert run.engine_holders(parse(source), source) == ["a", "b"]


def test_an_attribute_the_save_holds_in_pieces_is_put_back_together() -> None:
    # `Cards` is four keys, two of them per character. Taking only the fragment
    # that is the whole attribute drops it, and the rules reading it then
    # compute from an empty map and disagree with the game for no reason.
    pieces = [Fragment((0,), {"h": {}}, "Cards0"), Fragment((2,), [7, 8], "CardEquip_0")]
    assert _assemble(pieces) == [{"h": {}}, {"h": {}}, [7, 8]]


def test_a_whole_attribute_is_used_as_it_is() -> None:
    assert _assemble([Fragment((), [1, 2, 3], "OptLacc")]) == [1, 2, 3]


def test_a_recorded_answer_too_big_for_json_is_still_a_number() -> None:
    # The recording tool wrapped these. Left wrapped, 34 large numbers looked
    # like disagreements.
    wrapped = {"type": "large_number", "value": "2.76e+30", "original": 2.76e30}
    assert unwrap(wrapped) == pytest.approx(2.76e30)
    assert unwrap(6) == 6


@pytest.mark.slow
def test_the_installed_game_runs_outside_the_game(
    newest: Callable[[], Version],
) -> None:
    """The whole point, end to end: the game's own arithmetic, offline."""
    from idleonwikibot.core.extract.source import GameNotFound, load_bundle
    from idleonwikibot.core.harness import environment
    from idleonwikibot.core.save.evidence import newest_save

    try:
        run.node()
    except run.NoRuntime as problem:  # pragma: no cover -- depends on the machine
        pytest.skip(str(problem))
    try:
        source = load_bundle().data
    except (GameNotFound, OSError):  # pragma: no cover
        pytest.skip("game bundle not available")
    version = newest()
    save = newest_save(paths.SAVES_ROOT, version)
    if save is None:  # pragma: no cover
        pytest.skip("no saves committed")

    found = run.ask(
        source,
        environment.build(save, version),
        [run.Call("arcane", "ArcaneType", ("ArcaneUpgBonus", 45, 0))],
    )
    # 237 on the build this was written against, against the 57 the deciphered
    # corpus reaches. A collapse in this number means the accessor went in the
    # wrong scope.
    assert len(found.functions) > 200
    answer = found.by_name()["arcane"]
    assert answer.usable, (answer.threw, answer.invented, answer.cold_cache)
    # What a live client returned for the same call on the same account, on
    # 2026-08-24. Not a number this project computed.
    assert answer.value == 6


def test_an_emptied_save_entry_keeps_its_shape_and_its_names() -> None:
    held: Json = [[3, "Blank", -1], {"0": 5, "length": 1}]
    assert emptied(held) == [[0, "Blank", 0], {"0": 0, "length": 1}]


@pytest.mark.slow
def test_the_game_loads_a_save_and_reproduces_the_live_client() -> None:
    """The recorded answers, from a game that started itself on the save they were recorded beside."""
    try:
        run.node()
    except run.NoRuntime as problem:  # pragma: no cover -- depends on the machine
        pytest.skip(str(problem))
    recorded = read_answers(paths.ORACLE_ROOT)
    game, account = game_and_account("1.20b")
    account = replace(account, save=at_the_recording(account.save, paths.OUTSIDE_DATA / "recording_moment.json"))
    [answers] = game.ask([account], calls_for(recorded))
    counted = judge(recorded, answers).counted
    assert set(counted) <= {"agree", "differ"}
    assert counted["differ"] <= 18

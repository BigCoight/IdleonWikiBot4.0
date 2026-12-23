"""A save read nothing binds reads as a fresh account's value, and is recorded."""

from __future__ import annotations

import pytest

from idleonwikibot.core.logic import new_account
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule

DOUBLED = 'D.contains(a.engine.getGameAttribute("Spelunk")[52],Math.round(t))?2*t:t'


class TestANewAccountsValue:
    def test_a_listed_save_read_is_filled_and_recorded(self) -> None:
        with new_account.recording() as filled:
            assert run_rule(DOUBLED, ("t",), (0,)) == 0
        assert filled == ["Spelunk[52]"]

    def test_a_list_the_game_pushes_onto_is_empty_not_a_zero_grid(self) -> None:
        # A zero grid would hold 0, and upgrade 0 would read as doubled.
        assert run_rule(DOUBLED, ("t",), (0,)) == 0
        assert run_rule('a.engine.getGameAttribute("Spelunk")[18][40]') == 0

    def test_a_save_read_the_table_lacks_is_refused_by_its_own_name(self) -> None:
        with pytest.raises(RuleRefused, match=r"`NoSuchSave` is not bound"):
            run_rule('a.engine.getGameAttribute("NoSuchSave")[3]')

    def test_a_block_family_answers_zero(self) -> None:
        with new_account.recording() as filled:
            assert run_rule('1+q._customBlock_MenagerieStuff("UnlockOwned",2,0)') == 1
        assert filled == ["MenagerieStuff(...)"]

    def test_a_new_account_owns_no_companion(self) -> None:
        with new_account.recording() as filled:
            assert run_rule("1+m._customBlock_Companions(35)") == 1
        assert filled == ["Companions(...)"]

    def test_the_callers_binding_wins(self) -> None:
        with new_account.recording() as filled:
            assert run_rule(DOUBLED, ("t",), (3,), bindings={"Spelunk": {52: [3]}}) == 6
        assert filled == []

    def test_a_local_is_still_refused(self) -> None:
        with pytest.raises(RuleRefused, match="is not bound"):
            run_rule("s+1")

    def test_a_repositorys_recording_stops_its_dependents(self) -> None:
        with new_account.recording() as outer, new_account.recording(boundary=True) as inner:
            run_rule(DOUBLED, ("t",), (1,))
        assert inner == ["Spelunk[52]"]
        assert outer == []

    def test_explicit_bindings_name_only_held_terms(self) -> None:
        assert new_account.bindings("Spelunk[52]") == {"Spelunk[52]": []}
        with pytest.raises(KeyError):
            new_account.bindings("NoSuchSave")

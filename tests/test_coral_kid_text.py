"""Coral Kid upgrade texts: running totals left out, the upgrade's own value kept."""

from idleonwikibot.subjects.world_7.coral_reef.coral_reef import _without_saved


def test_a_total_bonus_tail_is_left_out():
    assert _without_saved("God Rank gives }x Class EXP! @ Total Bonus:$x Class EXP") == "God Rank gives }x Class EXP! @"


def test_a_line_reporting_the_players_figures_is_left_out():
    assert _without_saved("Boosts Minor Links! @ (Your Divinity LV of $ boosts them)") == "Boosts Minor Links! "


def test_a_lone_line_keeps_its_own_value_as_a_fill():
    text = "You now get Time Elapsed from any AFK Gains! However, you only get $% as many hours."
    assert _without_saved(text) == "You now get Time Elapsed from any AFK Gains! However, you only get {% as many hours."

"""What gives a god's link bonuses without the link, from the game's two link rules run on an account holding each source."""

from __future__ import annotations

from idleonwikibot.core.wiki.words import among
from idleonwikibot.models.world_5.divinity.divinity_link_source import (
    GodPick,
    LinkGiver,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_5.divinity.divinity_link_source_repo import (
    DivinityLinkSourceRepo,
)

#: The gods whose minor bonus the rule sums over linked characters only, whatever else the account holds.
LINKED_ONLY = {"Purrmep", "Kattlekruk"}


def test_each_source_gives_what_the_rules_give_from_it_alone(cut_build: Version) -> None:
    sources = DivinityLinkSourceRepo.load(cut_build)
    assert [one.giver for one in sources.as_list] == list(LinkGiver)
    doot, pocket = sources.require(LinkGiver.COMPANION), sources.require(LinkGiver.POCKET)
    assert (doot.name, doot.pick, len(doot.major)) == ("King Doot", GodPick.EVERY, len(doot.gods))
    assert set(doot.gods) - set(doot.minor) == set(pocket.gods) - set(pocket.minor) == LINKED_ONLY
    assert (pocket.name, pocket.at_once) == ("Pocket Divinity", 2)
    square, sold = sources.require(LinkGiver.RESEARCH), sources.require(LinkGiver.GEM_SHOP)
    assert (square.name, square.gods, square.major, square.minor) == ("Divine Design", ["Arctis"], ["Arctis"], ["Arctis"])
    assert (sold.gods, sold.major, sold.minor, sold.gems) == (["Snehebatu"], ["Snehebatu"], ["Snehebatu"], 950)


def test_the_volcano_compares_a_god_s_row_with_a_bonus_index(cut_build: Version) -> None:
    volcano = DivinityLinkSourceRepo.load(cut_build).require(LinkGiver.VOLCANO)
    assert (volcano.major, volcano.minor) == (volcano.gods, ["Harriep"])
    assert volcano.minor_of_other == {"Omniphau": "Goharut"}


def test_the_talent_is_one_linked_character_s(cut_build: Version) -> None:
    sources = DivinityLinkSourceRepo.load(cut_build)
    talent = sources.require(LinkGiver.TALENT)
    assert (talent.account, talent.needs_link) == (False, True)
    assert all(one.account and not one.needs_link for one in sources.as_list if one.giver is not LinkGiver.TALENT)
    assert set(talent.gods) - set(talent.major) == LINKED_ONLY
    assert set(talent.gods) - set(talent.minor) == {*LINKED_ONLY, "Harriep", "Goharut"}


def test_the_shorter_of_the_two_lists_is_written() -> None:
    gods = ["a", "b", "c", "d"]
    assert [among(given, gods) for given in (gods, ["a", "b", "c"], ["b"])] == ["All", "All but d", "b"]
    assert among(["a"], ["a"]) == "a"

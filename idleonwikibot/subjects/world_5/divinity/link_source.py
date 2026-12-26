"""A source of a god's link bonuses without the link, as Divinity's table writes it, from `DivinityLinkSourceRepo`."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.effect_notes import other_god_note
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import among, capitalised, listed
from idleonwikibot.models.world_5.divinity.divinity_link_source import (
    DivinityLinkSource,
    GodPick,
    LinkGiver,
)

#: Each source's page.
PAGES = {
    LinkGiver.COMPANION: "Pets", LinkGiver.POCKET: "The Caverns", LinkGiver.VOLCANO: "Coral Kid",
    LinkGiver.RESEARCH: "Research", LinkGiver.GEM_SHOP: "Gem Shop", LinkGiver.TALENT: "Elemental Sorcerer#Polytheism",
}
#: What a player does to have each; the Gem Shop's price goes before its words.
HOW = {
    LinkGiver.COMPANION: "Own the pet",
    LinkGiver.POCKET: "Level the Cosmo majik; enhance it for the second Divine",
    LinkGiver.VOLCANO: "Buy the Coral Kid's upgrade that opens the volcano, then click it to choose",
    LinkGiver.RESEARCH: "Level the grid square",
    LinkGiver.GEM_SHOP: "gems",
    LinkGiver.TALENT: "Put points in the talent, and link that character to any other Divine",
}
#: The volcano, which the game does not name.
VOLCANO = "Coral Kid's Volcano"


class LinkSourceShown(d.Shown[DivinityLinkSource]):
    """The source's name and page, and its gods, bonuses, characters and way to have it in the page's words."""

    title: str
    page: str
    divines: str
    major_from: str
    minor_from: str
    characters: str
    how: str
    note: str | None = None

    @classmethod
    def of(cls, one: DivinityLinkSource, source: Source, **given: object) -> LinkSourceShown:
        divines = {
            GodPick.EVERY: "All", GodPick.FIXED: listed(one.gods), GodPick.CHOSEN: " ".join((figure(one.at_once), "of your choice")),
            GodPick.LEVEL: " ".join(("By the last digit of its level:",
                                     ", ".join(" ".join((figure(at), god)) for at, god in enumerate(one.gods)))),
        }[one.pick]
        return super().of(
            one, source, title=capitalised(one.name) if one.name else VOLCANO, page=PAGES[one.giver], divines=divines,
            major_from=among(one.major, one.gods), minor_from=among(one.minor, one.gods),
            characters="All" if one.account else "Only the one with the talent",
            how=" ".join(filter(None, (figure(one.gems) if one.gems else "", HOW[one.giver]))),
            note=other_god_note(one.minor_of_other),
        )


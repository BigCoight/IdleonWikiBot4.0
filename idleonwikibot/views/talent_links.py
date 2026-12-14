"""Where the wiki shows each talent's card: the page of the first tab, in the game's order, that shows it."""

from __future__ import annotations

from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos.talents.talent_tree_repo import TalentTreeRepo

#: The page every special tab's talents are on; a class tab's are on the tab's own page.
SPECIAL_TALENTS = "Special Talents"


def talent_links(loader: Loader) -> dict[int, str]:
    """Each talent's link to its card, by the talent's number: ``<page>#<name>``."""
    out: dict[int, str] = {}
    for name, tree in loader.get(TalentTreeRepo).items():
        page = SPECIAL_TALENTS if tree.special else str(name).title()
        for one in tree.talents:
            out.setdefault(one.id, f"{page}#{one.name}")
    return out

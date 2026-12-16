"""The scores a colosseum's chests need, run from the code that spawns them."""

from __future__ import annotations

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.world_1.colosseum.colosseum_chests import COLOSSEUM_CHESTS
from idleonwikibot.models.world_1.colosseum.colosseum_chest import ColosseumChest
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_1.colosseum.colosseum_repo import ColosseumRepo

SECTION = "ColosseumInfo"


class ColosseumChestRepo(Repository[ColosseumChest]):
    """One row per chest of every colosseum, keyed ``<colosseum>:<chest>:<order>``.

    Each chest's comparison is run with the colosseum's number (from 1, in
    `ColosseumRepo`'s order, which is ``ColosseumInfo``'s) and the loop's
    counter bound; the chests of a kind are counted as its loop counts them.
    """

    sections = (SECTION,)
    place = Place("Colosseum", plumbing=True)

    colosseums: ColosseumRepo

    def build(self) -> None:
        found = self.fact(COLOSSEUM_CHESTS)
        if found is None:
            return
        lists = {"h": {SECTION: self.version.section_read_by_rules(SECTION)}}
        for number, (name, _arena) in enumerate(self.colosseums.items(), start=1):
            for kind in found.chests:
                for order in range(int(kind.count)):
                    bindings: dict[str, Evaluated] = {"CustomLists": lists, kind.colosseum: number, kind.counter: order}
                    try:
                        score = real(run_rule(kind.expression, bindings=bindings))
                    except RuleRefused as error:
                        self.refused(f"{COLOSSEUM_CHESTS.name} {name} {kind.chest}", error)
                        break
                    self.add(f"{name}:{kind.chest}:{order}", ColosseumChest(
                        colosseum=name, chest=kind.chest, order=order, score=score))

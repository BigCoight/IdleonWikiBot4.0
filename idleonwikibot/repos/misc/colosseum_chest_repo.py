"""The scores a colosseum's chests need, run from the code that spawns them."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.models.misc.colosseum_chest import ColosseumChest
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.colosseum_repo import ColosseumRepo

FACT = "colosseum_chests"
SECTION = "ColosseumInfo"


class ColosseumChestRepo(Repository[ColosseumChest]):
    """One row per chest of every colosseum, keyed ``<colosseum>:<chest>:<order>``.

    Each chest's comparison is run with the colosseum's number (from 1, in
    `ColosseumRepo`'s order, which is ``ColosseumInfo``'s) and the loop's
    counter bound; the chests of a kind are counted as its loop counts them.
    """

    sections = (FACTS, SECTION)
    category = "Misc"

    colosseums: ColosseumRepo

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        lists = {"h": {SECTION: self.section(SECTION)}}
        for number, (name, _arena) in enumerate(self.colosseums.items(), start=1):
            for kind in found["chests"]:
                for order in range(int(kind["count"])):
                    bindings = {"CustomLists": lists, kind["colosseum"]: number, kind["counter"]: order}
                    try:
                        score = float(run_rule(kind["expression"], bindings=bindings))
                    except RuleRefused as error:
                        self.version.problem(f"{FACT} {name} {kind['chest']}: {error}")
                        break
                    self.add(f"{name}:{kind['chest']}:{order}", ColosseumChest(
                        colosseum=name, chest=kind["chest"], order=order, score=score))

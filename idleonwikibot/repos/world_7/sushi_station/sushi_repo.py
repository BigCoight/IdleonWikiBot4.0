"""The sushi."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.sushi import Sushi
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The six rows of `Research` that describe the sushi between them. Named in
#: `overrides/names/section_indexes/`; two of the six on content alone.
NAMES, CATEGORY, LABEL, BASE, DESCRIPTION, BONUS = section_indexes(
    "Research",
    "SushiNames",
    "SushiCategory",
    "SushiLabel",
    "KnowledgeBonusSpecific",
    "SushiUnlockBonus",
    "SushiStuff",
)


class SushiRepo(Repository[Sushi]):
    """`Research`, read at six entries, keyed by the sushi's name.

    They are not all parallel. Names, descriptions and bonuses are one per
    sushi, 64 on 1.22. The category row is 59, and each of its values indexes
    an eleven-entry table of labels and base values, so a sushi's knowledge
    takes two hops. A sushi past the end of the category row takes category 0,
    which is what the game's `asNumber` makes of the missing entry.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Sushi Station")

    def build(self) -> None:
        rows = values_by_position(self.research_lists)
        needed = (NAMES, CATEGORY, LABEL, BASE, DESCRIPTION, BONUS)
        if len(rows) <= max(needed):
            self.version.problem(
                f"Research holds {len(rows)} entries; the sushi rows go up to "
                f"{max(needed)}"
            )
            return

        names, categories = rows[NAMES], rows[CATEGORY]
        labels, bases = rows[LABEL], rows[BASE]
        if len(labels) != len(bases):
            self.version.problem(
                f"Research[{LABEL}] has {len(labels)} knowledge label(s) and "
                f"Research[{BASE}] {len(bases)} base value(s); they are read as "
                f"one table"
            )
        for at in (DESCRIPTION, BONUS):
            if len(rows[at]) != len(names):
                self.version.problem(
                    f"Research[{at}] has {len(rows[at])} entries where there are "
                    f"{len(names)} sushi"
                )

        known = min(len(labels), len(bases))
        for index, name in enumerate(names):
            named = int(str(categories[index])) if index < len(categories) else 0
            which: int | None = named
            if not 0 <= named < known:
                self.version.problem(
                    f"Sushi {name!r} names knowledge type {named}, which the "
                    f"{known}-entry knowledge table has not got"
                )
                which = None
            sushi = Sushi(
                index=index,
                name=name,
                unlock_description=rows[DESCRIPTION][index],
                unlock_bonus=number_of(rows[BONUS][index]),
                knowledge_category=which,
                knowledge_label=labels[which] if which is not None else "",
                knowledge_base=number_of(bases[which]) if which is not None else 0,
            )
            self.add(str(sushi.name), sushi)

"""The sushi."""

from __future__ import annotations

from idleonwikibot.models.world7.sushi import Sushi
from idleonwikibot.repos.base import Repository

#: The six rows of `Research` that describe the sushi between them. Named in
#: `overrides/names/section_indexes/`; two of the six on content alone.
NAMES, CATEGORY, LABEL, BASE, DESCRIPTION, BONUS = 30, 33, 34, 35, 36, 37


class SushiRepo(Repository[Sushi]):
    """`Research`, read at six entries, keyed by the sushi's name.

    They are not all parallel, and reading them as though they were is the trap.
    Names, descriptions and bonuses are 63 long, one per sushi. The category row
    is 58 -- one per sushi that has a knowledge type -- and each of its values
    indexes an eleven-entry table of labels and base values. So a sushi's
    knowledge takes two hops, and the five past the end of the category list
    have none rather than borrowing another sushi's.
    """

    sections = ("Research",)
    category = "Worlds/7"

    def build(self) -> None:
        rows = self.section()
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
            which: int | None = None
            if index < len(categories):
                which = int(str(categories[index]))
                if not 0 <= which < known:
                    self.version.problem(
                        f"Sushi {name!r} names knowledge type {which}, which the "
                        f"{known}-entry knowledge table has not got"
                    )
                    which = None
            self.add(
                str(name).replace("_", " ").strip(),
                Sushi(
                    index=index,
                    name=name,
                    unlock_description=rows[DESCRIPTION][index],
                    unlock_bonus=rows[BONUS][index],
                    knowledge_category=which,
                    knowledge_label=labels[which] if which is not None else "",
                    knowledge_base=bases[which] if which is not None else 0,
                ),
            )

"""How a Palette colour's bonus and chances follow its level, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_palette_rule import GamingPaletteRule
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: What the record is filed under inside the section.
FACT = "palette_rules"

#: The one row.
ONLY = "palette"

#: The `GamingPalette` columns the model reads as ``level_up_base``,
#: ``level_up_exponent`` and ``unlock_chance_base``; the fact must name the same.
COLUMNS = {"base_column": 6, "scale_column": 7, "unlock_column": 8}


class GamingPaletteRuleRepo(Repository[GamingPaletteRule]):
    """One row, ``palette``, from the ``palette_rules`` code fact.

    Refuses the fact where the columns it reads are not the ones
    :class:`GamingPalette` names ``level_up_base``, ``level_up_exponent`` and
    ``unlock_chance_base``.

    A build extracted before the fact existed holds nothing here.
    """

    sections = (FACTS,)
    category = "Worlds/5"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        moved = {key: found[key] for key, at in COLUMNS.items() if found[key] != at}
        if moved:
            self.version.problem(f"{FACT}: the game reads GamingPalette columns {moved}, not {COLUMNS}")
            return
        self.add(ONLY, GamingPaletteRule(decay_half=found["decay_half"], scale_less=found["scale_less"],
                                         scale_least=found["scale_least"]))

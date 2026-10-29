"""The Jelly Operator's cells."""

from __future__ import annotations

from idleonwikibot.facts.world_7.jelly_operation.jelly_rules import JELLY_RULES
from idleonwikibot.facts.world_7.jelly_operation.jelly_screen import JELLY_SCREEN
from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.jelly_operation.jelly_cell import JellyCell
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of `Research` holding each cell's shape: its slots as offsets from
#: its core on a grid 18 slots wide, comma-joined.
SHAPES = section_index("Research", "JellyCellShapes")

#: What the cell screen writes where a cell has no special.
NO_SPECIAL = "_"


class JellyCellRepo(Repository[JellyCell]):
    """Every cell the game lists, keyed by its index.

    Four lists indexed by the cell: the screen's names, passives and specials
    (``jelly_screen``), the base damage and attack interval (``jelly_rules``)
    and the shapes, ``Research[49]``. **The names set how many cells there
    are**; a shorter damage, interval or shape list is reported and the cells
    past it are not published, because a cell with another cell's stats is a
    wrong fact rather than a missing one. The passives stop one short of the
    names on 1.22, and a cell past them has no passive.

    A build extracted before the facts existed holds nothing here.
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Jelly Operation")

    def build(self) -> None:
        screen = self.fact(JELLY_SCREEN)
        rules = self.fact(JELLY_RULES)
        if screen is None or rules is None:
            return
        research = values_by_position(self.research_lists)
        if len(research) <= SHAPES:
            self.version.problem(
                f"Research has {len(research)} entries; the Jelly cell shapes are at {SHAPES}"
            )
            return
        names: list[str] = screen.cell_names
        shapes = research[SHAPES]
        reach = min(len(names), len(rules.damages), len(rules.cooldowns), len(shapes))
        if reach < len(names):
            self.version.problem(
                f"the Jelly screen names {len(names)} cells, and the damages, intervals and "
                f"Research[{SHAPES}] shapes reach {reach}; only those are read"
            )
        passives: list[str] = screen.cell_passives
        for index in range(reach):
            try:
                cell = JellyCell(
                    index=index,
                    name=names[index],
                    damage=rules.damage_scale * rules.damages[index],
                    attack_frames=rules.cooldown_scale * rules.cooldowns[index],
                    passive=passives[index] if index < len(passives) else "",
                    special=""
                    if screen.cell_specials[index] == NO_SPECIAL
                    else screen.cell_specials[index],
                    shape=[int(one) for one in str(shapes[index]).split(",")],
                    obtainable=index < rules.cells_most,
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Jelly cell {index}: {error}")
                continue
            self.add(str(index), cell)

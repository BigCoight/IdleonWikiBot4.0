"""The alchemy bubbles."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from string import capwords
from typing import Any

from idleonwikibot.facts.world_2.alchemy.cauldron_names import CAULDRON_NAMES
from idleonwikibot.models._core.common.component import Component, component_for
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.group import Group
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_2.alchemy.alchemy_bubbles.alchemy_bubble import (
    AlchemyBubble,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection, Value
from idleonwikibot.repos._core.overrides import load, placeholder_names
from idleonwikibot.repos._core.places import Place

#: Columns holding the four ingredient slots, and the columns holding how many
#: of each. The two runs are not adjacent -- the game puts the description
#: between them -- which is why they are written out rather than walked.
INGREDIENTS = section_column((5, 6, 7, 8))
QUANTITIES = section_column((11, 12, 13, 14))

#: The game's word for an unused ingredient slot.
BLANK = "Blank"

NAME = section_column(0)
X1 = section_column(1)
X2 = section_column(2)
SCALING = section_column(3)
DESCRIPTION = section_column(9)

#: Which group of `AlchemyDescription` holds the vials, and which the Liquid
#: Shop. The cauldrons come first, named by the `cauldron_names` code fact;
#: `overrides/tables/cauldrons.toml` names the groups after them.
VIALS = section_column(4)
LIQUID_SHOP = section_column(5)

#: The Liquid Shop's column holding the price growth per purchase. Read on that
#: group only: the cost rule reads it there and nowhere else.
COST_GROWTH = section_column(4)

#: This table's own padding vocabulary, on top of the shared list. A bubble
#: called `BUBBLE` is the game keeping a slot warm; the word is only a
#: placeholder *here*, which is why it is not in `overrides/layout/placeholders.toml`
#: where every repository would see it.
PADDING = frozenset({"bubble", "empty space"})


def cauldron_names(drawn: Mapping[str, str], problem: Callable[[str], None]) -> list[str]:
    """Every group's name in order: the cauldrons the screen draws, then the groups ``cauldrons.toml`` names.

    A drawn name is read word by word (``POWER_CAULDRON`` is ``Power Cauldron``) unless the file
    spells it (``HIGH-IQ_CAULDRON``); a spelling for a name the screen no longer draws is reported.
    """
    held = load("cauldrons")
    spellings = {str(key): str(value) for key, value in held.get("spellings", {}).items()}
    said = [drawn[key] for key in sorted(drawn, key=int)]
    for gone in sorted(set(spellings) - set(said)):
        problem(f"cauldrons.toml spells {gone!r}, which the cauldron screen no longer draws")
    return [spellings.get(one) or capwords(spaced(one).lower()) for one in said] + [str(one) for one in held["after"]]


class AlchemyBubbleRepo(Repository[AlchemyBubble]):
    """`AlchemyDescription`, keyed by the bubble's name.

    Keyed by cauldron and name: thirteen names appear in two cauldrons.

    **The vials are one of the cauldrons here, and this is the only place they
    are published.** Their names and text are the fifth group of this section;
    their brew chance is `AlchemyVialItemsPCT`, in step with it, and is read
    here rather than in a repository of its own. The ingredient needs no second
    table: the vial's first requirement already is it, in all 86 rows.

    Rows are 12, 16 or 17 columns wide. The wide ones pair ingredient slots 5-8
    with quantity slots 11-14; the 12-column ones are vials, which name what they
    are made from and never how many -- their column 11 is the bonus key.
    Pairing the two runs unconditionally makes a vial come out as `Copper` times
    `OrangeBrew`.

    An ingredient with no quantity is recorded with **-1**, which is this
    project's existing word for "a reference, not an amount": `Component.render`
    already prints such a component as the bare item.
    """

    sections = (
        "AlchemyDescription",
        "AlchemyVialItemsPCT",
        "AlchemyVialQTYreq",
    )
    columns_from = "AlchemyDescription"
    descriptions = GroupedSection(Texts, "AlchemyDescription")
    vial_chances = Value(Texts, "AlchemyVialItemsPCT")
    place = Place("Alchemy", "Alchemy Bubbles")

    def build(self) -> None:
        drawn = self.fact(CAULDRON_NAMES)
        if drawn is None:
            self.version.problem(f"{CAULDRON_NAMES.name} read no cauldron; each is named by its group")
        names = cauldron_names(drawn.names if drawn is not None else {}, self.version.problem)
        groups = self.descriptions
        chances = self._vial_chances(groups, names)
        if len(names) != len(groups):
            self.version.problem(
                f"AlchemyDescription holds {len(groups)} group(s) but the cauldron screen and "
                f"overrides/tables/cauldrons.toml name {len(names)}"
            )
        for held in groups:
            group, rows = held.position, held.rows
            cauldron = names[group] if group < len(names) else f"Cauldron {group}"
            for index, entry in rows.items():
                row = entry.values
                name = str(row[NAME]).replace("_", " ").strip()
                self.add(
                    f"{cauldron}: {name}",
                    AlchemyBubble.model_validate({
                        "cauldron": cauldron,
                        "index": index,
                        "name": row[NAME],
                        "scaling": Scaling.model_validate({"func": str(row[SCALING]), "x1": row[X1], "x2": row[X2]}),
                        "description": row[DESCRIPTION] if len(row) > DESCRIPTION else "",
                        "bonus_key": str(row[-1]),
                        "requirements": self._ingredients(cauldron, index, row),
                        "chance": chances.get((cauldron, index)),
                        "cost_growth": row[COST_GROWTH] if group == LIQUID_SHOP else None,
                    }),
                )

    def groups(self) -> list[str]:
        """Each group's name in the section's order: the cauldrons, then the vials and the Liquid Shop."""
        return list(dict.fromkeys(str(one.cauldron) for one in self.as_list))

    def _vial_chances(self, groups: list[Group[Texts]], names: list[str]) -> dict[tuple[str, int], str]:
        """Each vial's brew chance, keyed by the row it belongs to.

        ``AlchemyVialItemsPCT`` is a flat list in step with the vial group of
        this section, so the *n*th chance is the *n*th vial. Returned as a
        mapping rather than applied by position, because the cauldrons are read
        in the same loop and a list indexed by the wrong counter would put a
        vial's chance on a bubble.

        Out of step is reported and costs the chances rather than the bubbles:
        the game has added vials mid-table before, and guessing an alignment
        would put the wrong per cent on 86 rows.
        """
        cauldron = names[VIALS] if len(names) > VIALS else None
        rows = groups[VIALS].rows if len(groups) > VIALS else {}
        chances = self.vial_chances.values
        if cauldron is None or len(rows) != len(chances):
            self.version.problem(
                f"AlchemyVialItemsPCT holds {len(chances)} chance(s) and the vial "
                f"group of AlchemyDescription holds {len(rows)}; no vial is given "
                f"a brew chance"
            )
            return {}
        return {(cauldron, index): value for index, value in enumerate(chances)}

    def is_placeholder(self, key: str, value: AlchemyBubble) -> bool:
        """Recognised from the bubble's name, not from the key.

        The key carries the cauldron, so the shared check -- which tests the key
        -- would never match. Same reason `CardRepo` overrides this.
        """
        name = str(value.name).strip().lower()
        return name in PADDING or name in placeholder_names()

    def _ingredients(self, cauldron: str, index: int, row: Any) -> list[Component]:
        """What the bubble is brewed from, stopping at the first empty slot.

        A row too short to hold the quantity run is a vial: it names its
        ingredients and not how many, so each is recorded with -1 rather than
        with a zero this table never states.
        """
        found = []
        # A row that does not reach the quantity run is a vial. Testing the row's
        # width once is the difference between reading a vial and reading its
        # bonus key as a number.
        has_quantities = len(row) > max(QUANTITIES)
        for item_at, quantity_at in zip(INGREDIENTS, QUANTITIES, strict=True):
            if item_at >= len(row) or str(row[item_at]) == BLANK:
                break
            quantity: Any = -1
            if has_quantities:
                if not _is_number(row[quantity_at]):
                    self.version.problem(
                        f"AlchemyDescription[{cauldron}] row {index} has the "
                        f"ingredient {row[item_at]!r} and {row[quantity_at]!r} "
                        f"where a quantity belongs"
                    )
                    break
                quantity = row[quantity_at]
            found.append(component_for(str(row[item_at]), quantity))
        return found


def _is_number(value: Any) -> bool:
    try:
        float(str(value))
    except ValueError:
        return False
    return True

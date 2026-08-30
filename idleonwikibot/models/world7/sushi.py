"""The sushi station."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class Sushi(Model):
    """One sushi: what it is called, what knowledge it needs, what it unlocks.

    Six rows of `Research` describe the sushi between them, and they are **not
    all parallel**. Names, unlock descriptions and unlock bonuses run one per
    sushi, 63 each. The knowledge category runs 58 -- one per sushi that has
    one -- and its value is an index into an eleven-entry table of knowledge
    labels and base values. So a sushi's knowledge is reached in two hops, and
    the five sushi past the end of the category list have none.

    None of the six is named by a logic rule; two are named in
    `overrides/names/section_indexes/` on the strength of their contents.
    """

    index: Count
    name: DisplayText
    unlock_description: DisplayText
    unlock_bonus: Numeric

    #: Which knowledge type the sushi feeds, and what that type gives. Absent
    #: for the sushi the category list does not reach.
    knowledge_category: Count | None = None
    knowledge_label: DisplayText = ""
    knowledge_base: Numeric = 0

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)


class SushiStationUpgrade(Model):
    """One upgrade to the station itself."""

    name: DisplayText = at(0)
    base_cost: Numeric = at(1)
    cost_scaling: Numeric = at(2)
    max_level: Count = at(3)
    x1: Numeric = at(4)
    description: DisplayText = at(5)

    #: Where the interface lists it, from `Research[32]`.
    display_order: Count = 0

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return str(self.name)

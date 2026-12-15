"""The lines the Gaming screens draw beside a bits multiplier."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class GamingBitsTexts(Model):
    """Each screen's line around the bits multiplier it shows (the ``gaming_bits_texts`` fact):
    ``{`` where it draws the value, ``]`` where it draws the count the value grows with."""

    #: The Log Book's line, by the species discovered.
    species: str
    #: King Rat of Olde's line, by the crowns reclaimed.
    crowns: str
    #: The Immortal Snail's bits line.
    snail: str
    #: The Bog Log's bits line.
    log: str
    #: The Mutation upgrade's line, its evolution chance drawn in percent.
    mutation: str
    #: What the Mutation screen multiplies the rule's chance by to draw it.
    mutation_scale: float

    @classmethod
    def none(cls) -> GamingBitsTexts:
        """No lines, where a build's code holds none: the rows then take the wiki's words."""
        return cls(species="", crowns="", snail="", log="", mutation="", mutation_scale=1)

    def render(self) -> str:
        return " | ".join((self.species, self.crowns, self.snail, self.log, self.mutation))

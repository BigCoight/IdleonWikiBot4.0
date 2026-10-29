"""The spelunking elixirs."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_7.spelunking.elixirs.elixir import SpelunkingElixir
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: Which entries of the ragged `Spelunky` array describe the elixirs. The
#: sentences and the numbers that fill them in, in step.
DESCRIPTIONS, QUANTITIES = section_indexes(
    "Spelunky", "SpelunkingElixirDescriptions", "ElixirEffectQTY"
)


class SpelunkingElixirRepo(Repository[SpelunkingElixir]):
    """`Spelunky` at two entries, keyed by the elixir's position.

    Keyed by position because the game names none of them: entry 1 is twelve
    copies of `Name0`. The wiki numbers its pictures the same way, so a position
    is what a page has to work with anyway.

    Entry 17 is `ElixirEffectQTY` on the game's own evidence -- a rule reads it
    under that name. Entry 16 is the sentence each number belongs to, paired by
    position and nothing else.

    No ``row_path``: that says which entry holds the rows and how one is
    delimited, and an elixir is not a delimited row. It is one whole entry of
    one list paired with one whole entry of another.

    **Two lists out of step would pair the wrong number with the wrong
    sentence**, which is a wrong fact rather than a missing one, so a length
    mismatch is reported and the run keeps only as many as both sides have.
    """

    sections = ("Spelunky",)
    spelunky_lists = Section(Texts, "Spelunky")
    place = Place("Spelunking", "Elixirs")

    def build(self) -> None:
        section = values_by_position(self.spelunky_lists)
        if len(section) <= QUANTITIES:
            self.version.problem(
                f"Spelunky has {len(section)} entries; the elixirs were at "
                f"{DESCRIPTIONS} and {QUANTITIES}. The array's layout may have "
                f"changed."
            )
            return

        said, many = section[DESCRIPTIONS], section[QUANTITIES]
        if len(said) != len(many):
            self.version.problem(
                f"Spelunky[{DESCRIPTIONS}] holds {len(said)} elixir descriptions "
                f"and [{QUANTITIES}] holds {len(many)} quantities; pairing them "
                f"by position would put a number against the wrong sentence"
            )

        for index in range(min(len(said), len(many))):
            try:
                elixir = SpelunkingElixir(
                    position=index + 1,
                    description=said[index],
                    quantity=number_of(many[index]),
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{DESCRIPTIONS}][{index}]: {error}")
                continue
            self.add(str(elixir.position), elixir)

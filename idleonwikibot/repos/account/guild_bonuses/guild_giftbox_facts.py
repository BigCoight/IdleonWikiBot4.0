"""What a Guild Giftbox rolls."""

from __future__ import annotations

from idleonwikibot.facts._core.roll_leaf import outcome_fields
from idleonwikibot.facts.account.guild_bonuses.guild_giftbox import GUILD_GIFTBOX
from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollOutcome
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class GuildGiftboxFacts(Repository[RollOutcome]):
    """`_customblocks.guild_giftbox`, one row per outcome, keyed by its place in the code."""
    place = Place("Guild Bonuses")

    def build(self) -> None:
        found = self.fact(GUILD_GIFTBOX)
        if found is None:
            return
        for index, leaf in enumerate(found.outcomes):
            try:
                outcome = RollOutcome.model_validate({"index": index, **outcome_fields(leaf)})
            except ValueError as error:
                self.version.problem(f"{GUILD_GIFTBOX.name} {index}: {error}")
                continue
            self.add(str(index), outcome)

"""What a Guild Giftbox rolls."""

from __future__ import annotations

from idleonwikibot.models.misc.roll_outcome import RollOutcome, outcome_fields
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the box under.
FACT = "guild_giftbox"


class GuildGiftboxRepo(Repository[RollOutcome]):
    """`_customblocks.guild_giftbox`, one row per outcome, keyed by its place in the code."""

    sections = (FACTS,)
    category = "Worlds/3"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for index, leaf in enumerate(found["outcomes"]):
            try:
                outcome = RollOutcome.model_validate({"index": index, **outcome_fields(leaf)})
            except ValueError as error:
                self.version.problem(f"{FACT} {index}: {error}")
                continue
            self.add(str(index), outcome)

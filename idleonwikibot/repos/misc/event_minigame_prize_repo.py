"""What each event minigame pays."""

from __future__ import annotations

from idleonwikibot.models.misc.event_minigame_prize import EventMinigamePrize
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the event screen under.
FACT = "event_screen"


class EventMinigamePrizeRepo(Repository[EventMinigamePrize]):
    """`_customblocks.event_screen`'s prize chains, one row per tier.

    Keyed ``method:minigame:tier``. The odds the screen shows are one list,
    best tier first, for the minigame it offers; they are paired with that
    chain's tiers by position, and a count that does not match is reported
    rather than paired short.
    """

    sections = (FACTS,)
    category = "Events"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        live = found.get("selector")
        odds = found.get("odds") or []
        index = 0
        for chain in found.get("chains", []):
            is_live = live is not None and chain["selector"] == live
            if is_live and odds and len(odds) != len(chain["tiers"]):
                self.version.problem(
                    f"{FACT}: {len(odds)} odds for the live minigame's "
                    f"{len(chain['tiers'])} tiers; the odds are not paired"
                )
            paired = is_live and len(odds) == len(chain["tiers"])
            for tier, one in enumerate(chain["tiers"]):
                shown = odds[tier] if paired else None
                try:
                    prize = EventMinigamePrize.model_validate(
                        {
                            "index": index,
                            "minigame": chain["selector"],
                            "live": is_live,
                            "method": chain["method"],
                            "trigger": chain["trigger"],
                            "tier": tier,
                            "test": one["test"],
                            "row": one["row"],
                            "account_slots": one["slots"],
                            "items": [
                                {"item": item, "quantity": quantity}
                                for item, quantity in one["items"]
                            ],
                            "ribbons": one["ribbons"],
                            "computed": one["computed"],
                            "chance_shown": shown,
                            "chance": _fraction(shown),
                        }
                    )
                except ValueError as error:
                    self.version.problem(f"{FACT} {chain['method']} tier {tier}: {error}")
                    continue
                self.add(f"{chain['method']}:{chain['selector']}:{tier}", prize)
                index += 1


def _fraction(shown: str | None) -> float | None:
    """``"1.318%"`` as 0.01318; `None` for no odds."""
    if shown is None:
        return None
    return float(shown.strip().rstrip("%")) / 100

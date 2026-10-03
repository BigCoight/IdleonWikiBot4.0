"""What each event minigame pays."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.event_minigames import TURN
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

    **A build with no selector offers the wheel alone**, and shows no odds: the
    wheel lands by angle (``wheel``), so a tier's chance is the share of the turn
    its slot's slices cover, and the chain it pays from is the one whose tiers
    test the slot the wheel writes. Such a tier has a chance and nothing shown.
    """

    sections = (FACTS,)
    category = "Events"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        rows, problems = prizes_of(found)
        for problem in problems:
            self.version.problem(problem)
        for key, prize in rows:
            self.add(key, prize)


def prizes_of(found: dict[str, Any]) -> tuple[list[tuple[str, EventMinigamePrize]], list[str]]:
    """The fact's prize chains as tiers keyed ``method:minigame:tier``, and what was refused."""
    rows: list[tuple[str, EventMinigamePrize]] = []
    problems: list[str] = []
    live = found.get("selector")
    odds = found.get("odds") or []
    wheel = found.get("wheel") if live is None else None
    index = 0
    for chain in found.get("chains", []):
        spun = wheel_chances(chain, wheel) if wheel is not None else None
        is_live = (live is not None and chain["selector"] == live) or spun is not None
        if is_live and odds and len(odds) != len(chain["tiers"]):
            problems.append(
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
                        "chance": spun[tier] if spun is not None else _fraction(shown),
                    }
                )
            except ValueError as error:
                problems.append(f"{FACT} {chain['method']} tier {tier}: {error}")
                continue
            rows.append((f"{chain['method']}:{chain['selector']}:{tier}", prize))
            index += 1
    return rows, problems


def wheel_chances(chain: dict[str, Any], wheel: dict[str, Any]) -> list[float] | None:
    """Each tier's share of the wheel's turn, if ``chain`` pays from where it lands.

    A tier tests ``n==this._GenINFO[<slot>]`` (after any statements the minifier
    folded in front of it); the last tests nothing and takes
    every slot the others do not. None if the chain tests anything else.
    """
    landed = f"this._GenINFO[{wheel['slot']}]"
    share: dict[int, float] = {}
    lower = 0.0
    for upper, slot in wheel["slices"]:
        share[int(slot)] = share.get(int(slot), 0.0) + float(upper) - lower
        lower = float(upper)
    tested: list[int | None] = []
    for tier in chain["tiers"]:
        test = tier["test"]
        if test is None:
            tested.append(None)
            continue
        # A minified condition can carry statements folded in front of its
        # comparison with commas; the comparison is the last part.
        number, _, read = str(test).rsplit(",", 1)[-1].partition("==")
        if read != landed or not number.isdigit():
            return None
        tested.append(int(number))
    rest = sum(width for slot, width in share.items() if slot not in tested)
    return [
        (share.get(slot, 0.0) if slot is not None else rest) / TURN for slot in tested
    ]


def _fraction(shown: str | None) -> float | None:
    """``"1.318%"`` as 0.01318; `None` for no odds."""
    if shown is None:
        return None
    return float(shown.strip().rstrip("%")) / 100

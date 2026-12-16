"""What each obol stack gives, from the inventory's own opening branch."""

from __future__ import annotations

from idleonwikibot.models.world_2.obols.obol_stack_obol import ObolStackObol
from idleonwikibot.overrides.constants import bot_parameter, pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The stacks that draw three obols from a threshold list, each with the
#: `RANDOlist` entry it reads (by its name in `overrides/tables/randolist.toml`)
#: and the draw a third obol is raised to when neither of the first two reached
#: it. The inventory's branch for ``GemP9``/``GemP10`` draws
#: ``randomFloatBetween(0, 100)`` three times and takes the first pair whose
#: threshold is above the draw; when neither earlier draw reached 67 (65 for
#: ``GemP10``), the third is drawn from ``randomFloatBetween(67, 100)``.
THRESHOLD_STACKS = {"GemP9": ("obol_stack1", 67.0), "GemP10": ("obol_stack2", 65.0)}

#: The stacks that draw one obol, every one of their list equally likely: the
#: same branch skips the second and third draws for these. ``GemP19`` reads
#: `RANDOlist`'s ``boss_obols``; ``GemP25`` and ``GemP35`` draw
#: ``"ObolHyper" + randomInt(0, 3)`` and ``"ObolHyperB" + randomInt(0, 3)``.
LIST_STACKS = {"GemP19": "boss_obols"}
FAMILY_STACKS = {"GemP25": ("ObolHyper", 0, 3), "GemP35": ("ObolHyperB", 0, 3)}

#: How many obols a threshold stack draws, and the one-obol stacks.
THREE = pending(3)
ONE = pending(1)

#: The scale a threshold list's draws are on.
SCALE = bot_parameter(100.0, why="a bound, step or probe of the bot's own search, not a value of the game")


class ObolStackRepo(Repository[ObolStackObol]):
    """One row per stack and obol, keyed ``stack:obol``.

    **A threshold stack's odds count the raised third draw.** Each draw falls
    in an obol's band of the list (from the threshold before it to its own, out
    of 100); the third draw is confined to the bands at or above the floor when
    neither earlier draw reached it. ``chance`` is that of at least one of the
    obol from one stack, worked out over the three draws exactly.

    **Refused rather than guessed:** a list this cannot find is reported, and a
    list whose thresholds do not climb to 100 is reported and has no rows.
    """

    sections = ("RANDOlist",)
    place = Place("Obols", plumbing=True)

    rando: RandoListRepo

    def build(self) -> None:
        for stack, (listing, floor) in THRESHOLD_STACKS.items():
            bands = self._bands(listing)
            if bands is None:
                continue
            for item, (low, high) in bands.items():
                self.add(
                    f"{stack}:{item}",
                    ObolStackObol(
                        stack=stack, item=item, draws=THREE,
                        chance=_three_draws(low, high, floor),
                    ),
                )
        for stack, listing in LIST_STACKS.items():
            entry = self.rando.get(listing)
            if entry is None:
                self.version.problem(f"RANDOlist has no entry named {listing!r}")
                continue
            values = [str(one) for one in entry.elements]
            for item in dict.fromkeys(values):
                share = values.count(item) / len(values)
                self.add(
                    f"{stack}:{item}",
                    ObolStackObol(stack=stack, item=item, draws=ONE, chance=share),
                )
        for stack, (family, low, high) in FAMILY_STACKS.items():
            members = [f"{family}{at}" for at in range(low, high + 1)]
            for item in members:
                self.add(
                    f"{stack}:{item}",
                    ObolStackObol(stack=stack, item=item, draws=ONE, chance=1 / len(members)),
                )

    def _bands(self, listing: str) -> dict[str, tuple[float, float]] | None:
        """Each obol of a threshold list and its band of the draw, ``[low, high)``."""
        entry = self.rando.get(listing)
        if entry is None:
            self.version.problem(f"RANDOlist has no entry named {listing!r}")
            return None
        values = list(entry.elements)
        bands: dict[str, tuple[float, float]] = {}
        floor = 0.0
        for index in range(len(values) // 2):
            item, top = str(values[2 * index]), float(values[2 * index + 1])
            bands[item] = (floor, top)
            floor = top
        if floor < SCALE:
            self.version.problem(
                f"RANDOlist {listing!r} climbs to {floor:g}, not {SCALE:g}; its stack is left out"
            )
            return None
        return bands


def _three_draws(low: float, high: float, floor: float) -> float:
    """The chance of at least one draw in ``[low, high)`` over three draws.

    The first two are uniform over the whole scale; the third is uniform over
    ``[floor, scale)`` when neither of the first two reached the floor, and over
    the whole scale otherwise.
    """
    band = (min(high, SCALE) - low) / SCALE
    above = (SCALE - floor) / SCALE
    band_above = max(0.0, min(high, SCALE) - max(low, floor)) / SCALE
    band_below = band - band_above
    # One earlier draw: in the band; above the floor and not in it; below and not.
    miss_above = above - band_above
    miss_below = (1 - above) - band_below
    raised_hit = band_above / above if above else 0.0
    miss_all = (
        (miss_above + miss_below) ** 2 - miss_below**2
    ) * (1 - band) + miss_below**2 * (1 - raised_hit)
    return 1 - miss_all

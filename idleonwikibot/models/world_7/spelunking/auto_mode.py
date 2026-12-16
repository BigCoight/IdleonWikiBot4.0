"""How Spelunking's Auto button plays a delve."""

from __future__ import annotations

import math
from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models._core.units import Percent


class AutoElixirWhen(StrEnum):
    """What an elixir's Auto rule waits for."""

    #: Used as soon as one is held, every action while any remain.
    ALWAYS = "always"
    #: Used while its own effect is not running.
    INACTIVE = "inactive"
    #: Used once each time a flag is raised (:class:`AutoFlagSource`).
    FLAG = "flag"
    #: Used once the delve's stamina spent passes a share of the crew's.
    STAMINA = "stamina"
    #: Used on a flag, while its effect is off or has decayed below 1x.
    DECAYED = "decayed"


class AutoFlagSource(StrEnum):
    """What raises the flag an elixir rule waits on."""

    #: Every new depth.
    NEW_DEPTH = "new_depth"
    #: A new depth, by a chance taken once per floor cell of the last one.
    NEW_DEPTH_CHANCE = "new_depth_chance"
    #: A swing that fails its POW roll.
    FAILED_POW = "failed_pow"


class SpelunkingAutoElixir(Model):
    """One elixir's rule for when Auto uses it."""

    #: The elixir, from 1, as `SpelunkingElixir.position` numbers it.
    elixir: Count
    when: AutoElixirWhen
    #: What raises the flag, where the rule waits on one.
    source: AutoFlagSource | None = None
    #: The elixir whose effect must not be running, from 1.
    not_while: Count | None = None
    #: The share of the crew's max stamina the delve must have spent.
    fraction: Numeric | None = None
    #: The chance per floor cell, where the flag is raised by chance.
    chance: Numeric | None = None
    #: The floor cells the chance is taken over.
    cells: Count | None = None
    #: The boost the decaying effect starts at.
    decay_base: Numeric | None = None
    #: The percentage the decaying effect loses a depth, from the elixir's own row.
    decay_percent: Numeric | None = None

    class Meta:
        match_on = "elixir"
        hide = ("source",)

    def depths_to_decay(self) -> int | None:
        """Descents after use until the decaying boost is below 1x, where it decays.

        The boost is ``decay_base / (1 + decay_percent / 100) ** descents``.
        """
        if self.decay_base is None or self.decay_percent is None:
            return None
        base, rate = float(self.decay_base), Percent.to_factor(float(self.decay_percent))
        return math.floor(math.log(base) / math.log(rate)) + 1


class SpelunkingAutoMode(Model):
    """The game's rule (``facts.world_7.spelunking.spelunking_auto_mode``).

    Auto is on offer once :attr:`shop_upgrade` or one :attr:`gem_purchase` is
    owned and the tutorial's :attr:`tutorial_steps` are done. Each engine update,
    :attr:`update_ms` apart, lowers a counter by :meth:`step` of the tier; below
    :attr:`acts_below` it resets to 0 and acts. Using an elixir starts the
    counter at :attr:`after_elixir`, uncovering the hole at :attr:`after_hole`.
    """

    #: The Spelunking shop upgrade that adds the button.
    shop_upgrade: str
    #: The gem shop purchase that adds the button and one tier per purchase.
    gem_purchase: str
    #: How many of :attr:`gem_purchase` can be bought: the highest tier.
    max_tier: Count
    #: The tutorial step from which the button is offered.
    tutorial_steps: Count
    #: The account option that holds the descent until every object is broken.
    full_clear_option: Count
    #: Milliseconds between two engine updates.
    update_ms: Count
    #: What one update lowers the counter by at tier 0.
    step_base: Count
    #: Every this many tiers the step grows by one more.
    extra_step_every: Count
    #: The counter acts once it is below this.
    acts_below: Count
    #: The counter's value after an elixir is used.
    after_elixir: Count
    #: The counter's value after the hole to the next depth is uncovered.
    after_hole: Count
    #: Random grid cells tried for the best swing.
    spot_tries: Count
    #: Cells in a depth's grid.
    grid_cells: Count
    #: The `Spelunky` list holding each tool's reach.
    reach_list: Count
    #: The `Spelunky` list holding each tool's stamina cost.
    cost_list: Count
    elixirs: list[SpelunkingAutoElixir]

    class Meta:
        match_on = "shop_upgrade"

    def step(self, tier: int) -> int:
        """What one update lowers the counter by at this tier, from 0."""
        return self.step_base + tier + tier // self.extra_step_every

    def updates(self, tier: int, start: int = 0) -> int:
        """Updates from a counter at ``start`` to the next action."""
        return (start - self.acts_below) // self.step(tier) + 1

    def seconds(self, tier: int, start: int = 0) -> float:
        """Seconds from a counter at ``start`` to the next action."""
        return self.updates(tier, start) * self.update_ms / 1000

    def render(self) -> str:
        return ", ".join(f"tier {tier}: {self.seconds(tier):g} s" for tier in range(self.max_tier + 1))

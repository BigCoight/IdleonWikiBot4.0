"""How Spelunking's Auto button plays a delve, which the game keeps in code.

**When it can be used**, ``_customBlock_Spelunk("CanWeUseAUTO")``::

    (1 == Spelunk("ShopUpgBonus", 12, 0) || 1 <= GemItemsPurchased[43])
        && 15 <= OptionsListAccount[478]

**How fast it acts.** The cave's behaviour (``scripts.ActorEvents_713``) runs
this on every engine update, ``STEP_SIZE`` milliseconds apart::

    1 == autoOn && ... && (counter = Math.round(counter - (1 + (tier + Math.floor(tier / 4)))),
                           -35 > counter)

and, when it holds, resets the counter to 0 and acts once. Using an elixir sets
the counter to ``after_elixir`` instead, and uncovering the hole to the next
depth sets it to ``after_hole``. The tier counts clicks past the first, up to
the Super Auto Mode purchases (``tier < GemItemsPurchased[43]``).

**What one action is**, all inside that ``if``: the elixir slots are checked in
order and the first elixir whose rule holds is used; otherwise the tool swings
at the best of ``spot_tries`` random grid cells, the one with the most objects
within the tool's reach (``Spelunky[reach_list]``), and steps down to a
cheaper tool when that best spot holds fewer objects than the tool's stamina
cost (``Spelunky[cost_list]``); once the hole is found it descends, after every
object is broken when ``OptionsListAccount[full_clear_option]`` is on.

The elixirs' rules are read by :mod:`core.extract.spelunking_auto_elixirs`.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.auto_mode import SpelunkingAutoMode
from idleonwikibot.models._core.base import Model


class Elixir(Model):
    """One of ``SpelunkingAutoModeRecord.elixirs``."""

    elixir: int
    when: str
    effect: int | None = None
    source: str | None = None
    fraction: float | None = None
    decay_base: int | None = None
    decay_quantity: int | None = None
    chance: float | None = None
    cells: int | None = None
    not_while_effect: int | None = None


class SpelunkingAutoModeRecord(Model):
    """The ``spelunking_auto_mode`` record."""

    shop_upgrade: int
    gem_item: int
    tutorial_option: int
    tutorial_steps: int
    full_clear_option: int
    update_ms: int
    step_base: int
    extra_step_every: int
    acts_below: int
    after_elixir: int
    after_hole: int
    spot_tries: int
    grid_cells: int
    reach_list: int
    cost_list: int
    elixirs: list[Elixir]


SPELUNKING_AUTO_MODE = Fact(
    name="spelunking_auto_mode",
    at=WHOLE_FILE,
    about="when Spelunking's Auto button acts, how fast by tier, and which elixirs it uses when",
    read=SpelunkingAutoMode(),
    gives=SpelunkingAutoModeRecord,
)

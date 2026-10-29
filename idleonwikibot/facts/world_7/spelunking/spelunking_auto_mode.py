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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.spelunking_auto_elixirs import elixir_rules
from idleonwikibot.facts.shapes.anchors import Name, Screen
from idleonwikibot.facts.shapes.composite import Within
from idleonwikibot.facts.shapes.holes import Code, Int, Ordinal
from idleonwikibot.facts.shapes.inside import Every, Handed
from idleonwikibot.facts.shapes.join import InBranch, Join, Read
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.models._core.base import Model
from idleonwikibot.models.world_7.spelunking.auto_mode import (
    AutoElixirWhen,
    AutoFlagSource,
)
from idleonwikibot.repos._core.places import Place


class Elixir(Model):
    """One of ``SpelunkingAutoModeRecord.elixirs``."""

    elixir: int
    when: AutoElixirWhen
    effect: int | None = None
    source: AutoFlagSource | None = None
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


#: The cave's behaviour: the delve, its Auto button and its elixirs.
CAVE = "scripts.ActorEvents_713"
#: The Auto counter, a slot of the cave's list.
COUNTER = "this._GenINFO[$slot]"
#: The counter's step and test, and the action the body runs when it holds.
TICK = (
    f"if ($$$ && ({COUNTER} = round({COUNTER} - ($step_base + $tier + floor($tier / $extra_step_every))), "
    f"$acts_below > {COUNTER})) {{{{ $$${{body}} }}}} else {{{{ $$$ }}}}"
)
CAVE_RULES = Pieces(
    (
        TICK.format(body="search"),
        TICK.format(body="elixirs"),
        # The button's tiers, capped by a gem purchase.
        "GemItemsPurchased[$gem_cap] > $tier",
        # What the counter is set to after an elixir, and after the hole is uncovered.
        f'this._TRIGGEREDtext = "b" + $_; $$$; {COUNTER} = $after_elixir',
        f'$_ = addImgInst("CaveRockExit" + $_ + ".png"), $$$, $_ == 1 && ({COUNTER} = $after_hole)',
        # The tool lists the swing compares the spot's objects with.
        Same("CustomLists.h.Spelunky[$reach_list][$_] >= $_"),
        Same("CustomLists.h.Spelunky[$cost_list][$_] > $_"),
    ),
    {
        "step_base": Int(), "extra_step_every": Int(), "acts_below": Int(),
        "after_elixir": Int(), "after_hole": Int(),
        # The spots tried, each a random cell of the grid.
        "search": Every(
            "random.randomInt(0, $grid_cells)", {"spot_tries": Int(), "grid_cells": Ordinal()},
            tests=(("$spot_tries > i", {"spot_tries": Int()}),), one=True,
        ),
        "reach_list": Int(), "cost_list": Int(),
        "elixirs": Handed(elixir_rules, CAVE),
        "slot": Int(), "tier": Code(), "gem_cap": Int(),
    },
    anchor=Screen(named=CAVE),
    checks=("slot", "tier"),
    spread=("search",),
)


def _record(parts: dict[str, Json]) -> Record:
    """The parts as one, the button's tiers capped by the gem purchase that unlocks it.

    Raises:
        FactNotFound: If another gem purchase caps them.
    """
    cave = dict(table(parts, "cave"))
    if cave.pop("gem_cap") != table(parts, "unlock")["gem_item"]:
        raise FactNotFound("the Auto button's tiers are capped by another gem purchase than unlocks it")
    return {**table(parts, "unlock"), **table(parts, "full_clear"), **table(parts, "step"), **cave}


SPELUNKING_AUTO_MODE = Fact(
    name="spelunking_auto_mode",
    at=WHOLE_FILE,
    about="when Spelunking's Auto button acts, how fast by tier, and which elixirs it uses when",
    read=Join(
        {
            "unlock": InBranch("Spelunk", "CanWeUseAUTO", Read(Within(
                "(Spelunk(\"ShopUpgBonus\", $shop_upgrade, 0) == 1 || GemItemsPurchased[$gem_item] >= 1)"
                " && OptionsListAccount[$tutorial_option] >= $tutorial_steps",
                {"shop_upgrade": Int(), "gem_item": Int(), "tutorial_option": Int(), "tutorial_steps": Int()},
            )), returned=True),
            "full_clear": InBranch("Spelunk", "AutoFullClearNECESSARY", Read(Within(
                "OptionsListAccount[$full_clear_option] == 1", {"full_clear_option": Int()},
            )), returned=True),
            "step": Pieces((Same("$_.STEP_SIZE = $update_ms"),), {"update_ms": Int()}, anchor=Name("STEP_SIZE")),
            "cave": CAVE_RULES,
        },
        record=_record,
    ),
    gives=SpelunkingAutoModeRecord,
    place=Place("Spelunking"),
)

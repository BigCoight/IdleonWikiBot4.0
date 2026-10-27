"""What the game's code decides about a monster that its tables do not say.

Five rules, each read where the engine applies it:

**Damage** (``MonsterDamage``). A monster with attack ``A`` hitting a player
with defence ``D`` deals::

    (A - defence_times * D ** defence_power) / max(1 + D / max(A, 1) * D ** scale_power / scale_divide, 1)

and nothing at all below ``zero_below``; the rest is rounded up.

**Crystals** (``MonsterKill``). A crystal spawned on map ``M`` is
``"Crystal" + ⌊M / per_world⌋``, and its definition is rewritten from the monster
that spawned it::

    coins = coins * 100;  HP = 15 * HP;  EXP = 30 * CrystalEmbiggener * EXP
    Defence = 2.5 * Defence;  Damages[0] = 2.5 * Damages[0]

**Monsters scaled to the player** (item triggers). A few event monsters are
spawned from an item with their HP and EXP set from the player's level ``Lv``::

    MonsterHPTotal = ⌊Lv ** hp_power⌋;  ExpGiven = ⌊exp_times * Lv ** exp_power⌋

**Ninja hats** (``performETCaction``). With Jade Emporium upgrade
``emporium_bonus`` bought, each hat ``e`` found in the Ninja Castle
(``owned_prefix + e`` in ``Ninja[owned_slot]``) is spliced second from the end
of the drop list of the monster ``RANDOlist[monster_list][e]``::

    item = item_prefix + (first + e);  chance = base * ratio ** e  (or an override);  quantity 1

**Drops handed over by code** (``MonsterKill`` and a map's actor): a monster
that drops an item only while the player holds none, and an NPC fight that
hands over cards.

Each rule is found from a name or string its code holds and read by patterns
on the canonical tree.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.enemy_rules import MonsterRules
from idleonwikibot.models.enemies.enemy_rules import EnemyRules

ENEMY_RULES = Fact(
    name="enemy_rules",
    at=WHOLE_FILE,
    about="the damage a monster deals, crystal and player-scaled monster stats, the ninja-hat drops, and drops handed over by code",
    read=MonsterRules(),
    gives=EnemyRules,
)

"""What a monster drops for the three Master Classes, as ``MonsterKill`` and the class blocks decide.

Each class rolls once per kill, and only on a monster whose first drop is its
coins (``MonsterDrops[mob][0][0] == "COIN"``) and whose id holds none of the
class's ``excluded`` fragments, off map ``excluded_map``::

    Death Bringer   GrimoireWraith:    chance > random  ->  1..most x "Bone" + GrimoireBoneType(coins),
                                                            GrimoireBoneQTYbase(coins) each
    Wind Walker     CompassTempest:    chance > random  ->  1..most x "Dust" + CompassDustType(coins)
    Arcane Cultist  TesseractArcanist: chance > random  ->  1..most x "Tach" + ArcaneTachyonType(coins),
                                                            ArcaneTachyonQTYbase(coins) each

A type rule is the kind whose ``listed`` coin amounts hold the coins, else the
first of ``ranges`` the coins reach (``min(⌊coins / per⌋ % modulo, most)``),
else ``otherwise``. A quantity rule is the first step whose ``type_from`` the
type reaches: a ``listed`` amount, else
``max(least, (max(1, coins - after) / divide) ** power)``.

The Wind Walker's dust rules are `tempest_drops`'. Outside its roll, and with
no exclusion, a Wind Walker's kill also drops Novadust (``novadust_item``) and
a medallion (``medallion_item``) from a monster ``RANDOlist[medallion_list]``
names.

The rules and the rolls are read on the canonical tree: a roll is the ``if``
testing its class's switch, down through the ``if``s it holds to the loop that
drops.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.one.class_drop import ClassDropRolls
from idleonwikibot.models.talents.classes.class_drops import ClassDrops

CLASS_DROPS = Fact(
    name="class_drops",
    at=WHOLE_FILE,
    about="the Death Bringer, Wind Walker and Arcane Cultist kill drops: who gives them, which, and how many",
    read=ClassDropRolls(),
    gives=ClassDrops,
)

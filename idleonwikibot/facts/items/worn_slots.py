"""Which equipment slots ``TotalStats`` sums for a stat, read from its loop over ``EquipmentOrder``::

    for (s = 0; 2 > s; ) for (DRI = s++, r = 0, _ = round((1 - DRI) * 8 + 8); _ > r; )
        if (o = r++, DRI2 = o, !(Gallery("GalleryBonusSystemON", 0, 0) == 1 && DRI == 0 && DRI2 == 10 || ...
            || Dungon() != -1 && (Dungon() == -1 || ("" + EquipmentOrder[DRI][o]).indexOf("Dung") == -1) || ...))

``Weapon_Power`` reads only row 0 (``DT2 = "NOstats", DRI == 0``), an item counting when its name holds none of
``CustomLists.PowerSuffixes`` (``u + 1 == PowerSuffixes.length && DT == "Weapon"``).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.join import InBlock
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models.items.worn_slots import WornSlots
from idleonwikibot.repos._core.places import Place

WORN_SLOTS = Fact(
    name="worn_slots",
    at=WHOLE_FILE,
    about="which equipment slots TotalStats sums for a stat, which a system turns off, and Weapon Power's own rule",
    read=InBlock(
        "TotalStats",
        Pieces(
            pieces=(
                "round((1 - $_.TotalStatsDRI) * $per_row + $first_row)",
                Each("Gallery($switch, 0, 0) == 1 && $_.TotalStatsDRI == $row && $_.TotalStatsDRI2 == $slot",
                     into="gated", least=0),
                'Dungon() != -1 && (Dungon() == -1 || ("" + EquipmentOrder[$_][$_]).indexOf($dungeon) == -1)',
                "$_ + 1 == CustomLists.h.PowerSuffixes.length && $_.TotalStatsDT == $weapon && ($_.TotalStatsDT2 = $_)",
                '$_.TotalStatsDT2 = "NOstats", $_.TotalStatsDRI == $power_row',
            ),
            holes={"per_row": Int(), "first_row": Int(), "switch": Text(), "row": Int(), "slot": Int(),
                   "dungeon": Text(), "weapon": Text(), "power_row": Int()},
        ),
    ),
    gives=WornSlots,
    place=Place("Items"),
)

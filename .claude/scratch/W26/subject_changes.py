"""W26's changes to subject modules: a quantity is written before its item
(`1x Crimson String`, decision 3), as replacements that each must occur
exactly once in the live text.

    apply(module, text) -> the changed text

Run alone, it reads each live module and writes its draft beside this file
(Module_<name>_sandbox.lua) and the live text it was built on
(live_Module_<name>.lua).
"""

import sys
from pathlib import Path

HERE = Path(__file__).parent

CHANGES = {
    "Anvil": [
        (
            "costs[#costs + 1] = '{{ItemDisplay|' .. cost.item .. '}} ' .. T.amount(cost.quantity)",
            "costs[#costs + 1] = T.amount(cost.quantity) .. 'x {{ItemDisplay|' .. cost.item .. '}}'",
        ),
    ],
    "Events": [
        (
            "    return label .. ' ' .. T.amount(quantity) .. 'x'",
            "    return T.amount(quantity) .. 'x ' .. label",
        ),
        (
            "prizes[#prizes + 1] = '{{Icons|Ribbon Rank ' .. rank .. '|text=Ribbon Rank ' .. rank .. '}} 1x'",
            "prizes[#prizes + 1] = '1x {{Icons|Ribbon Rank ' .. rank .. '|text=Ribbon Rank ' .. rank .. '}}'",
        ),
        (
            "prizes[#prizes + 1] = item(given.name) .. ' ' .. T.amount(given.quantity) .. 'x'",
            "prizes[#prizes + 1] = T.amount(given.quantity) .. 'x ' .. item(given.name)",
        ),
    ],
    "Dungeon": [
        (
            "lines[#lines + 1] = '* ' .. part.item .. ' x' .. T.amount(part.count) end",
            "lines[#lines + 1] = '* ' .. T.amount(part.count) .. 'x ' .. part.item end",
        ),
        (
            "cells = { item = '{{ItemDisplay|' .. part.item .. '}} ' .. T.amount(part.count) .. 'x' } }",
            "cells = { item = T.amount(part.count) .. 'x {{ItemDisplay|' .. part.item .. '}}' } }",
        ),
    ],
    "Colosseum": [
        (
            "    return shown .. ' x ' .. T.amount(count)",
            "    return T.amount(count) .. 'x ' .. shown",
        ),
        (
            "enemy1 = '[[File:' .. one.name .. '_Colosseum.png]] x ' .. T.amount(total) } }",
            "enemy1 = T.amount(total) .. 'x [[File:' .. one.name .. '_Colosseum.png]]' } }",
        ),
    ],
    "Laboratory": [
        (
            """    return '{{ItemDisplay|' .. one.item .. '}} x' .. T.amount(one.itemAmount) ..
        '<br>' .. meal(one.meal) .. ' x' .. T.amount(one.mealAmount) ..
        '<br>' .. spice(one.spice, one.spiceTerritory) .. ' x' .. T.amount(one.spiceAmount)""",
            """    return T.amount(one.itemAmount) .. 'x {{ItemDisplay|' .. one.item .. '}}' ..
        '<br>' .. T.amount(one.mealAmount) .. 'x ' .. meal(one.meal) ..
        '<br>' .. T.amount(one.spiceAmount) .. 'x ' .. spice(one.spice, one.spiceTerritory)""",
        ),
        # The picture is drawn by {{Icons}}, which measures as text: the card's
        # name is the jewel's name, not its picture.
        (
            """        columns = { { id = 'picture', head = 'Image' }, { id = 'name', head = "style='width: 20%;' |Name" },""",
            """        columns = { { id = 'picture', head = 'Image', role = 'image' }, { id = 'name', head = "style='width: 20%;' |Name" },""",
        ),
        (
            """        columns = { { id = 'picture', head = 'Image' }, { id = 'name', head = "style='width: 17%;' | Name" },""",
            """        columns = { { id = 'picture', head = 'Image', role = 'image' }, { id = 'name', head = "style='width: 17%;' | Name" },""",
        ),
    ],
    # A price in a resource is a quantity too (the maintainer, 2026-10-03).
    "Breeding": [
        (
            "local costs = '[[File:PetDeadCell.png|32px|link=]] Dead DNA: ' .. T.amount(one.dna)",
            "local costs = T.amount(one.dna) .. 'x [[File:PetDeadCell.png|32px|link=]] Dead DNA'",
        ),
        (
            "if one.meal then costs = costs .. '<br/>' .. meal(one.meal) .. ': ' .. T.amount(one.mealCost) end",
            "if one.meal then costs = costs .. '<br/>' .. T.amount(one.mealCost) .. 'x ' .. meal(one.meal) end",
        ),
    ],
    "Skilling": [
        (
            "ore = '{{ItemDisplay|' .. one.ore .. '}} x' .. T.amount(one.ores),",
            "ore = T.amount(one.ores) .. 'x {{ItemDisplay|' .. one.ore .. '}}',",
        ),
    ],
}


# W26 decision 9: tables the maintainer asked to see as cards, and default
# titles for tables Module:GameTable/titles.json cannot key (no name, or a
# name shared by several tables).
CHANGES.setdefault("Events", []).extend([
    (
        """        out[#out + 1] = T.draw(frame, {
            columns = { { id = 'opened', head = 'Opened' }, { id = 'chance', head = 'Chance on that one' } },""",
        """        out[#out + 1] = T.draw(frame, { caption = 'Rare Drop Chance by Box Opened',
            columns = { { id = 'opened', head = 'Opened' }, { id = 'chance', head = 'Chance on that one' } },""",
    ),
    (
        """            caption = frame.args.caption,
            columns = { { id = 'monster', head = 'Spawns' }, { id = 'chance', head = 'Chance' } },""",
        """            caption = frame.args.caption or 'Spawned Monsters',
            columns = { { id = 'monster', head = 'Spawns' }, { id = 'chance', head = 'Chance' } },""",
    ),
    (
        """            caption = frame.args.caption,
            columns = { { id = 'count', head = 'Monsters' }, { id = 'chance', head = 'Chance' } },""",
        """            caption = frame.args.caption or 'Monsters Spawned',
            columns = { { id = 'count', head = 'Monsters' }, { id = 'chance', head = 'Chance' } },""",
    ),
    (
        """            class = frame.args.class or 'wikitable',
            caption = frame.args.caption,
        """,
        """            class = frame.args.class or 'wikitable',
            caption = frame.args.caption or 'Box Drops',
        """,
    ),
    (
        """        caption = frame.args.caption,
        columns = { { id = 'item', head = 'Outcome' }, { id = 'chance', head = 'Chance' },""",
        """        caption = frame.args.caption or 'Outcomes',
        columns = { { id = 'item', head = 'Outcome' }, { id = 'chance', head = 'Chance' },""",
    ),
])
CHANGES["Alchemy"] = [
    (
        "    return T.draw(frame, { name = 'vialLevels', notes = reader(), caption = frame.args.caption,",
        "    return T.draw(frame, { name = 'vialLevels', notes = reader(), caption = frame.args.caption, form = 'upgrade',",
    ),
    (
        r"    return '==Quick Look==\n' .. T.draw(frame, { form = 'table',",
        r"    return '==Quick Look==\n' .. T.draw(frame, { form = 'table', caption = frame.args.caption or 'Quick Look',",
    ),
]
CHANGES.setdefault("Colosseum", []).append((
    "    return T.draw(frame, { name = 'enemies', notes = notes, form = 'table', caption = caption,",
    "    return T.draw(frame, { name = 'enemies', notes = notes, form = 'upgrade', caption = caption,",
))
CHANGES["Construction"] = [
    (
        """    return T.draw(frame, { style = 'text-align:center;', head = false, columns = columns, rows = rows })
end

function p.tinyFlags(frame)""",
        """    return T.draw(frame, { style = 'text-align:center;', head = false, caption = frame.args.caption or 'Flags',
        columns = columns, rows = rows })
end

function p.tinyFlags(frame)""",
    ),
    (
        """    return T.draw(frame, { style = 'text-align:center;', head = false, columns = columns, rows = rows })
end
""",
        """    return T.draw(frame, { style = 'text-align:center;', head = false, caption = frame.args.caption or 'Tiny Flags',
        columns = columns, rows = rows })
end
""",
    ),
    (
        "    return T.draw(frame, { name = 'salts', form = 'table', class = 'wikitable sortable mw-collapsible', style = 'clear:left; width:100%;',",
        "    return T.draw(frame, { name = 'salts', form = 'upgrade', class = 'wikitable sortable mw-collapsible', style = 'clear:left; width:100%;',",
    ),
]
CHANGES["Dungeons"] = [
    (
        "    return T.draw(frame, { name = group, notes = reader(), form = 'table', rows = rows, columns = columns })",
        "    return T.draw(frame, { name = group, notes = reader(), form = 'upgrade', rows = rows, columns = columns })",
    ),
]
CHANGES["Obols"] = [
    (
        "    return T.draw(frame, { rows = rows, columns = { { id = 'tier', head = 'Tier' },",
        "    return T.draw(frame, { caption = frame.args.caption or 'Obol Fragmenting', rows = rows, columns = { { id = 'tier', head = 'Tier' },",
    ),
]
CHANGES["Caverns"] = [
    (
        "    return drawn(frame, classOf(frame), frame.args.caption, { 'Name', 'Bonus', 'Max Level' }, rows)",
        "    return drawn(frame, classOf(frame), frame.args.caption or 'Hole Majik', { 'Name', 'Bonus', 'Max Level' }, rows)",
    ),
    (
        """    return drawn(frame, classOf(frame), frame.args.caption,
        { 'Level', 'Image', 'Bonus', 'Multi Stat', 'Cost' }, rows)""",
        """    return drawn(frame, classOf(frame), frame.args.caption or 'Measurements',
        { 'Level', 'Image', 'Bonus', 'Multi Stat', 'Cost' }, rows)""",
    ),
]


def apply(module: str, text: str) -> str:
    for old, new in CHANGES[module]:
        count = text.count(old)
        if count != 1:
            raise SystemExit(f"Module:{module}: expected one occurrence, found {count}:\n{old}")
        text = text.replace(old, new, 1)
    return text


if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[2]))
    from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

    w = Wiki(DEFAULT_API)
    for name in CHANGES:
        live = w.read(f"Module:{name}")
        (HERE / f"live_Module_{name}.lua").write_text(live, encoding="utf-8", newline="\n")
        (HERE / f"Module_{name}_sandbox.lua").write_text(apply(name, live), encoding="utf-8", newline="\n")
        print(name, "draft written")

"""W28's second kind: the upgrade tables outside W24's change, drafted on their live modules.

`drafts.py --kind 2` builds these replacements on the newest live copy of each
page (`fetch_live.py`), each matched exactly once; `render_drafts.py --kind 2`
renders `PAGES` with them. Nothing here is sent to the wiki.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import (
    atom_collider,
    bubba,
    grimoire,
    orion,
    poppy,
    salt_lick,
    summoning,
    tesseract,
)

# --- Module:GameTable: a unit after each cost --------------------------------

GT_DOC_OLD = """---   note     a line under the costs ('Before discounts')
function p.costs(spec)
"""
GT_DOC_NEW = """---   note     a line under the costs ('Before discounts')
---   unit     what a cost is counted in, after each figure: 'x Femur' writes
---            1.38 Kx Femur, a quantity before its item
function p.costs(spec)
"""
GT_UNIT_OLD = """            ' data-cost-format="' .. (spec.format or 'game') .. '"></span></span>'
    end
    local lines = { line('Next Level', 'next'), line('Spent', 'spent') }"""
GT_UNIT_NEW = """            ' data-cost-format="' .. (spec.format or 'game') .. '"></span>' .. (spec.unit or '') .. '</span>'
    end
    local lines = { line('Next Level', 'next'), line('Spent', 'spent') }"""

# --- Module:Grimoire ---------------------------------------------------------

GR_OLD = """        rows[#rows + 1] = { key = one.name, cells = {
            -- The game marks a name with (#) where its screen shows a count.
"""
GR_NEW = """        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {
            -- The game marks a name with (#) where its screen shows a count.
"""
GR_BONE_OLD = """            bone = '{{Icons|' .. one.cost.id:lower() .. '|text=' .. one.cost.name .. '}}',
"""
GR_BONE_NEW = """            -- Typed a level, the bones it costs: the bot's formula, before discounts.
            bone = one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel,
                unit = 'x ' .. one.cost.name, note = 'Before discounts.',
                today = '{{Icons|' .. one.cost.id:lower() .. '|text=' .. one.cost.name .. '}}' })
                or '{{Icons|' .. one.cost.id:lower() .. '|text=' .. one.cost.name .. '}}',
"""

# --- Module:Tesseract --------------------------------------------------------

TE_OLD = """            tachyon = '[[File:' .. one.cost.name .. '.png|32px|link=]] ' .. one.cost.name,
"""
TE_NEW = """            -- Typed a level, the tachyons it costs: the bot's formula, before discounts.
            tachyon = one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel,
                unit = 'x ' .. one.cost.name, note = 'Before discounts.',
                today = '[[File:' .. one.cost.name .. '.png|32px|link=]] ' .. one.cost.name })
                or '[[File:' .. one.cost.name .. '.png|32px|link=]] ' .. one.cost.name,
"""

# --- Module:Summoning ---------------------------------------------------------

SU_OLD = """            rows[#rows + 1] = { key = one.name, cells = {
                image = '[[File:Summoning_Upgrade_' .. shown.letter .. ' ' .. count .. '.png|link=]]',"""
SU_NEW = """            rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {
                image = '[[File:Summoning_Upgrade_' .. shown.letter .. ' ' .. count .. '.png|link=]]',"""
SU_COST_OLD = '''                cost = "\'\'\'Base Cost:\'\'\' " .. T.amount(one.cost) .. (one.maxLevel == 1 and '' or
                    ("<br>\'\'\'Increment:\'\'\' " .. string.format('%.10g', one.costExponent) .. 'x')),'''
SU_COST_NEW = '''                cost = costs(one, "\'\'\'Base Cost:\'\'\' " .. T.amount(one.cost) .. (one.maxLevel == 1 and '' or
                    ("<br>\'\'\'Increment:\'\'\' " .. string.format('%.10g', one.costExponent) .. 'x'))),'''
SU_FN_AT = """function p.upgrades(frame)"""
SU_FN = """-- Typed a level, the essence it costs: the bot's formula, before discounts.
local function costs(one, today)
    if not one.costFormula then return today end
    return T.costs({ formula = one.costFormula, max = one.maxLevel, today = today, note = 'Before discounts.' })
end

function p.upgrades(frame)"""

# --- Module:Orion, Module:Poppy, Module:Bubba: costs under the effect ----------

OR_OLD = """            unlock = T.amount(one.unlock),
            effect = T.text(one.text, fill),
        } }"""
OR_NEW = """            unlock = T.amount(one.unlock),
            -- Typed a level, its cost follows: the bot's formula, before discounts.
            effect = T.text(one.text, fill) .. (one.costFormula and
                T.costs({ formula = one.costFormula, note = 'Before discounts.' }) or ''),
        } }"""
PO_OLD = """            image = '[[File:' .. picture .. at .. '.png|link=]]',
            name = one.name,
            effect = T.text(one.text, fill),
        } }"""
PO_NEW = """            image = '[[File:' .. picture .. at .. '.png|link=]]',
            name = one.name,
            -- Typed a level, its cost follows: the bot's formula, before discounts.
            effect = T.text(one.text, fill) .. (one.costFormula and
                T.costs({ formula = one.costFormula, note = 'Before discounts.' }) or ''),
        } }"""
BU_OLD = """        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:BubbaUpgrade' .. (one.index + 1) .. '.png|link=]]',
            name = one.name,
            -- { is the bonus, } the bonus as a multiplier.
            effect = T.text(withoutTimers(one.text), { ['{'] = per,
                ['}'] = '(1 + ' .. T.perLevel(one.bonus / 100) .. ')', ['$'] = dollar(one, per) }),
        } }"""
BU_NEW = """        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {
            image = '[[File:BubbaUpgrade' .. (one.index + 1) .. '.png|link=]]',
            name = one.name,
            -- { is the bonus, } the bonus as a multiplier; typed a level, its cost
            -- follows: the bot's formula, before discounts.
            effect = T.text(withoutTimers(one.text), { ['{'] = per,
                ['}'] = '(1 + ' .. T.perLevel(one.bonus / 100) .. ')', ['$'] = dollar(one, per) }) ..
                (one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel,
                    note = 'Before discounts.' }) or ''),
        } }"""

# --- Module:AtomCollider, Module:SaltLick: the total cost cell gains the lines --

AT_OLD = """        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:' .. (note.file or (one.name .. '.png')) .. '|link=]]',
            name = one.name,
            effect = text(one) .. after,
            cost = '{{Icons|Atoms}} ' .. T.amount(one.totalCost),
        } }"""
AT_NEW = """        rows[#rows + 1] = { key = one.name, maxLevel = data.maxLevel, cells = {
            image = '[[File:' .. (note.file or (one.name .. '.png')) .. '|link=]]',
            name = one.name,
            effect = text(one) .. after,
            -- Typed a level, the atoms it costs: the bot's formula, before reductions.
            cost = one.costFormula and T.costs({ formula = one.costFormula, max = data.maxLevel,
                unit = 'x Atoms', note = 'Before reductions.',
                today = '{{Icons|Atoms}} ' .. T.amount(one.totalCost) })
                or '{{Icons|Atoms}} ' .. T.amount(one.totalCost),
        } }"""
SL_OLD = """        rows[#rows + 1] = { key = at, cells = {
            text = T.text(one.text, { ['{'] = T.perLevel(one.perLevel) }),
            material = '{{ItemDisplay|' .. one.material .. '}}',
            cost = T.amount(one.totalCost),"""
SL_NEW = """        rows[#rows + 1] = { key = at, maxLevel = one.maxLevel, cells = {
            text = T.text(one.text, { ['{'] = T.perLevel(one.perLevel) }),
            material = '{{ItemDisplay|' .. one.material .. '}}',
            -- Typed a level, the salt it costs: the bot's formula.
            cost = one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel,
                unit = 'x ' .. one.material, today = T.amount(one.totalCost) }) or T.amount(one.totalCost),"""

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {
    "Module:AtomCollider": [(AT_OLD, AT_NEW)],
    "Module:SaltLick": [(SL_OLD, SL_NEW)],
    "Module:GameTable": [(GT_DOC_OLD, GT_DOC_NEW), (GT_UNIT_OLD, GT_UNIT_NEW)],
    "Module:Grimoire": [(GR_OLD, GR_NEW), (GR_BONE_OLD, GR_BONE_NEW)],
    "Module:Tesseract": [(TE_OLD, TE_NEW)],
    "Module:Summoning": [(SU_OLD, SU_NEW), (SU_COST_OLD, SU_COST_NEW), (SU_FN_AT, SU_FN)],
    "Module:Orion": [(OR_OLD, OR_NEW)],
    "Module:Poppy": [(PO_OLD, PO_NEW)],
    "Module:Bubba": [(BU_OLD, BU_NEW)],
}

#: Article -> (module drafted for it, its data builder).
PAGES = {
    "Death Bringer": ("Module:Grimoire", grimoire.grimoire_data),
    "Arcane Cultist": ("Module:Tesseract", tesseract.tesseract_data),
    "Summoning": ("Module:Summoning", summoning.summoning_data),
    "Orion the Great Horned Owl's Feather Enterprise": ("Module:Orion", orion.orion_data),
    "Poppy the Kangaroo Mouse's Fish Pond": ("Module:Poppy", poppy.poppy_data),
    "Bubba the Chonky Seal's Arctic Market of Meats": ("Module:Bubba", bubba.bubba_data),
    "Atom Collider": ("Module:AtomCollider", atom_collider.atom_collider_data),
    "Salt Lick": ("Module:SaltLick", salt_lick.salt_lick_data),
}

#: The sandbox pass and the publish: the pages a later go writes, and what changes.
MODULES = [
    ("Module:GameTable", "costs takes a unit, written after each figure (1.38 Kx Femur)."),
    ("Module:Grimoire", "Each upgrade's cost lines in bones, in the Bone Type cell; each box capped at the max level."),
    ("Module:Tesseract", "Each upgrade's cost lines in tachyons, in the Tachyon Type cell."),
    ("Module:Summoning", "Each upgrade's cost lines in essence, in the cost cell; each box capped at the max level."),
    ("Module:Orion", "Each upgrade's cost lines under its bonus."),
    ("Module:Poppy", "Each pond and Tar Pit upgrade's cost lines under its effect."),
    ("Module:Bubba", "Each upgrade's cost lines under its effect; each box capped at the max level."),
    ("Module:AtomCollider", "Each atom's cost lines in the cost cell; each box capped at the cap."),
    ("Module:SaltLick", "Each upgrade's cost lines in its salt, in the Total Cost cell; each box capped."),
]
#: Data page -> (subject module, builder, the row lists W28 adds to, fields new to them,
#: fields whose value changes on purpose).
DataEntry = tuple[str, str, "str | tuple[str, ...]", set[str], set[str]]
DATA: dict[str, DataEntry] = {
    "Module:Grimoire/data.json": ("grimoire", "grimoire_data", "upgrades", {"costFormula"}, set()),
    "Module:Tesseract/data.json": ("tesseract", "tesseract_data", "upgrades", {"costFormula"}, set()),
    "Module:Summoning/data.json": ("summoning", "summoning_data", "upgrades", {"costFormula"}, set()),
    "Module:Orion/data.json": ("orion", "orion_data", "upgrades", {"costFormula"}, set()),
    "Module:Poppy/data.json": ("poppy", "poppy_data", ("upgrades", "tarUpgrades"), {"costFormula"}, set()),
    "Module:Bubba/data.json": ("bubba", "bubba_data", "upgrades", {"costFormula", "maxLevel"}, set()),
    "Module:AtomCollider/data.json": ("atom_collider", "atom_collider_data", "atoms", {"costFormula"}, {"totalCost"}),
    "Module:SaltLick/data.json": ("salt_lick", "salt_lick_data", "upgrades", {"costFormula"}, set()),
}

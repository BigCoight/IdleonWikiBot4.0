"""W28's second kind: the upgrade tables outside W24's change, drafted on their live modules.

`drafts.py --kind 2` builds these replacements on the newest live copy of each
page (`fetch_live.py`), each matched exactly once; `render_drafts.py --kind 2`
renders `PAGES` with them. Nothing here is sent to the wiki.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import grimoire, tesseract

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

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {
    "Module:GameTable": [(GT_DOC_OLD, GT_DOC_NEW), (GT_UNIT_OLD, GT_UNIT_NEW)],
    "Module:Grimoire": [(GR_OLD, GR_NEW), (GR_BONE_OLD, GR_BONE_NEW)],
    "Module:Tesseract": [(TE_OLD, TE_NEW)],
}

#: Article -> (module drafted for it, its data builder).
PAGES = {
    "Death Bringer": ("Module:Grimoire", grimoire.grimoire_data),
    "Arcane Cultist": ("Module:Tesseract", tesseract.tesseract_data),
}

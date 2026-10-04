"""W28's fifth kind: Sneaking's Ninja Knowledge and Breeding's upgrades priced per level.

`drafts.py --kind 5`, `render_drafts.py --kind 5` and `publish_kind.py 5 ...`
read this. Nothing here is sent to the wiki.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import breeding, sneaking

SN_OLD = """            cost = "'''Base Cost:''' " .. T.amount(one.costBase) .. "<br>'''Increment:''' " ..
                string.format('%.10g', one.costExponent) .. 'x',"""
SN_NEW = """            -- Typed a level, the jade it costs: the bot's formula, before discounts.
            cost = (function(today)
                if not one.costFormula then return today end
                return T.costs({ formula = one.costFormula, unit = 'x Jade Coin', today = today,
                    note = 'Before discounts.' })
            end)("'''Base Cost:''' " .. T.amount(one.costBase) .. "<br>'''Increment:''' " ..
                string.format('%.10g', one.costExponent) .. 'x'),"""

BR_OLD = """        local costs = T.amount(one.dna) .. 'x [[File:PetDeadCell.png|32px|link=]] Dead DNA'
        if one.meal then costs = costs .. '<br/>' .. T.amount(one.mealCost) .. 'x ' .. meal(one.meal) end"""
BR_NEW = """        local costs = T.amount(one.dna) .. 'x [[File:PetDeadCell.png|32px|link=]] Dead DNA'
        if one.meal then costs = costs .. '<br/>' .. T.amount(one.mealCost) .. 'x ' .. meal(one.meal) end
        -- Typed a level, each currency's cost from it: the bot's formulas.
        if one.dnaCostFormula then
            local priced = T.costs({ formula = one.dnaCostFormula, max = one.max, unit = 'x Dead DNA', today = costs })
            if one.meal and one.mealCostFormula then
                priced = priced .. T.costs({ formula = one.mealCostFormula, max = one.max, unit = 'x ' .. one.meal })
            end
            costs = priced
        end"""
BR_ROW_OLD = """        rows[#rows + 1] = { key = one.name, cells = {
            level = T.amount(one.unlock),"""
BR_ROW_NEW = """        rows[#rows + 1] = { key = one.name, maxLevel = one.max, cells = {
            level = T.amount(one.unlock),"""

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {
    "Module:Sneaking": [(SN_OLD, SN_NEW)],
    "Module:Breeding": [(BR_OLD, BR_NEW), (BR_ROW_OLD, BR_ROW_NEW)],
}

PAGES = {
    "Sneaking": ("Module:Sneaking", sneaking.sneaking_data),
    "Breeding": ("Module:Breeding", breeding.breeding_data),
}

MODULES = [
    ("Module:Sneaking", "Each Ninja Knowledge upgrade's cost lines in Jade Coin, in its cost cell."),
    ("Module:Breeding", "Each upgrade's cost lines in Dead DNA and its meal, in its cost cell; its box capped."),
]
DataEntry = tuple[str, ...] | tuple[object, ...]
DATA: dict[str, DataEntry] = {
    "Module:Sneaking/data.json": ("sneaking", "sneaking_data", "upgrades", {"costFormula"}, set()),
    "Module:Breeding/data.json": ("breeding", "breeding_data", "upgrades", {"dnaCostFormula", "mealCostFormula"},
                                  set()),
}

"""W28's fifth kind: Sneaking's Ninja Knowledge and Breeding's upgrades priced per level.

`drafts.py --kind 5`, `render_drafts.py --kind 5` and `publish_kind.py 5 ...`
read this. Nothing here is sent to the wiki.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import (
    breeding,
    classes,
    killroy,
    post_office,
    sneaking,
)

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

# --- Boxes over the per-level tables (decisions 5 and 6) ------------------------

CC_OLD = """    return T.draw(frame, { name = 'arcaneCrystal', notes = reader(), class = 'wikitable mw-collapsible',"""
CC_NEW = """    -- Any kill count, past the listed steps too, from the bot's formula.
    local box = data.arcaneCrystalFormula and T.atLevel({ name = 'arcaneCrystal', label = 'Kills', min = 0,
        outputs = { { label = 'Bonus', formula = data.arcaneCrystalFormula } } }) or ''
    return box .. T.draw(frame, { name = 'arcaneCrystal', notes = reader(), class = 'wikitable mw-collapsible',"""
KR_OLD = """    -- Five steps to a row, each its kills and multiplier: it stays a table.
    local out = { T.draw(frame, { class = 'wikitable mw-collapsible', head = false, perRow = per,"""
KR_NEW = """    -- Any total of kills, past the listed steps too, from the bot's formulas: the
    -- multiplier the Rift prints and the one damage takes.
    local box = (data.primeFormula and data.primeDamageFormula) and T.atLevel({ name = 'prime',
        label = 'Total Kills', min = 0, outputs = {
            { label = 'Multiplier', formula = '1 + (' .. data.primeFormula .. ') / 100' },
            { label = 'Damage takes', formula = '1 + ' .. data.primeDamageFormula } } }) or ''
    -- Five steps to a row, each its kills and multiplier: it stays a table.
    local out = { box .. T.draw(frame, { class = 'wikitable mw-collapsible', head = false, perRow = per,"""
PO_STREAK_OLD = """    return T.draw(frame, { name = 'streaks', form = 'table', class = 'wikitable', style = 'text-align: center; min-width:50%',"""
PO_STREAK_NEW = """    -- Any streak, from the bot's formula: one box, over the call that starts at
    -- the first listed streak (an article splits the streaks over several calls).
    local first = data.streaks[1] and data.streaks[1].streak or 5
    local box = (data.streakFormula and from <= first) and T.atLevel({ name = 'streaks', label = 'Streak', min = 0,
        outputs = { { label = 'Extra Boxes', formula = data.streakFormula } } }) or ''
    return box .. T.draw(frame, { name = 'streaks', form = 'table', class = 'wikitable', style = 'text-align: center; min-width:50%',"""
DRAFTS_BY_TITLE["Module:Classes"] = [(CC_OLD, CC_NEW)]
DRAFTS_BY_TITLE["Module:Killroy"] = [(KR_OLD, KR_NEW)]
DRAFTS_BY_TITLE["Module:PostOffice"] = [(PO_STREAK_OLD, PO_STREAK_NEW)]
PAGES["Arcane Cultist"] = ("Module:Classes", classes.classes_data)
PAGES["Killroy's Slaughterhouse"] = ("Module:Killroy", killroy.killroy_data)
PAGES["Post Office"] = ("Module:PostOffice", post_office.post_office_data)
MODULES += [
    ("Module:Classes", "A Kills box over the Arcane Crystal steps: the bonus at any kill count."),
    ("Module:Killroy", "A Total Kills box over Killroy Prime: the multiplier the Rift prints and the one damage takes."),
    ("Module:PostOffice", "A Streak box over the streak bonuses: the extra boxes at any streak."),
]
DATA["Module:Classes/data.json"] = ("classes", "classes_data", (), {"arcaneCrystalFormula"}, set())
DATA["Module:Killroy/data.json"] = ("killroy", "killroy_data", (), {"primeFormula", "primeDamageFormula"}, set())
DATA["Module:PostOffice/data.json"] = ("post_office", "post_office_data", (), {"streakFormula"}, set())

# --- Breeding's bonus per level, computed at the row's level ---------------------

BR_REQUIRE_OLD = """local T = require('Module:GameTable')
"""
BR_REQUIRE_NEW = """local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')
"""
BR_EFFECT_OLD = """        local effect = one.effect ~= '' and ("'''(" .. one.effect .. ") Max: " .. T.amount(one.atMax) .. "'''") or ''
"""
BR_EFFECT_NEW = """        -- The game's } filled from the bot's curve, so the row's level box computes
        -- it; a bonus with no curve keeps its notation and gains a line at the
        -- typed level, from its formula.
        local bonus = one.effect
        if one.curve and one.effectText then
            bonus = (one.effectText:gsub('}', function() return PerLevel.text(one.curve) end))
        end
        local effect = bonus ~= '' and ("'''(" .. bonus .. ") Max: " .. T.amount(one.atMax) .. "'''") or ''
        if one.bonusFormula then
            effect = effect .. T.costs({ formula = one.bonusFormula, lines = { { 'Bonus', 'next' } },
                unit = (one.effectText or ''):match('}(.*)$') })
        end
"""
DRAFTS_BY_TITLE["Module:Breeding"] = [(BR_REQUIRE_OLD, BR_REQUIRE_NEW), (BR_OLD, BR_NEW), (BR_ROW_OLD, BR_ROW_NEW),
                                      (BR_EFFECT_OLD, BR_EFFECT_NEW)]
MODULES[1] = ("Module:Breeding", "Each upgrade's cost lines in Dead DNA and its meal, in its cost cell; its box capped; "
              "its bonus computed at the typed level.")
DATA["Module:Breeding/data.json"] = ("breeding", "breeding_data", "upgrades",
                                     {"dnaCostFormula", "mealCostFormula", "effectText", "curve", "bonusFormula"},
                                     set())

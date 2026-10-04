"""W28's third kind: the upgrade tables with no fill (decision 8), their fills and costs.

`drafts.py --kind 3` builds these replacements on the newest live copy of each
page (`fetch_live.py`), each matched exactly once; `render_drafts.py --kind 3`
renders `PAGES`; `publish_kind.py 3 ...` writes the sandbox pass and the
publish. Nothing here is sent to the wiki.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import royal_armory
from idleonwikibot.core.wiki.subjects.spelunking.page import spelunking_data

# --- Module:RoyalArmory ------------------------------------------------------

RA_FN_AT = """-- The Bonus cell: the bot's filled text, what its values follow in small"""
RA_FN = """-- A fill the bot wrote as per-level notation ({4 per level}, {1 + 0.04 per level})
-- becomes Module:PerLevel's span, so the row's level box computes it. Only these
-- two forms are the bot's; any other text is left as it is.
local PerLevel = require('Module:PerLevel')
local NUMBER = '(%-?%d+%.?%d*)'

local function computed(text)
    text = text:gsub('{' .. NUMBER .. ' %+ ' .. NUMBER .. ' per level}', function(base, per)
        return PerLevel.text({ kind = 'add', per = tonumber(per), base = tonumber(base) })
    end)
    text = text:gsub('{' .. NUMBER .. ' per level}', function(per)
        return PerLevel.text({ kind = 'add', per = tonumber(per) })
    end)
    return text
end

"""
RA_BONUS_OLD = """    if row.bonus == nil then return said(row.description) end
    local out = lines(row.bonus)"""
RA_BONUS_NEW = """    if row.bonus == nil then return said(row.description) end
    local out = computed(lines(row.bonus))"""
RA_ROW_OLD = """            rows[#rows + 1] = { key = tostring(row.name), cells = {"""
RA_ROW_NEW = """            -- The game writes 999999 for no highest level: such a box has no cap.
            local most = row.maxLevel and row.maxLevel < 99999 and row.maxLevel or nil
            rows[#rows + 1] = { key = tostring(row.name), maxLevel = most, cells = {"""
RA_COST_OLD = """                scaling = amount(row.costScaling), toMax = amount(row.costToMax),"""
RA_COST_NEW = """                scaling = amount(row.costScaling),
                -- Typed a level, the cost from it: the bot's formula, before discounts.
                toMax = row.costFormula and T.costs({ formula = row.costFormula, max = most,
                    today = amount(row.costToMax), note = 'Before discounts.' }) or amount(row.costToMax),"""

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {
    "Module:RoyalArmory": [(RA_FN_AT, RA_FN + RA_FN_AT), (RA_BONUS_OLD, RA_BONUS_NEW), (RA_ROW_OLD, RA_ROW_NEW),
                           (RA_COST_OLD, RA_COST_NEW)],
}

#: Article -> (module drafted for it, its data builder).
PAGES = {
    "Royal Guardian": ("Module:RoyalArmory", royal_armory.royal_armory_data),
    "Spelunking": ("Module:Spelunking", spelunking_data),
}

# --- Module:Spelunking: the shop's fills and costs; the chapters' curves -------

SP_LOOP_OLD = """    local ladder = rungs()
    local drawn, seen = {}, nil
    for _, row in ipairs(rows) do"""
SP_LOOP_NEW = """    local ladder = rungs()
    -- The bot's own row for each upgrade, by name: the formula its costs are priced by.
    local byName = {}
    for _, one in ipairs(data.upgrades or {}) do byName[one.name] = one end
    local PerLevel = require('Module:PerLevel')
    local drawn, seen = {}, nil
    for _, row in ipairs(rows) do"""
SP_SAID_OLD = """        local said = sentence
            :gsub('{', "'''(" .. tostring(row.BonusPerLevel or '') .. "/Lvl)'''")
            :gsub('@', '')
        local most = tonumber(row.MaxLevel) or 0
        drawn[#drawn + 1] = { key = tostring(row.Name or ''), cells = {"""
SP_SAID_NEW = """        -- The per-level bonus as Module:PerLevel's fill, so the row's level box computes it.
        local per = tonumber(row.BonusPerLevel)
        local said = sentence
            :gsub('{', function()
                return per and ("'''" .. PerLevel.text({ kind = 'add', per = per }) .. "'''")
                    or ("'''(" .. tostring(row.BonusPerLevel or '') .. "/Lvl)'''")
            end)
            :gsub('@', '')
        local most = tonumber(row.MaxLevel) or 0
        local one = byName[tostring(row.Name or '')] or {}
        local capped = most > 0 and most < 99999 and most or nil
        drawn[#drawn + 1] = { key = tostring(row.Name or ''), maxLevel = capped, cells = {"""
SP_COST_OLD = """            cost = "'''Base unlock: '''" .. priced(row.UnlockCost, ladder) ..
                "<br>'''Base level 1: '''" .. priced(row.LevelCost, ladder) ..
                "<br>'''Increment: ''' " .. tostring(row.CostIncrement or '') .. 'x',"""
SP_COST_NEW = """            -- Typed a level, the amber it costs: the bot's formula, before discounts.
            cost = (function(today)
                if not one.costFormula then return today end
                return T.costs({ formula = one.costFormula, max = capped, today = today, note = 'Before discounts.' })
            end)("'''Base unlock: '''" .. priced(row.UnlockCost, ladder) ..
                "<br>'''Base level 1: '''" .. priced(row.LevelCost, ladder) ..
                "<br>'''Increment: ''' " .. tostring(row.CostIncrement or '') .. 'x'),"""
SP_CURVE_OLD = """    local x1, x2 = tostring(row.x1 or ''), tostring(row.x2 or '')
    local written
    if form == 'add' then
        written = "'''{" .. x1 .. " per level}'''"
    elseif form == 'decay' then
        written = "'''{" .. x1 .. ' × level ÷ (' .. x2 .. " + level)}'''"
    elseif form == 'decayMulti' then
        written = "'''{1 + " .. x1 .. ' × level ÷ (' .. x2 .. " + level)}'''"
    else"""
SP_CURVE_NEW = """    local x1, x2 = tostring(row.x1 or ''), tostring(row.x2 or '')
    local PerLevel = require('Module:PerLevel')
    local written
    -- Module:PerLevel writes the three kinds, so the row's level box computes them.
    if form == 'add' and tonumber(row.x1) then
        written = "'''" .. PerLevel.text({ kind = 'add', per = tonumber(row.x1) }) .. "'''"
    elseif (form == 'decay' or form == 'decayMulti') and tonumber(row.x1) and tonumber(row.x2) then
        written = "'''" .. PerLevel.text({ kind = form, x1 = tonumber(row.x1), x2 = tonumber(row.x2) }) .. "'''"
    else"""
DRAFTS_BY_TITLE["Module:Spelunking"] = [
    (SP_LOOP_OLD, SP_LOOP_NEW), (SP_SAID_OLD, SP_SAID_NEW), (SP_COST_OLD, SP_COST_NEW), (SP_CURVE_OLD, SP_CURVE_NEW),
]
SP_EFFECT_OLD = """            effect = '{{Autolink|' .. said .. '}}',"""
SP_EFFECT_NEW = """            -- Named 1=: a fill's span holds `=` in its attributes, which a bare
            -- argument would take for a parameter's name.
            effect = '{{Autolink|1=' .. said .. '}}',"""
DRAFTS_BY_TITLE["Module:Spelunking"].append((SP_EFFECT_OLD, SP_EFFECT_NEW))

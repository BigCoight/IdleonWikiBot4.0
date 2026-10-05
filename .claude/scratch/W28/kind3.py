"""W28's third kind: the upgrade tables with no fill (decision 8), their fills and costs.

`drafts.py --kind 3` builds these replacements on the newest live copy of each
page (`fetch_live.py`), each matched exactly once; `render_drafts.py --kind 3`
renders `PAGES`; `publish_kind.py 3 ...` writes the sandbox pass and the
publish. Nothing here is sent to the wiki.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import (
    clamworks,
    classes,
    royal_armory,
    tasks,
    worship,
    zenith_market,
)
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

# --- Module:ZenithMarket: the bonus filled per level; the costs on Cost to Max --

ZE_OLD = """        local multi = string.format('%.10g', 1 + one.perLevel / 100)
        rows[#rows + 1] = { key = T.name(one.name), cells = {
            name = T.name(one.name),
            bonus = T.text(one.text, { ['{'] = string.format('%.10g', one.perLevel), ['}'] = multi }),
            max = T.amount(one.maxLevel),
            cost = T.amount(one.unlockCost),
            total = T.amount(one.costToMax),
        } }"""
ZE_NEW = """        -- { is the bonus per level, } the bonus as a multiplier, both computed by
        -- the row's level box.
        rows[#rows + 1] = { key = T.name(one.name), maxLevel = one.maxLevel, cells = {
            name = T.name(one.name),
            bonus = T.text(one.text, { ['{'] = T.perLevel(one.perLevel),
                ['}'] = '(1 + ' .. T.perLevel(one.perLevel / 100) .. ')' }),
            max = T.amount(one.maxLevel),
            cost = T.amount(one.unlockCost),
            -- Typed a level, the cost from it: the bot's formula.
            total = one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel,
                today = T.amount(one.costToMax) }) or T.amount(one.costToMax),
        } }"""
DRAFTS_BY_TITLE["Module:ZenithMarket"] = [(ZE_OLD, ZE_NEW)]
PAGES["Zenith Market"] = ("Module:ZenithMarket", zenith_market.zenith_market_data)

# --- Module:Clamworks: the fills through Module:PerLevel -------------------------

CL_OLD = """local function clamFill(one)
    local n = plainNumber(one.perLevel or 0)
    local per = n .. ' × level'
    if one.index == 3 then per = per .. ' × Multikill ÷ 1,000' end
    local dollar = ({
        [0] = '1 + ' .. n .. ' per level',
        [1] = '2 + 1 per level, at most 25',
        [2] = '100 × (1 − 1 ÷ (1 + ' .. per .. ' ÷ 100))',
        [4] = '100 × (1 − 1 ÷ (1 + ' .. per .. ' ÷ 100))',
        [5] = '50 + ' .. n .. ' per level',
    })[one.index]
    return {
        ['}'] = "'''{1 + " .. per .. " ÷ 100}'''",
        ['$'] = dollar and ("'''{" .. dollar .. "}'''") or nil,
    }
end"""
CL_NEW = """--
-- A fill Module:PerLevel writes is computed by the row's level box. MULTI-SCALPING's
-- bonus also grows with Multikill and CLAM COMRADES' stops at 25, which no curve
-- kind writes: those two stay as text.
local PerLevel = require('Module:PerLevel')

local function clamFill(one)
    local amount = one.perLevel or 0
    local n = plainNumber(amount)
    local per = n .. ' × level'
    local multikill = one.index == 3
    if multikill then per = per .. ' × Multikill ÷ 1,000' end
    local dollar = ({
        [0] = PerLevel.text({ kind = 'add', per = amount, base = 1 }),
        [1] = '{2 + 1 per level, at most 25}',
        [2] = PerLevel.text({ kind = 'cheaper', per = amount }),
        [4] = PerLevel.text({ kind = 'cheaper', per = amount }),
        [5] = PerLevel.text({ kind = 'add', per = amount, base = 50 }),
    })[one.index]
    if multikill then dollar = nil end
    return {
        ['}'] = multikill and ("'''{1 + " .. per .. " ÷ 100}'''")
            or ("'''" .. PerLevel.text({ kind = 'add', per = amount }, 'multi') .. "'''"),
        ['$'] = dollar and ("'''" .. dollar .. "'''") or nil,
    }
end"""
DRAFTS_BY_TITLE["Module:Clamworks"] = [(CL_OLD, CL_NEW)]
PAGES["The Clamworks"] = ("Module:Clamworks", clamworks.clamworks_data)

# --- Module:Classes, Module:Tasks, Module:Worship: hand-written fills onto PerLevel

CA_OLD = """local function curve(one)
    local x1, x2 = plain(one.x1), plain(one.x2)
    if one.form == 'decay' then
        return "'''{" .. x1 .. ' × lv ÷ (' .. x2 .. " + lv)}'''"
    elseif one.form == 'decayMulti' then
        return "'''{1 + " .. x1 .. ' × lv ÷ (' .. x2 .. " + lv)}'''"
    elseif one.form == 'intervalAdd' then
        return "'''{" .. x1 .. ' + 1 per ' .. x2 .. " lv}'''"
    end
    return "'''(" .. x1 .. '/' .. x2 .. ' ' .. one.form .. ")'''"
end"""
CA_NEW = """--
-- Module:PerLevel writes the three kinds, so the row's level box (the class
-- level) computes them; the bonus counts the level less `from`, its offset.
local PerLevel = require('Module:PerLevel')

local function curve(one)
    local x1, x2 = plain(one.x1), plain(one.x2)
    if one.form == 'decay' or one.form == 'decayMulti' or one.form == 'intervalAdd' then
        return "'''" .. PerLevel.text({ kind = one.form, x1 = one.x1, x2 = one.x2, offset = -(one.from or 0) }) .. "'''"
    end
    return "'''(" .. x1 .. '/' .. x2 .. ' ' .. one.form .. ")'''"
end"""
TA_OLD = """    text = text:gsub('{', function() return '{' .. per .. ' per level}' end)"""
TA_NEW = """    -- Module:PerLevel's fill: the row's level box (purchases made) computes it.
    text = text:gsub('{', function()
        return require('Module:PerLevel').text({ kind = 'add', per = one.bonusPerPurchase })
    end)"""
TA_ROW_OLD = """        rows[#rows + 1] = { key = one.position + 1, cells = {
            image = image ~= '' and ('[[File:' .. image .. '.png|50px|link=]]') or '',"""
TA_ROW_NEW = """        rows[#rows + 1] = { key = one.position + 1, maxLevel = one.maxPurchases, cells = {
            image = image ~= '' and ('[[File:' .. image .. '.png|50px|link=]]') or '',"""
WO_OLD = """local function perLevel(value)
    if not value then return 'X' end
    return "'''{" .. string.format('%.10g', value) .. ' + ' .. string.format('%.10g', value / 10) .. " per level past 1}'''"
end"""
WO_NEW = """--
-- Module:PerLevel's fill, counted from level 1, so the row's level box computes it.
local function perLevel(value)
    if not value then return 'X' end
    return "'''" .. require('Module:PerLevel').text({ kind = 'add', per = value / 10, base = value, offset = -1 }) .. "'''"
end"""
WO_ROW_OLD = """        rows[#rows + 1] = { key = one.name, cells = {
            wave = '{{Icons|' .. one.soul .. '}} ' .. string.format('%.0f', one.wave),"""
WO_ROW_NEW = """        -- A prayer is held at level 1 or more: its box starts there.
        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, minLevel = 1, cells = {
            wave = '{{Icons|' .. one.soul .. '}} ' .. string.format('%.0f', one.wave),"""
DRAFTS_BY_TITLE["Module:Classes"] = [(CA_OLD, CA_NEW)]
DRAFTS_BY_TITLE["Module:Tasks"] = [(TA_OLD, TA_NEW), (TA_ROW_OLD, TA_ROW_NEW)]
DRAFTS_BY_TITLE["Module:Worship"] = [(WO_OLD, WO_NEW), (WO_ROW_OLD, WO_ROW_NEW)]
PAGES["Classes"] = ("Module:Classes", classes.classes_data)
PAGES["Tasks/Blunder Hills"] = ("Module:Tasks", tasks.tasks_data)
PAGES["Worship"] = ("Module:Worship", worship.worship_data)

#: The sandbox pass and the publish: the pages a later go writes, and what changes.
MODULES = [
    ("Module:RoyalArmory", "Each upgrade's fills computed by its level box; its cost lines on Cost to Max."),
    ("Module:Spelunking", "The shop's fills and cost lines (formula read by name); the chapters' curves through "
     "Module:PerLevel; the effect passed to Autolink as 1=."),
    ("Module:ZenithMarket", "Each purchase's fills computed by its level box; its cost lines on Cost to Max."),
    ("Module:Clamworks", "The fills through Module:PerLevel (all but MULTI-SCALPING's and CLAM COMRADES' $)."),
    ("Module:Classes", "The family bonuses through Module:PerLevel, counted from the class level less `from`."),
    ("Module:Tasks", "Each Merit Shop purchase's bonus through Module:PerLevel; its box capped at the purchases."),
    ("Module:Worship", "Each prayer's bonus and curse through Module:PerLevel, from level 1; its box capped."),
]
DataEntry = tuple[str, ...] | tuple[object, ...]
DATA: dict[str, DataEntry] = {
    "Module:RoyalArmory/data.json": ("royal_armory", "royal_armory_data", "upgrades", {"costFormula"}, set()),
    # On 1.21 live, whose text fields the code now splits differently: rows are matched on
    # the name and what the cost formula is computed from, and the rest stays as live.
    "Module:Spelunking/data.json": ("spelunking.page", "spelunking_data", "upgrades", {"costFormula"}, set(),
                                    {"name", "costBase", "costIncrement", "maxLevel", "column", "tier"}),
    "Module:ZenithMarket/data.json": ("zenith_market", "zenith_market_data", "purchases", {"costFormula"}, set()),
}

# --- Module:GameTable: a row's least level (decision 17) -----------------------

GT_MIN_OLD = """        '" data-calculator-type="number" data-calculator-placeholder="Lv" data-calculator-min="0"' .."""
GT_MIN_NEW = """        '" data-calculator-type="number" data-calculator-placeholder="Lv" data-calculator-min="' ..
        string.format('%d', row.minLevel or 0) .. '"' .."""
GT_MIN_DOC_OLD = """---                       the same; a row's `maxLevel` caps its box"""
GT_MIN_DOC_NEW = """---                       the same; a row's `maxLevel` caps its box, and its
---                       `minLevel` (default 0) is the least it takes"""
DRAFTS_BY_TITLE["Module:GameTable"] = [(GT_MIN_OLD, GT_MIN_NEW), (GT_MIN_DOC_OLD, GT_MIN_DOC_NEW)]
MODULES.insert(0, ("Module:GameTable", "A row's minLevel sets its level box's least level (default 0)."))

"""W28's third kind: the upgrade tables with no fill (decision 8), their fills and costs.

`drafts.py --kind 3` builds these replacements on the newest live copy of each
page (`fetch_live.py`), each matched exactly once; `render_drafts.py --kind 3`
renders `PAGES`; `publish_kind.py 3 ...` writes the sandbox pass and the
publish. Nothing here is sent to the wiki.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import royal_armory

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
}

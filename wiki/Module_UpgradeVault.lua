-- Draws the Upgrade Vault's upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:UpgradeVault/data.json and is written by the bot from
-- the game's own lists and code. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Upgrade Vault Notes (see Template:TableNote).
--
-- p.upgrades   every upgrade: picture and name, bonus and highest level, cost,
--              upgrades needed first, notes
-- p.glimbo     Glimbo's trades: material, the vault upgrade it raises, BOGO offer

local data = mw.loadJsonData('Module:UpgradeVault/data.json')
local T = require('Module:GameTable')

local p = {}

-- A row's highlight: the Vault Mastery that boosts it, by that Mastery's
-- position, as the Mastery's own text names its colour.
local HIGHLIGHT = {
    [32] = " style='background-color: rgba(76, 222, 255, 0.25)'",
    [61] = " style='background-color: rgba(120, 222, 115, 0.25)'",
    [89] = " style='background-color: rgba(222, 125, 115, 0.25)'",
}

local function figure(value)
    return string.format('%.10g', value)
end

-- The second line without the player's running totals (Total Bonus: +$%, ~x,
-- Current Target: &), which only a save can fill.
local function withoutSaved(line)
    line = line:gsub('%s*[Tt]otal[^$~]*[$~].*$', '')
    if line:find('[$~&]') then return '' end
    return line
end

-- The bonus past the plain amount per level: more per level past some levels,
-- and a multiplier every so many levels.
local function extras(one)
    local parts = {}
    for _, pair in ipairs(one.extraLevels or {}) do
        parts[#parts + 1] = '+' .. figure(pair[1]) .. ' more per level past level ' .. figure(pair[2])
    end
    if one.everyLevels then
        parts[#parts + 1] = 'times (1 + ' .. figure(1 / one.everyLevels[2]) .. ' for every ' ..
            figure(one.everyLevels[1]) .. ' levels)'
    end
    if #parts == 0 then return '' end
    return '<br><small>' .. table.concat(parts, ', ') .. '</small>'
end

local function bonus(one)
    local per = T.perLevel(one.perLevel)
    local text = one.text
    -- Mining Payday: the running total is the bonus times the power of ten of ores mined.
    text = text:gsub('%(Total:%+%^%%%)', '(+^%% per POW 10 ores mined)')
    local fill = {
        ['{'] = per,
        ['^'] = per,
        ['}'] = '(1 + ' .. T.perLevel(one.perLevel / 100) .. ')',
        -- Major Discount: costs are divided by 1 + the bonus / 100.
        ['$'] = '100 × (1 − 1 ÷ (1 + ' .. per .. ' ÷ 100))',
    }
    local lines = { T.text(text, fill) }
    local second = withoutSaved(one.text2 or '')
    if second:find('%w') then lines[#lines + 1] = T.text(second, fill) end
    return table.concat(lines, ' ') .. extras(one) .. "<br>'''Max Level:''' " .. T.amount(one.maxLevel)
end

local function cost(one)
    local out = "'''Base Cost:''' {{Coindisplay|" .. figure(one.baseCost) .. "}}<br>'''Increment:''' " ..
        figure(one.costScaling) .. 'x'
    if one.totalCost then
        out = out .. "<br>'''Total Cost:''' {{Coindisplay|" .. string.format('%.0f', one.totalCost) .. '}}'
    end
    return out
end

function p.upgrades(frame)
    local rows = {}
    for _, one in ipairs(data.upgrades) do
        -- A name ending in $ has the player's count drawn in its place (- 1M ores mined).
        local name = mw.text.trim((one.name:gsub('%$', '')))
        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel,
            line = one.mastery and HIGHLIGHT[one.mastery] or nil, cells = {
            upgrade = '[[File:Upgrade_Vault_' .. name .. '.png|link=]]<br><h6>' .. name,
            bonus = bonus(one),
            -- Typed a level, the cost shows as the game prices it there: the
            -- bot's formula, in coins, before the player's discounts.
            cost = one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel, format = 'coins',
                today = cost(one), note = 'Before discounts.' }) or cost(one),
            requires = one.requires == 0 and 'Initially' or T.amount(one.requires),
            note = '',
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = T.notes('Data:Upgrade Vault Notes'),
        caption = 'Upgrade Vault Bonuses',
        columns = { { id = 'upgrade', head = 'Upgrade' }, { id = 'bonus', head = 'Bonus' }, { id = 'cost', head = 'Cost' },
            { id = 'requires', head = 'Upgrades Required' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

--- Glimbo's trades: the material each takes, the vault upgrade it raises, and
--- whether the Glimbo VIP Pass doubles that raise (the BOGO offer).
function p.glimbo(frame)
    local rows = {}
    for _, one in ipairs(data.glimbo) do
        rows[#rows + 1] = { key = one.item, attrs = { bogo = 'style="text-align:center"' }, cells = {
            material = '{{Icons|' .. one.item .. '|text=' .. one.item .. '}}',
            vault = one.vault and ('{{Icons|Upgrade Vault ' .. one.vault .. '|text=' .. one.vault .. '}}') or '',
            bogo = one.bogo and 'Yes' or 'No',
        } }
    end
    return T.draw(frame, { name = 'glimbo', notes = T.notes('Data:Upgrade Vault Notes'), caption = frame.args.caption,
        columns = { { id = 'material', head = 'Material Required' }, { id = 'vault', head = 'Vault Upgrade' },
            { id = 'bogo', head = 'Glimbo BOGO Offer' } }, rows = rows })
end

return p

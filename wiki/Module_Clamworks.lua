-- Draws the Clamworks' promotions and upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Clamworks/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Clamworks Notes (see Template:TableNote).
--
-- p.promotions  every promotion level and the bonus it gives; past the game's
--               last row, up to upto= (15 by default), the class EXP
--               multiplier each further promotion raises
-- p.upgrades    every upgrade: its name and effect; $ and } are the player's
--               own figures, drawn as X

local data = mw.loadJsonData('Module:Clamworks/data.json')
local T = require('Module:GameTable')

local p = {}

-- The class EXP multiplier with `won` promotions: 1 + per x (won - above) / 100,
-- to two decimals as the promotions screen shows it.
local function classExp(won)
    local rule = data.classExp
    local multi = 1 + math.max(0, rule.per * (won - rule.above)) / 100
    return string.format('%.10g', math.floor(multi * 100 + 0.5) / 100)
end

function p.promotions(frame)
    local notes = T.notes('Data:Clamworks Notes')
    local upto = tonumber(frame.args.upto) or 15
    local rows, last = {}, nil
    for _, one in ipairs(data.promotions) do
        last = one
        rows[#rows + 1] = { key = tostring(one.level), cells = {
            level = tostring(one.level),
            effect = T.text(one.text, data.classExp and { ['}'] = classExp(one.level) } or nil),
        } }
    end
    -- Promotions go on past the game's rows: each raises the last row's multiplier.
    if last and data.classExp and last.text:find('}', 1, true) then
        for level = last.level + 1, upto do
            rows[#rows + 1] = { key = tostring(level), cells = {
                level = tostring(level), effect = T.text(last.text, { ['}'] = classExp(level) }),
            } }
        end
    end
    return T.draw(frame, { name = 'promotions', notes = notes, caption = frame.args.caption,
        columns = { { id = 'level', head = 'Level' }, { id = 'effect', head = 'Effect' } }, rows = rows })
end

local function plainNumber(value)
    return string.format('%.10g', value)
end

-- An upgrade's marks as its curve, in the per-level braces, filled as the
-- Clamworks screen fills them. An upgrade's bonus is its amount per level times
-- its level (the game's ClamBonuses; MULTI-SCALPING's also times your
-- Multikill over 1,000). } is that bonus as a multiplier, 1 + bonus / 100;
-- $ is, by upgrade: PEARL VALUE 1 + the bonus; CLAM COMRADES 2 + the level, at
-- most 25; LUCKY DAY and FRUGALITY 100 x (1 - 1 / (1 + bonus / 100)); PURE
-- PEARLS 50 + the bonus.
--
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
end

function p.upgrades(frame)
    local rows = {}
    for _, one in ipairs(data.upgrades) do
        local name = T.name(one.name or '')
        -- Typed a level, its cost follows: the bot's formula, at the promotion typed
        -- in the box above the table.
        rows[#rows + 1] = { key = name, cells = { name = name, effect = T.text(one.text, clamFill(one)) ..
            (one.costFormula and T.costs({ formula = one.costFormula,
                note = 'At the promotion above; before discounts.' }) or '') } }
    end
    return T.pageInput({ name = 'promotion', label = 'Promotion' }) ..
        T.draw(frame, { name = 'upgrades', notes = T.notes('Data:Clamworks Notes'), caption = frame.args.caption,
        columns = { { id = 'name', head = 'Upgrade' }, { id = 'effect', head = 'Effect' } }, rows = rows })
end

return p

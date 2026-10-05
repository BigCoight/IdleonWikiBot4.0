-- Draws the Jelly Operator's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:JellyOperator/data.json and is written by the bot
-- from the game's own lists and rules. Do not edit that page: the next run
-- replaces it. This module is safe to edit -- it is presentation. The wiki's
-- own notes on any row live on Data:Jelly Operator Notes (see Template:TableNote).
--
-- p.upgrades      every upgrade in the buying order
-- p.tiers         a table of each level for the upgrades with a few levels,
--                 each under a heading (level=4 by default: ====);
--                 only=<name>,<name> draws those upgrades' alone
--
-- Pictures are the game's own, under the game's names: JellyUpg<row>,
-- JellyUnit<cell>, JellyOp<obstruction - 1>.
-- p.obstructions  every obstruction in the fight order, with its bonus
-- p.cells         every cell a player can own, with its base stats
-- p.cellLevels    the EXP a cell needs for each level

local data = mw.loadJsonData('Module:JellyOperator/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}

local NOTES = 'Data:Jelly Operator Notes'

-- A max level above this is none: the game lets any level through.
local NO_LIMIT = 998

-- An exact price the data writes as a string, as {{Numdisplay}} draws it.
local function cost(text)
    if text == nil then return '&mdash;' end
    return T.amount(tonumber(text))
end

-- The upgrade's text with its marks filled: { the bonus, } the bonus as a
-- multiplier, $ what the game fills from the upgrade's own level. A line that
-- only reports the operation's state ("Total bonus: ...", "You currently have
-- $ ...") is left out; a $ the game reads from the save inside a sentence that
-- states the bonus stays, as X.
local function effect(one, marks)
    local kept = {}
    for line in mw.text.gsplit(T.withoutTotals(one.text), '@', true) do
        if not (one.dollarReadsSave and mw.text.trim(line):find('^You currently')) then kept[#kept + 1] = line end
    end
    return T.text(table.concat(kept, '@'), marks)
end

local function perLevelMarks(one)
    local marks = {}
    if one.curve then
        marks['{'] = PerLevel.text(one.curve)
        marks['}'] = PerLevel.text(one.curve, 'multi')
    end
    if one.dollarCurve then marks['$'] = PerLevel.text(one.dollarCurve) end
    return marks
end

function p.upgrades(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    for _, one in ipairs(data.upgrades) do
        local text = effect(one, perLevelMarks(one))
        if one.cell then text = text .. '<br>Offers the [[#Cells|' .. one.cell .. ']] cell.' end
        local unbought = one.maxLevel == 0
        -- Typed a level, its costs from the bot's formula, before discounts.
        local first = unbought and 'Cannot be bought' or cost(one.firstCost)
        if one.costFormula and not unbought and one.maxLevel ~= 1 then
            first = T.costs({ formula = one.costFormula, max = one.maxLevel <= NO_LIMIT and one.maxLevel or nil,
                today = first, note = 'Before discounts.' })
        end
        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel <= NO_LIMIT and one.maxLevel or nil, cells = {
            order = T.amount(one.order),
            image = '[[File:JellyUpg' .. one.row .. '.png|link=]]',
            name = "'''" .. one.name .. "'''",
            max = one.maxLevel > NO_LIMIT and 'No limit' or T.amount(one.maxLevel),
            effect = text,
            research = T.amount(one.researchLevel),
            first = first,
            growth = one.maxLevel <= 1 and '&mdash;' or T.amount(one.costMultiplier),
            total = cost(one.costToMax),
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = notes, caption = frame.args.caption,
        columns = { { id = 'order', head = '#', align = 'center' },
            { id = 'image', head = 'colspan="2" | Upgrade', align = 'center' }, { id = 'name' },
            { id = 'max', head = 'Max LV', align = 'center' }, { id = 'effect', head = 'Effect' },
            { id = 'research', head = 'Research LV', align = 'center' },
            { id = 'first', head = 'First Cost', align = 'center' },
            { id = 'growth', head = 'Cost ×/LV', align = 'center' },
            { id = 'total', head = 'Cost to Max', align = 'center' } }, rows = rows })
end

-- The lines of the upgrade's text that a level changes: those holding a mark
-- the level fills. nil where none does, and the table has no Effect column.
local function levelEffect(one, marks)
    local kept = {}
    for line in mw.text.gsplit(T.withoutTotals(one.text), '@', true) do
        local filled = line:find('[{}]') or (marks['$'] and line:find('%$'))
        if filled then kept[#kept + 1] = line end
    end
    if #kept == 0 then return nil end
    return T.text(table.concat(kept, '@'), marks)
end

-- The names `only=` lists, or nil for every upgrade with a table of levels.
local function wanted(frame)
    local only = frame.args.only
    if not only or mw.text.trim(only) == '' then return nil end
    local set = {}
    for name in mw.text.gsplit(only, ',', true) do set[mw.text.trim(name)] = true end
    return set
end

function p.tiers(frame)
    local notes = T.notes(NOTES)
    local only = wanted(frame)
    local marks = string.rep('=', tonumber(frame.args.level) or 4)
    local out = {}
    for _, one in ipairs(data.upgrades) do
        if one.levels and (only == nil or only[one.name]) then
            local fevers = one.levels[1].fever ~= nil
            local changes = levelEffect(one, one.levels[1].marks) ~= nil
            local rows = {}
            for _, level in ipairs(one.levels) do
                local cells = {
                    level = T.amount(level.level),
                    effect = levelEffect(one, level.marks),
                    cost = cost(level.cost),
                    total = cost(level.costTotal),
                }
                if level.fever then
                    local lines = {}
                    for _, line in ipairs(level.fever.effect) do lines[#lines + 1] = line end
                    cells.fever = "'''" .. level.fever.name .. "'''<br>" .. table.concat(lines, ' ')
                end
                rows[#rows + 1] = { key = one.name .. ' ' .. level.level, cells = cells }
            end
            local columns = { { id = 'level', head = 'LV', align = 'center' } }
            if changes then columns[#columns + 1] = { id = 'effect', head = 'Effect' } end
            if fevers then columns[#columns + 1] = { id = 'fever', head = 'Fever Unlocked' } end
            columns[#columns + 1] = { id = 'cost', head = 'Cost of LV', align = 'center' }
            columns[#columns + 1] = { id = 'total', head = 'Total Cost', align = 'center' }
            out[#out + 1] = marks .. ' ' .. one.name .. ' ' .. marks .. '\n' .. T.draw(frame, { name = 'tiers', form = 'table', notes = notes,
                columns = columns, rows = rows })
        end
    end
    return table.concat(out, '\n\n')
end

function p.obstructions(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    for _, one in ipairs(data.obstructions) do
        rows[#rows + 1] = { key = one.name, cells = {
            number = T.amount(one.number),
            image = '[[File:JellyOp' .. (one.number - 1) .. '.png|link=]]',
            name = "'''" .. one.name .. "'''",
            hp = T.amount(one.hp),
            seconds = T.amount(one.seconds) .. ' s',
            kill = T.amount(one.killEvery) .. ' s',
            bonus = one.bonus and T.text(one.bonus) or '&mdash;',
        } }
    end
    return T.draw(frame, { name = 'obstructions', notes = notes, caption = frame.args.caption,
        columns = { { id = 'number', head = '#', align = 'center' },
            { id = 'image', head = 'colspan="2" | Obstruction', align = 'center' }, { id = 'name' },
            { id = 'hp', head = 'HP', align = 'center' }, { id = 'seconds', head = 'Time Limit', align = 'center' },
            { id = 'kill', head = 'Critical Condition Kill Every', align = 'center' },
            { id = 'bonus', head = 'Bonus for Removing It' } }, rows = rows })
end

function p.cells(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    for _, one in ipairs(data.cells) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:JellyUnit' .. one.index .. '.png|link=]]',
            name = "'''" .. one.name .. "'''",
            upgrade = one.upgrade or '&mdash;',
            slots = T.amount(one.slots),
            damage = T.amount(one.damage),
            attack = T.amount(one.attackEvery) .. ' s',
            dps = T.amount(one.dps),
            passive = one.passive and T.text(one.passive) or '&mdash;',
            special = one.special and T.text(one.special, nil, 'Jelly Operator Cells') or '&mdash;',
        } }
    end
    return T.draw(frame, { name = 'cells', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Cell', align = 'center' }, { id = 'name' },
            { id = 'upgrade', head = 'Unlocked By' },
            { id = 'slots', head = 'Slots', align = 'center' }, { id = 'damage', head = 'Base DMG', align = 'center' },
            { id = 'attack', head = 'Attacks Every', align = 'center' },
            { id = 'dps', head = 'Base DPS', align = 'center' },
            { id = 'passive', head = 'Passive (All Cells)' }, { id = 'special', head = 'Special' } }, rows = rows })
end

function p.cellLevels(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    for _, one in ipairs(data.cellLevels) do
        rows[#rows + 1] = { key = one.level, cells = {
            level = T.amount(one.level),
            next = T.amount(one.expToNext),
            total = T.amount(one.expFromZero),
            damage = '+' .. T.amount(one.damageBonus) .. '%',
        } }
    end
    -- Any level, past the listed ones, from the bot's formulas.
    local box = (data.cellExpFormula and data.cellDamageFormula) and T.atLevel({ name = 'cellLevels',
        label = 'Cell LV', min = 0, outputs = {
            { label = 'EXP to Next LV', formula = data.cellExpFormula },
            { label = 'EXP from LV 0', formula = 'sumlevels(0, L, ' .. data.cellExpFormula .. ')' },
            { label = 'Damage Bonus %', formula = data.cellDamageFormula } } }) or ''
    return box .. T.draw(frame, { name = 'cellLevels', form = 'table', notes = notes, caption = frame.args.caption,
        columns = { { id = 'level', head = 'LV', align = 'center' },
            { id = 'next', head = 'EXP to Next LV', align = 'center' },
            { id = 'total', head = 'EXP from LV 0', align = 'center' },
            { id = 'damage', head = 'Cell DMG Bonus', align = 'center' } }, rows = rows })
end

return p

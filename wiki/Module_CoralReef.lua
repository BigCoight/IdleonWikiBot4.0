-- Draws the Coral Reef, Coral Kid and Dancing Coral tables from the data
-- IdleonWikiBot publishes.
--
-- The data lives at Module:CoralReef/data.json and is written by the bot from
-- the game's own lists and code. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation. The wiki's own facts
-- (the corals' names: the game draws corals only as pictures) live on
-- Data:Coral Reef Notes (see Template:TableNote).
--
-- p.fish     the reef's fish: picture, coral unlocked, place, POW required
-- p.kid      Coral Kid's upgrades: number, effect, unlocked at, cost
-- p.dancing  the Dancing Corals: coral, cost, bonus
-- p.corals   the reef's corals: coral, bonus (Pillar's and Anemone's level lists
--            folded inside it), most levels, first cost, cost growth, a cost calculator

local data = mw.loadJsonData('Module:CoralReef/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Coral Reef Notes')
    return notes
end

local function figure(value)
    return string.format('%.10g', value)
end

-- Fish i is drawn by the game as its Fishie<i> sprite, and unlocks coral i,
-- drawn as the reef's picture of it: the wiki's files of both, by i. The
-- coral's name is the wiki's (the game draws corals only as pictures): the
-- notes page's coralName.
local FISH_FILES = { [0] = 'Coral Fishy Yellow.gif', [2] = 'Coral Fishy Purple.gif', [3] = 'Coral Fishy Green.gif',
    [4] = 'Coral Fishy Grey.gif' }
local CORAL_FILES = { [0] = 'Brain Coral.png', [2] = 'Anemone Coral.png', [3] = 'Pillar Coral.png',
    [4] = 'Paragorgia Coral.png' }

function p.fish(frame)
    local rows = {}
    for _, one in ipairs(data.fish) do
        local key = tostring(one.index)
        local note = reader().get('fish', key) or {}
        local name = note.coralName and note.coralName ~= '' and (' ' .. note.coralName) or ''
        rows[#rows + 1] = { key = key, cells = {
            image = FISH_FILES[one.index] and ('[[File:' .. FISH_FILES[one.index] .. '|100px|link=]]') or '',
            coral = (CORAL_FILES[one.index] and ('[[File:' .. CORAL_FILES[one.index] .. '|40px|link=]]') or '') .. name,
            place = T.area(one.place), pow = T.amount(one.pow),
        } }
    end
    return T.draw(frame, { name = 'fish', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Fish ' }, { id = 'coral', head = ' Coral Unlocked ' },
            { id = 'place', head = ' Location ' }, { id = 'pow', head = ' POW Required' } }, rows = rows })
end

-- A Kid upgrade's bonus: an amount per level, or a curve that levels off at `most`.
local function kidBonus(bonus)
    if not bonus then return nil end
    if bonus.kind == 'linear' then return T.perLevel(bonus.per) end
    return '{' .. figure(bonus.most) .. ' × level ÷ (' .. figure(bonus.half) .. ' + level)}'
end

-- The game's text without the player's running totals: a "Total Bonus: ..."
-- tail, and lines reporting the player's own figures ($, ^).
local function withoutSaved(text)
    local kept = {}
    for line in mw.text.gsplit(text, '@', true) do
        line = line:gsub('%s*Total Bonus:.*$', '')
        if not line:find('[$%^]') then kept[#kept + 1] = line end
    end
    return table.concat(kept, '@')
end

function p.kid(frame)
    local rows = {}
    for _, one in ipairs(data.kid) do
        local per = kidBonus(one.bonus)
        local unlock, cost = '', ''
        if one.unlockCost then
            unlock = T.amount(one.unlockCost) .. ' Divinity PTS (' .. figure(100 * one.unlockChance) .. '% chance)'
        elseif one.unlockLevel then
            unlock = 'Total Divinity level ' .. T.amount(one.unlockLevel)
        end
        if one.cost then
            cost = "'''Base: '''" .. T.amount(one.cost) .. "<br>'''Increment: ''' " .. figure(one.costGrowth) .. 'x'
        end
        rows[#rows + 1] = { key = tostring(one.index + 1), cells = {
            number = tostring(one.index + 1),
            -- } is the bonus as a multiplier.
            effect = T.text(withoutSaved(one.text), { ['{'] = per, ['}'] = per and ('(1 + ' .. per .. ' ÷ 100)') }),
            unlock = unlock, cost = cost,
        } }
    end
    return T.draw(frame, { name = 'kid', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'number', head = 'Upgrade #' }, { id = 'effect', head = 'Effect' },
            { id = 'unlock', head = 'Unlocked at' }, { id = 'cost', head = 'Upgrade cost' } }, rows = rows })
end

function p.dancing(frame)
    local rows = {}
    for _, one in ipairs(data.dancing) do
        local bonus = T.text(one.text, { ['{'] = T.perLevel(one.perLevel),
            ['}'] = '(1 + ' .. T.perLevel(one.perLevel / 100) .. ')' })
        local lines
        if one.shrineLevels then
            lines = { '+' .. figure(one.shrineLevels) .. ' Max LV for ' .. one.shrine,
                bonus .. ' per ' .. one.shrine .. ' LV above Lv.' .. figure(one.bonusFrom) }
        else
            lines = { one.shrine, bonus }
        end
        rows[#rows + 1] = { key = tostring(one.index + 1), cells = {
            coral = one.currency and ('{{Icons|' .. one.currency .. '|text=' .. one.currency .. '}}') or '',
            cost = T.amount(one.cost),
            bonus = table.concat(lines, '<br>'),
        } }
    end
    return T.draw(frame, { name = 'dancing', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'coral', head = 'Coral Type' }, { id = 'cost', head = 'Cost' },
            { id = 'bonus', head = 'Bonus' } }, rows = rows })
end

-- A coral's levels and what each unlocks, folded into its Bonus cell.
-- A table inside a coral's bonus: a table at every width, never cards in a card.
local function levelList(frame, one)
    local pillar = one.levels[1] and one.levels[1].upgrade ~= nil
    local rows = {}
    for _, level in ipairs(one.levels) do
        local cell = pillar
            and ('[[File:' .. level.upgrade .. '.png|link=]] [[Sneaking|' .. level.upgrade .. ']]')
            or T.text(level.bonus)
        rows[#rows + 1] = { key = level.level, cells = { level = level.level, upgrade = cell } }
    end
    return T.draw(frame, { name = 'levels', form = 'table', title = false,
        class = 'wikitable mw-collapsible mw-collapsed', rows = rows, columns = {
            { id = 'level', head = 'Level' }, { id = 'upgrade', head = pillar and 'Upgrade Unlocked' or 'Upgrade' } } })
end

-- The {{calculator}} pair: a level, and that level's cost. A level costs
-- base x growth^(level - 1), rounded up, as the reef's screen shows it.
local function calculator(one)
    local id = 'coral' .. one.index
    return 'Level: {{calculator|id=' .. id .. '_lvl|default=1|max=' .. figure(one.maxLevel) ..
        '|min=1|size=10}}<br/>Cost: {{calculator|id=' .. id .. '_cost|formula=ceil(' ..
        figure(one.costBase) .. '*(pow(' .. figure(one.costGrowth) .. ',' .. id .. '_lvl-1)))|default=' ..
        figure(math.ceil(one.costBase)) .. '|type=plain}}'
end

function p.corals(frame)
    local rows = {}
    for _, one in ipairs(data.corals) do
        local key = tostring(one.index)
        -- The coral's name is the wiki's, the fish table's coralName note.
        local named = reader().get('fish', key) or {}
        local name = named.coralName and named.coralName ~= '' and named.coralName or ('Coral ' .. key)
        local fill = {}
        for mark, per in pairs(one.perLevel) do fill[mark] = T.perLevel(per) end
        local bonus = T.text(one.text, fill)
        if one.levels then bonus = bonus .. '<br/>\n' .. levelList(frame, one) .. '\n' end
        rows[#rows + 1] = { key = key, cells = {
            coral = (CORAL_FILES[one.index] and ('[[File:' .. CORAL_FILES[one.index] .. '|link=|40px]] ') or '') .. name,
            bonus = bonus, max = figure(one.maxLevel), cost = figure(one.costBase),
            growth = figure(one.costGrowth), costs = calculator(one),
        } }
    end
    return T.draw(frame, { name = 'corals', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'coral', head = 'Coral' }, { id = 'bonus', head = 'Bonus' },
            { id = 'max', head = 'Max Level' }, { id = 'cost', head = 'Initial cost' },
            { id = 'growth', head = 'Cost increase multi' }, { id = 'costs', head = 'Level Costs' } },
        rows = rows })
end

return p

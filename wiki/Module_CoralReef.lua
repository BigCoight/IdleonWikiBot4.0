-- Draws the Coral Reef, Coral Kid and Dancing Coral tables from the data
-- IdleonWikiBot publishes.
--
-- The data lives at Module:CoralReef/data.json and is written by the bot from
-- the game's own lists and code. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation. The wiki's own facts
-- (each fish's picture and the coral it unlocks, which the game only draws)
-- live on Data:Coral Reef Notes (see Template:TableNote).
--
-- p.fish     the reef's fish: picture, coral unlocked, place, POW required
-- p.kid      Coral Kid's upgrades: number, effect, unlocked at, cost
-- p.dancing  the Dancing Corals: coral, cost, bonus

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

function p.fish(frame)
    local rows = {}
    for _, one in ipairs(data.fish) do
        rows[#rows + 1] = { key = tostring(one.index), cells = {
            image = '', coral = '', place = one.place or '', pow = T.amount(one.pow),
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

return p

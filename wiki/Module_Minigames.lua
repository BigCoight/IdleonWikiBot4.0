-- Draws the Hoops and Darts minigames' upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Minigames/data.json and is written by the bot from the
-- game's own code. Do not edit that page: the next run replaces it. This module is
-- safe to edit -- it is presentation. The names the wiki gives the upgrades (DMG,
-- COIN, ...) are not the game's and live on Data:Minigames Notes (see
-- Template:TableNote).
--
-- p.hoops  Swishy Hoops' upgrades: the bonus at a level and its cost
-- p.darts  Throwy Darts' upgrades, as p.hoops
-- p.rings  Throwy Darts' rings: points, when each stops scoring, and bullseye streaks
-- p.wind   Throwy Darts' wind: the speeds and directions it can have by scoring hits
--
-- The rings' colours are not the game's words: they live on Data:Minigames Notes
-- (table rings, row 1 to 4 from the edge in, column name).

local data = mw.loadJsonData('Module:Minigames/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}

-- The screen fills { with the upgrade's level and } with 1 + level / 100: both
-- computed by the row's level box, with the cost of the next level, what was
-- spent to reach it, from the bot's formula.
local function draw(frame, name, list)
    local notes = T.notes('Data:Minigames Notes')
    local rows = {}
    for _, one in ipairs(list) do
        local key = string.format('%d', one.index + 1)
        rows[#rows + 1] = { key = key, cells = {
            name = 'Upgrade ' .. key,
            effect = T.text(one.text, { ['{'] = PerLevel.text({ kind = 'add', per = 1 }),
                ['}'] = PerLevel.text({ kind = 'add', per = 1 }, 'multi') }) ..
                (one.costFormula and T.costs({ formula = one.costFormula, unit = ' points' }) or ''),
        } }
    end
    return T.draw(frame, { name = name, notes = notes, caption = frame.args.caption, rows = rows,
        columns = { { id = 'name', head = 'Bonus' }, { id = 'effect', head = 'Effect' } } })
end

function p.hoops(frame)
    return draw(frame, 'hoops', data.hoops)
end

function p.darts(frame)
    return draw(frame, 'darts', data.darts)
end

local play = data.dartsPlay

-- An ordinal: 1st, 2nd, 3rd, 9th, 26th.
local function ordinal(n)
    local last, tens = n % 10, n % 100
    local suffix = 'th'
    if tens < 11 or tens > 13 then
        suffix = ({ 'st', 'nd', 'rd' })[last] or 'th'
    end
    return tostring(n) .. suffix
end

-- What a run of bullseyes pays, from the code: every streak count a reward
-- divides is paid, so one run can pay two.
local function streaks()
    local lines = {}
    for _, one in ipairs(play.streaks) do
        local paid = { '+' .. T.amount(one.lives) .. (one.lives == 1 and ' life' or ' lives'),
            '+' .. T.amount(one.points) .. ' points' }
        for _, item in ipairs(one.items) do paid[#paid + 1] = 'the {{ItemDisplay|' .. item .. '}} trophy' end
        lines[#lines + 1] = '* Every ' .. ordinal(one.every) .. ' bullseye in a row: ' ..
            mw.text.listToText(paid) .. '.'
    end
    return table.concat(lines, '\n') .. '\n* A run that is a multiple of more than one of these is paid each.'
end

function p.rings(frame)
    local notes = T.notes('Data:Minigames Notes')
    local rows, count = {}, #play.rings
    for _, one in ipairs(play.rings) do
        local where = one.ring == 1 and ' (outermost)' or (one.ring == count and ' (bullseye)' or '')
        rows[#rows + 1] = { key = tostring(one.ring), cells = {
            name = 'Ring ' .. one.ring .. where,
            points = '+' .. T.amount(one.points),
            stops = one.missesAfterHits and ('A miss after the ' .. ordinal(one.missesAfterHits) .. ' scoring hit')
                or 'Never',
        } }
    end
    return T.draw(frame, { name = 'rings', notes = notes, form = 'table', class = 'wikitable',
        caption = frame.args.caption or 'Darts Rings', rows = rows, columns = {
            { id = 'name', head = 'Ring' }, { id = 'points', head = 'Points' }, { id = 'stops', head = 'Stops Scoring' } } })
        .. '\n' .. frame:preprocess(streaks())
end

-- The code's angle, with the board straight ahead at 360 and downward positive,
-- as how far the wind blows up or down.
local function heading(degrees)
    local off = degrees - 360
    if off == 0 then return 'straight' end
    return T.amount(math.abs(off)) .. '° ' .. (off < 0 and 'up' or 'down')
end

function p.wind(frame)
    local rows = {}
    for _, one in ipairs(play.wind) do
        rows[#rows + 1] = { key = tostring(one.hits), cells = {
            hits = T.amount(one.hits),
            speed = T.amount(one.low) .. ' to ' .. T.amount(one.high) .. ' mph',
            direction = heading(one.fromDegrees) .. ' to ' .. heading(one.toDegrees),
        } }
    end
    local intro = 'The wind changes after every ' .. ordinal(play.windEvery) .. ' scoring hit. While it blows, ' ..
        'a change brings new wind ' .. T.amount(play.newWindChance * 100) .. '% of the time and calm otherwise; ' ..
        'a calm always gives way to new wind.\n'
    return intro .. T.draw(frame, { name = 'wind', form = 'table', class = 'wikitable',
        caption = frame.args.caption or 'Darts Wind', rows = rows, columns = {
            { id = 'hits', head = 'Scoring Hits' }, { id = 'speed', head = 'Wind Speed' },
            { id = 'direction', head = 'Direction' } } })
end

return p

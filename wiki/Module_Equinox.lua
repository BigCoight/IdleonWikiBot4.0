-- Draws the Equinox's dream upgrades and challenges from the data IdleonWikiBot
-- publishes.
--
-- The data lives at Module:Equinox/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Equinox Notes (see Template:TableNote).
--
-- p.upgrades     every dream upgrade: picture and name, description, unlocks
-- p.dreams       the dream clouds, numbered: challenge, reward
-- p.nightmares   the challenges after the dreams: challenge, reward
-- p.bar          what the bar takes to fill, by the upgrade levels bought
--
-- The game keeps dreams and nightmares in one list, and draws the challenges
-- from its position 36 (NIGHTMARES here, counting from 1) in its nightmare font.

local data = mw.loadJsonData('Module:Equinox/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

-- The first challenge drawn as a nightmare.
local NIGHTMARES = 37

local function reader()
    notes = notes or T.notes('Data:Equinox Notes')
    return notes
end

function p.upgrades(frame)
    local rows = {}
    for at, one in ipairs(data.upgrades) do
        rows[#rows + 1] = { key = one.name, cells = {
            upgrade = '[[File:Dream Upgrade ' .. at .. '.png|link=]]<br>' .. one.name,
            -- The Equinox font draws { as a plus sign; } is the level times perLevel.
            description = T.text(T.withoutTotals(one.text), { ['{'] = '+',
                ['}'] = one.perLevel and one.perLevel ~= 0 and T.perLevel(one.perLevel) or nil }), unlocks = '',
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = reader(), style = 'text-align:center',
        columns = { { id = 'upgrade', head = 'Upgrade' }, { id = 'description', head = 'Description' },
            { id = 'unlocks', head = 'Unlocks' } }, rows = rows })
end

function p.dreams(frame)
    local rows = {}
    for at, one in ipairs(data.challenges) do
        if at < NIGHTMARES then
            rows[#rows + 1] = { key = tostring(at), cells = {
                number = tostring(at), dream = T.text(one.text), reward = T.text(one.reward),
            } }
        end
    end
    return T.draw(frame, { name = 'dreams', notes = reader(),
        columns = { { id = 'number', head = '№' }, { id = 'dream', head = 'Dream' },
            { id = 'reward', head = 'Upgrade/Unlock' } }, rows = rows })
end

function p.nightmares(frame)
    local rows = {}
    for at, one in ipairs(data.challenges) do
        if at >= NIGHTMARES then
            rows[#rows + 1] = { key = tostring(at), cells = { nightmare = T.text(one.text), reward = T.text(one.reward) } }
        end
    end
    return T.draw(frame, { name = 'nightmares', notes = reader(),
        columns = { { id = 'nightmare', head = 'Nightmare' }, { id = 'reward', head = 'Upgrade/Unlock' } }, rows = rows })
end

function p.bar(frame)
    local rows = {}
    for _, one in ipairs(data.bar) do
        rows[#rows + 1] = { key = tostring(one.upgrades), cells = {
            upgrade = string.format('%d', one.upgrades), fill = T.amount(one.fill) } }
    end
    return T.draw(frame, { name = 'bar', notes = reader(), caption = frame.args.caption, rows = rows,
        columns = { { id = 'upgrade', head = 'Upgrade Number' }, { id = 'fill', head = 'Requirement' } } })
end

return p

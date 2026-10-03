-- Draws the Legend Talents from the data IdleonWikiBot publishes.
--
-- The data lives at Module:LegendTalents/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts
-- live on Data:Legend Talents Notes (see Template:TableNote).
--
-- p.talents  every talent: picture, name, description, most levels, and the
--            levels a Research Grid square adds to them

local data = mw.loadJsonData('Module:LegendTalents/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}

local function figure(value)
    return string.format('%.10g', value)
end

-- A Research Grid square's extra levels: `(+3)` with what adds them on hover.
local function extra(raised)
    local hover = 'Up to +' .. figure(raised.extra) .. ' from Research Grid ' .. raised.square .. ' (' .. raised.name ..
        ', +' .. figure(raised.perLevel) .. ' per level, max level ' .. figure(raised.maxLevel) .. ')'
    return ' {{Tooltip|' .. hover .. '|(+' .. figure(raised.extra) .. ')}}'
end

function p.talents(frame)
    local notes = T.notes('Data:Legend Talents Notes')
    local rows = {}
    for at, one in ipairs(data.talents) do
        -- { is the bonus, } the bonus as a multiplier, $ what the screen fills
        -- from the talent's level. A clause or sentence reporting the player's
        -- own figure is left out; a $ read from the player inside a sentence
        -- that states the bonus stays, as X.
        local fill = one.curve and { ['{'] = PerLevel.text(one.curve), ['}'] = PerLevel.text(one.curve, 'multi') } or {}
        if one.dollarCurve then fill['$'] = PerLevel.text(one.dollarCurve) end
        local text = one.text
        if one.dollarReadsSave then
            text = text:gsub(' for a total bonus speed of %$x', ''):gsub('%s*You currently get %$ daily guaranteed%.', '')
        end
        rows[#rows + 1] = { key = one.name, cells = {
            -- Pictures are numbered by the talent's place on the screen.
            image = '[[File:Legend Talent ' .. ((one.position or (at - 1)) + 1) .. '.png|link=]]',
            name = one.name,
            description = T.text(text, fill) ..
                (one.raisedBy and ('<br>Max Level increased by Research Grid ' .. one.raisedBy.square) or ''),
            max = T.amount(one.maxLevel) .. (one.raisedBy and extra(one.raisedBy) or ''),
        } }
    end
    return T.draw(frame, { name = 'talents', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'description', head = 'Description' }, { id = 'max', head = 'MaxLV' } }, rows = rows })
end

return p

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
local Autolink = require('Module:Autolink')

local p = {}

local function figure(value)
    return string.format('%.10g', value)
end

-- A Research Grid square's extra levels: `(+3)` with what adds them on hover,
-- linking to the square on the Research page's grid (its anchor, from the data).
-- The span is Template:Tooltip's, written here with `vertical-align: baseline`:
-- GameTable centres every span in a chip's value (it is meant for icons), which
-- would sit the text below the figure beside it.
local function extra(raised)
    local hover = 'Up to +' .. figure(raised.extra) .. ' from Research Grid ' .. raised.square .. ' (' .. raised.name ..
        ', +' .. figure(raised.perLevel) .. ' per level, max level ' .. figure(raised.maxLevel) .. ')'
    return ' <span class="simple-tooltip simple-tooltip-inline tooltipstered" ' ..
        'style="border-bottom: 0; vertical-align: baseline;" data-simple-tooltip="' ..
        mw.text.encode(hover) .. '">[[Research#' .. (raised.anchor or 'The Grid') .. '|(+' .. figure(raised.extra) .. ')]]</span>'
end

-- The notes reader as the table reads it, without the description of a row
-- the module writes from the note itself (a raised talent: the note's text with
-- the Research Grid line after it).
local function without(notes, written)
    return { problems = notes.problems, get = function(name, key)
        local note = notes.get(name, key)
        if not (note and written[key]) then return note end
        local kept = {}
        for field, value in pairs(note) do
            if field ~= 'description' then kept[field] = value end
        end
        return kept
    end }
end

function p.talents(frame)
    local notes = T.notes('Data:Legend Talents Notes')
    local written = {}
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
        -- The game's sentence with the wiki's links put in (Data:Autolink).
        local description = Autolink.text({ args = { T.text(text, fill) } })
        if one.raisedBy then
            -- A note's description stands for the game's text; the line follows either.
            local note = notes.get('talents', one.name) or {}
            if note.description and note.description ~= '' then
                description = note.description
                written[one.name] = true
            end
            description = description .. '<br>Max Level increased by [[Research#' ..
                (one.raisedBy.anchor or 'The Grid') .. '|Research Grid ' .. one.raisedBy.square .. ']]'
        end
        rows[#rows + 1] = { key = one.name, cells = {
            -- Pictures are numbered by the talent's place on the screen.
            image = '[[File:Legend Talent ' .. ((one.position or (at - 1)) + 1) .. '.png|link=]]',
            name = one.name,
            description = description,
            max = T.amount(one.maxLevel) .. (one.raisedBy and extra(one.raisedBy) or ''),
        } }
    end
    return T.draw(frame, { name = 'talents', notes = without(notes, written), caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'description', head = 'Description' }, { id = 'max', head = 'MaxLV' } }, rows = rows })
end

return p

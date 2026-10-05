-- Draws the stamps from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Stamps/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This module
-- is safe to edit -- it is presentation.
--
-- p.list  one category's stamps (type=Combat Stamp, Skills Stamp or Misc Stamp):
--         each stamp, its bonus by level with a level box, and where it comes from

local data = mw.loadJsonData('Module:Stamps/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')
local Sources = require('Module:ItemSources')

local p = {}

-- The stamp's text with its marks filled: `{` is the bonus at the level, `}` one
-- plus it in hundredths, as the game writes them.
local function bonus(one)
    if not one.curve then return T.text(one.text, {}) end
    return T.text(one.text, { ['{'] = PerLevel.text(one.curve), ['}'] = PerLevel.text(one.curve, 'multi') })
end

function p.list(frame)
    local kind = mw.text.trim(frame.args.type or '')
    local stamps = data.stamps[kind]
    if not stamps then
        return '<span class="error">Module:Stamps: no stamps of type ' .. mw.text.nowiki(kind) .. '</span>'
    end
    local asking = {}
    for _, one in ipairs(stamps) do asking[#asking + 1] = { internal = one.internal, name = one.name } end
    local said = Sources.bulk(asking)
    local rows = {}
    for _, one in ipairs(stamps) do
        rows[#rows + 1] = { key = one.name, cells = {
            name = '{{ItemDisplay|' .. one.name .. '}}',
            bonus = bonus(one),
            source = said[one.internal] or '',
        } }
    end
    return T.draw(frame, { name = kind, caption = frame.args.caption or (kind .. 's'), form = 'table',
        class = 'wikitable sortable mw-collapsible', rows = rows, columns = {
            { id = 'name', head = 'Name' }, { id = 'bonus', head = 'Bonus' }, { id = 'source', head = 'Source' } } })
end

return p

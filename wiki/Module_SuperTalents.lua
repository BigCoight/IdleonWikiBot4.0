-- Module:SuperTalents: lays out the tables of Module:SuperTalents/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- {{#invoke:SuperTalents|banned}}        every talent that cannot be made super, by its number.
-- {{#invoke:SuperTalents|needs_unlock}}  every talent that can be made super only after the unlock.
-- {{#invoke:SuperTalents|value|<field>}} one value of the unlock, for the article's own text:
--                                        upgradeName (the Royal Armory upgrade) or level.
-- {{#invoke:SuperTalents|count|<table>}} how many talents a table lists.

local T = require('Module:GameTable')

local SUBJECT = 'SuperTalents'

-- Where a talent links: its own page where the wiki has one, else its tab's
-- talents on the class's article (a special tab's on Special Talents); a talent
-- no tab lays out is named, not linked.
local function talentPage(row)
    local own = mw.title.new(row.name)
    if own and own.exists then return row.name end
    if not row.tab then return nil end
    return (row.special and 'Special Talents' or row.tab) .. '#' .. row.tab .. ' Talents'
end

-- A table of talents: each one's number, and its name linked as talentPage says.
local function talents(frame, name)
    local rows = {}
    for _, row in ipairs(T.rows(SUBJECT, name)) do
        local page = talentPage(row)
        rows[#rows + 1] = { key = tostring(row.id), cells = {
            id = tostring(row.id),
            name = page and ('[[' .. page .. '|' .. row.name .. ']]') or row.name,
        } }
    end
    return T.draw(frame, { name = name, class = 'wikitable mw-collapsible', caption = frame.args.caption,
        columns = { { id = 'id', head = 'No.', align = 'center' }, { id = 'name', head = 'Talent' } }, rows = rows })
end

local p = {}

function p.banned(frame) return talents(frame, 'banned') end

function p.needs_unlock(frame) return talents(frame, 'needs_unlock') end

-- One value of the unlock row, for the page's own text.
function p.value(frame)
    local unlock = T.values(SUBJECT, 'values').unlock[1]
    local held = unlock[mw.text.trim(frame.args[1] or '')]
    if held == nil then error('SuperTalents: no value ' .. (frame.args[1] or ''), 0) end
    return tostring(held)
end

-- How many talents a table lists.
function p.count(frame)
    return tostring(#T.rows(SUBJECT, mw.text.trim(frame.args[1] or '')))
end

return p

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

-- A talent: its number, and its name linked where its page exists (some numbers have no name).
local function talentColumns()
    return {
        { kind = 'plain', head = 'No.', field = 'id', align = 'center' },
        { kind = 'link', head = 'Talent', field = 'name', if_exists = true, empty = '' },
    }
end

local layout = {}

layout.banned = {
    class_name = 'wikitable mw-collapsible',
    columns = talentColumns(),
}

layout.needs_unlock = {
    class_name = 'wikitable mw-collapsible',
    columns = talentColumns(),
}

local p = T.subject(SUBJECT, layout)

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

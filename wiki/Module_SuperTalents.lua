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

-- A talent as a card, five to a row on a wide screen as the game lays out a
-- tab: its picture and its name, each linked to its card on its class's
-- article (a special tab's on Special Talents), what it does at each level
-- as the class pages write it, and the tab.
local function talentLayout()
    return {
        form = 'upgrade',
        across = 5,
        collapsible = false,
        columns = {
            { kind = 'picture', head = 'Image', id = 'image', field = 'picture', role = 'image', link = { field = 'link' } },
            { kind = 'link', head = 'Talent', id = 'name', field = 'name', to = { field = 'link' } },
            {
                kind = 'text', head = 'Description', id = 'description', field = 'description', role = 'long',
                fill = {
                    ['{'] = { kind = 'perLevel', field = 'curve' },
                    ['}'] = { kind = 'perLevel', field = 'secondCurve' },
                },
            },
            { kind = 'plain', head = 'Tab', id = 'tab', field = 'tab', chip = 'small' },
        },
    }
end

local p = T.subject(SUBJECT, { banned = talentLayout(), needs_unlock = talentLayout() })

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

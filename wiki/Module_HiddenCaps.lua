-- Module:HiddenCaps: lays out the table of Module:HiddenCaps/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how the
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- {{#invoke:HiddenCaps|caps}}               every bonus the game stops counting, a section per system
-- {{#invoke:HiddenCaps|caps|system=Cards}}  one system's

local T = require('Module:GameTable')
-- A bonus's name and words are drawn as every list of bonuses draws them.
local Bonuses = require('Module:Bonuses')

local layout = {}

layout.caps = {
    caption = 'Bonuses with a hidden cap',
    sections = {
        field = 'system',
        picker = true,
        intro = 'On [[{page}]].',
        count = '{n} capped',
        stack = true,
    },
    columns = {
        { head = 'Bonus', id = 'name', field = 'name',
            draw = function(row) return Bonuses.nameCell(row.name, row) end },
        { head = 'Effect', id = 'text', field = 'text',
            draw = function(row) return Bonuses.textCell(row) end },
        { kind = 'plain', head = 'Where it stops', id = 'cap', field = 'capNote' },
    },
}

return T.subject('HiddenCaps', layout)

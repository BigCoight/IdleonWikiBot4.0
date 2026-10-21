-- Module:PortalRequirements: lays out the tables of Module:PortalRequirements/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:PortalRequirements|<table>}}. The tables: world.

local T = require('Module:GameTable')

local layout = {}

layout.world = {
    template = 'PortalRequirementsTable/row',
    sections = {
        field = 'kind',
        level = 2,
        sep = [[

]],
        intro = '{{PortalRequirementsTable/head|title={kind_title}|collapsed={@collapsed}}}',
        outro = '|}',
    },
    columns = {
        { kind = 'plain', field = 'area' },
        {
            kind = 'list',
            field = 'targets',
            each = { kind = 'plain', field = 'target', noted = { note = 'name', table = 'targets', key = 'target' } },
            sep = ',',
        },
        { kind = 'plain', field = 'skillname' },
        { kind = 'plain', id = 'mobAmount', field = 'mob_amount' },
        { kind = 'plain', id = 'characters', field = 'characters' },
        { kind = 'plain', id = 'charactersTo', field = 'characters_to' },
        { kind = 'list', id = 'portalreqs', field = 'reqs', each = { kind = 'plain' }, sep = ',' },
        { kind = 'list', id = 'portalareas', field = 'leads', each = { kind = 'plain' }, sep = ',' },
    },
}

return T.subject('PortalRequirements', layout)
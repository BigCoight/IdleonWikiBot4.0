-- Module:Research: lays out the tables of Module:Research/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Research|<table>}}. The tables: observations, observationColours, postyNotes, shapes, grid, lenses.

local T = require('Module:GameTable')
local MaxLevel = require('Module:Max Level')

local layout = {}

layout.observations = {
    caption = 'List of Observations',
    columns = {
        { kind = 'picture', head = 'Observation', id = 'name', field = 'name_file', size = 40, name = 'name' },
        { kind = 'amount', head = 'Research level required', id = 'level', field = 'study_level_requirement' },
        { kind = 'amount', head = 'Roll required', id = 'roll', field = 'roll_requirement' },
        { kind = 'text', head = 'Location Hint', id = 'hint', field = 'description' },
        { kind = 'area', head = 'Location Found', id = 'found', field = 'found_on' },
    },
}

layout.observationColours = {
    caption = 'Observation Colours',
    view = 'cards only',
    across = 6,
    title = 'level',
    columns = {
        { kind = 'plain', head = 'Level', id = 'level', field = 'shownLevel' },
        { kind = 'swatch', head = 'Colour', id = 'colour', field = 'hex', card = 'fields',
            ['then'] = { { kind = 'plain', field = 'hex', before = ' ' } } },
    },
}

layout.postyNotes = {
    caption = 'Posty Notes',
    columns = {
        { kind = 'picture', head = 'Posty Note', id = 'image', field = 'image_file', size = 80 },
        { kind = 'text', head = 'Description', id = 'description', field = 'description' },
        { kind = 'amount', head = 'Level unlocked', id = 'level', field = 'research_level', empty = '' },
    },
}

layout.shapes = {
    caption = 'Shapes',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file', size = 40 },
        { kind = 'plain', head = 'Shape', id = 'name', field = 'name' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            -- The line the screen writes under the shape picked.
            field = 'screen_text',
        },
    },
}

layout.grid = {
    caption = 'The Grid',
    board = true,
    id = 'research-grid',
    row = 'grid_row',
    column = 'grid_column',
    label = 'grid_label',
    compact = true,
    level_box = { name = 'grid_box', max = 'maxLevel', parts = 2 },
    body = {
        { kind = 'plain', field = 'name', before = "'''", after = "''' " },
        {
            kind = 'text',
            field = 'text',
            italic = true,
            bold_fills = true,
            marks = '|',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'curve' },
                ['}'] = { kind = 'perLevel', field = 'curve', form = 'multi' },
                ['|'] = { kind = 'perLevel', field = 'one_per_level' },
                ['$'] = { kind = 'perLevel', field = 'dollar' },
            },
        },
        { kind = 'list', field = 'explain', each = { kind = 'plain', small = true }, sep = '<br>' },
        { kind = 'amount', field = 'maxLevel', before = "'''Max LV:''' ", small = true },
    },
}

layout.lenses = {
    caption = 'Lenses',
    columns = {
        {
            kind = 'picture',
            head = 'Lens',
            id = 'lens',
            field = 'lens_file',
            size = 40,
            link = false,
            name = 'name',
            sep = '',
        },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'description',
            fill = { ['{'] = { kind = 'number', field = 'lens_fill' } },
            -- What gives the lens, folded under its text.
            under = { { kind = 'plain', field = 'name', draw = function(row)
                return MaxLevel.folded('Research', row.name, row.name .. ' Sources', 'Total')
            end } },
        },
    },
}

return T.subject('Research', layout)

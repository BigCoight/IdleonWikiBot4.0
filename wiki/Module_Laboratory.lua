-- Module:Laboratory: lays out the tables of Module:Laboratory/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Laboratory|<table>}}. The tables: nodes, jewels, chips.

local T = require('Module:GameTable')

local layout = {}

layout.nodes = {
    caption = 'Nodes',
    collapsible = true,
    columns = {
        { kind = 'picture', head = 'Image ', id = 'image', field = 'image_file', cell = { field = 'anchor' } },
        { kind = 'plain', head = 'Name', id = 'name', field = 'name', bold = true },
        {
            kind = 'text',
            head = ' Effect',
            id = 'effect',
            field = 'text',
            without_totals = true,
            under = { { kind = 'plain', noted = { note = 'after' } } },
            -- The bubbles No Bubble Left Behind levels, from the code that picks them.
            draw = function(row, drawn)
                if not row.bubbles_most then return drawn end
                return drawn .. '<br><small>' .. row.bubbles_least .. ' to ' .. row.bubbles_most
                    .. ' bubbles a day: the lowest at level ' .. row.least_level .. ' or more, below level '
                    .. '{{Numdisplay|' .. row.below_level .. '}}, among the first ' .. row.first_bubbles
                    .. ' of each cauldron (' .. row.wide_bubbles .. ' on a {{Chancedisplay|' .. row.wide_chance
                    .. '}} roll with the atom bonus)</small>'
            end,
        },
    },
}

-- The headings of effect were computed from the data: read them from T.values.
layout.jewels = {
    caption = 'Jewel Table',
    collapsible = true,
    columns = {
        {
            kind = 'template',
            head = 'Image',
            id = 'picture',
            role = 'image',
            cell = { field = 'anchor' },
            template = 'Icons',
            args = { 'Console Jewel {name}' },
            named = {},
        },
        { kind = 'plain', head = "style='width: 20%;' |Name", id = 'name', field = 'name', bold = true },
        { kind = 'text', head = { value = 'effect_head' }, id = 'effect', field = 'effect_text' },
        {
            kind = 'choose',
            head = "style='width: 23%;' |Jewel Spinner Cost",
            id = 'cost',
            by = { field = 'cost_kind' },
            kinds = {
                unlocked = {
                    kind = 'plain',
                    field = 'unlocked_by',
                    before = 'Unlocked by the [[Arcane Cultist#The Tesseract|Tesseract]] upgrade ',
                },
                cost = {
                    kind = 'item',
                    field = 'item',
                    quantity = { kind = 'amount', field = 'item_amount' },
                    ['then'] = {
                        {
                            kind = 'amount',
                            field = 'meal_amount',
                            before = '<br>',
                            after = 'x ',
                            ['then'] = {
                                {
                                    kind = 'template',
                                    id = 'icons',
                                    noted = {
                                        note = 'name',
                                        table = 'meals',
                                        key = 'meal',
                                        page = 'Data:Cooking Notes',
                                    },
                                    template = 'Icons',
                                    args = { '{meal}', '32', 'Cooking#Meals' },
                                    named = { text = '{meal}' },
                                },
                            },
                        },
                        {
                            kind = 'amount',
                            field = 'spice_amount',
                            before = '<br>',
                            after = 'x ',
                            ['then'] = {
                                {
                                    kind = 'plain',
                                    field = 'spice_default',
                                    noted = {
                                        note = 'territory',
                                        table = 'territories',
                                        key = 'spice_territory',
                                        format = '{{Spice|{}}}',
                                        page = 'Data:Breeding Notes',
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
        {
            kind = 'choose',
            head = 'Next Available',
            id = 'next',
            by = { field = 'cost_kind' },
            kinds = {
                unlocked = { kind = 'plain', field = 'no_date' },
                cost = {
                    kind = 'template',
                    id = 'rotation',
                    template = '#invoke:Lab Rotation',
                    args = { 'when', '{name}' },
                    named = {},
                },
            },
        },
    },
}

layout.chips = {
    caption = 'Chip Table',
    collapsible = true,
    columns = {
        {
            kind = 'template',
            head = 'Image',
            id = 'picture',
            role = 'image',
            cell = { field = 'anchor' },
            template = 'Icons',
            args = { 'Lab - {name}' },
            named = {},
        },
        { kind = 'plain', head = "style='width: 17%;' | Name", id = 'name', field = 'name', bold = true },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['{'] = { kind = 'number', field = 'value' },
                ['}'] = { kind = 'number', field = 'value', scale = 0.01, offset = 1 },
                ['#'] = '',
            },
            under = {
                { kind = 'plain', noted = { note = 'after' } },
                { kind = 'plain', field = 'capNote', small = true, italic = true },
            },
        },
        {
            kind = 'choose',
            head = "style='width: 23%;' |Repository Cost",
            id = 'cost',
            by = { field = 'cost_kind' },
            kinds = {
                unlocked = {
                    kind = 'plain',
                    field = 'unlocked_by',
                    before = 'Unlocked by the [[Arcane Cultist#The Tesseract|Tesseract]] upgrade ',
                },
                cost = {
                    kind = 'item',
                    field = 'item',
                    quantity = { kind = 'amount', field = 'item_amount' },
                    ['then'] = {
                        {
                            kind = 'amount',
                            field = 'meal_amount',
                            before = '<br>',
                            after = 'x ',
                            ['then'] = {
                                {
                                    kind = 'template',
                                    id = 'icons',
                                    noted = {
                                        note = 'name',
                                        table = 'meals',
                                        key = 'meal',
                                        page = 'Data:Cooking Notes',
                                    },
                                    template = 'Icons',
                                    args = { '{meal}', '32', 'Cooking#Meals' },
                                    named = { text = '{meal}' },
                                },
                            },
                        },
                        {
                            kind = 'amount',
                            field = 'spice_amount',
                            before = '<br>',
                            after = 'x ',
                            ['then'] = {
                                {
                                    kind = 'plain',
                                    field = 'spice_default',
                                    noted = {
                                        note = 'territory',
                                        table = 'territories',
                                        key = 'spice_territory',
                                        format = '{{Spice|{}}}',
                                        page = 'Data:Breeding Notes',
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
        {
            kind = 'choose',
            head = 'Next Available',
            id = 'next',
            by = { field = 'cost_kind' },
            kinds = {
                unlocked = { kind = 'plain', field = 'no_date' },
                cost = {
                    kind = 'template',
                    id = 'rotation',
                    template = '#invoke:Lab Rotation',
                    args = { 'when', '{name}' },
                    named = {},
                },
            },
        },
    },
}

local p = T.subject('Laboratory', layout)

-- The module's own functions, drawing no table of the data page.
-- A ring centred on (x, y): `range` is its radius.
local function ring(root, x, y, range, border, title)
    root:tag('div')
        :attr('title', title)
        :css({ position = 'absolute', left = (x - range) .. 'px', top = (y - range) .. 'px',
               width = (2 * range) .. 'px', height = (2 * range) .. 'px', ['box-sizing'] = 'border-box',
               border = border, ['border-radius'] = '50%', ['z-index'] = 1 })
end

-- One node or jewel: its picture centred on (x, y), named on hover, linking to its row.
local function icon(root, one, half)
    root:tag('div')
        :css({ position = 'absolute', left = (one.x - half) .. 'px', top = (one.y - half) .. 'px',
               ['line-height'] = '0', ['z-index'] = 2 })
        :wikitext('[[File:' .. one.file .. '|link=Laboratory#' .. one.name .. '|' .. one.name .. ']]')
end

function p.board(frame)
    local board = T.values('Laboratory', 'board')
    local root = mw.html.create('div')
        :css({ position = 'relative', width = board.width .. 'px', height = board.height .. 'px',
               ['max-width'] = 'none' })
    root:tag('span')
        :css({ position = 'absolute', left = '0px', top = '0px', ['z-index'] = 0 })
        :wikitext('[[File:' .. board.background .. '|' .. board.width .. 'x' .. board.height .. 'px|link=]]')
    root:tag('div')
        :attr('title', 'Prism')
        :css({ position = 'absolute', left = board.prism.x .. 'px', top = board.prism.y .. 'px',
               ['line-height'] = '0', ['z-index'] = 2 })
        :wikitext('[[File:' .. board.prism.file .. '|link=|Prism]]')
    for _, list in ipairs({ { T.values('Laboratory', 'board').nodes, board.nodeHalf }, { T.values('Laboratory', 'board').jewels, board.jewelHalf } }) do
        for _, one in ipairs(list[1]) do
            -- A fixed connection range, the same whatever bonuses connect further.
            if one.fixed then
                ring(root, one.x, one.y, one.range, '2px dashed rgba(255, 255, 255, 0.85)',
                    one.name .. ': connection range ' .. one.range .. ' px, fixed')
            end
            if one.name == board.ring.jewel then
                ring(root, one.x, one.y, board.ring.radius, board.ring.width .. 'px solid ' .. board.ring.colour,
                    one.name .. ': ' .. board.ring.radius .. ' px')
            end
            icon(root, one, list[2])
        end
    end
    return '<div style="overflow-x:auto; max-width:100%;">' .. tostring(root) .. '</div>'
end

return p
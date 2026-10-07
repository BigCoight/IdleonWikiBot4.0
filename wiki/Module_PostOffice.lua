-- Module:PostOffice: lays out the tables of Module:PostOffice/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:PostOffice|<table>}}. The tables: streaks, laterStreaks, boxes, orders, rewards, calculator.

local T = require('Module:GameTable')

local layout = {}

layout.streaks = {
    caption = 'Order Streaks',
    form = 'table',
    style = 'text-align: center; min-width:50%',
    at_level = {
        name = 'streaks',
        label = 'Streak',
        least = 0,
        outputs = { { 'Extra Boxes', { value = 'extra_boxes' } } },
    },
    columns = {
        { kind = 'plain', head = 'Streak', id = 'what', field = 'what', bold = true },
        {
            kind = 'spread',
            id = 'streak',
            field = 'streaks',
            align = 'center',
            each = { kind = 'amount', field = 'boxes', before = '+' },
            heads = { value = 'streak_heads' },
        },
    },
}

layout.laterStreaks = {
    caption = 'Order Streaks',
    form = 'table',
    style = 'text-align: center; min-width:50%',
    columns = {
        { kind = 'plain', head = 'Streak', id = 'what', field = 'what', bold = true },
        {
            kind = 'spread',
            id = 'streak',
            field = 'streaks',
            align = 'center',
            each = { kind = 'amount', field = 'boxes', before = '+' },
            heads = { value = 'streak_heads' },
        },
    },
}

layout.boxes = {
    collapsible = true,
    sortable = true,
    max_level = 'most',
    caption_anchor = true,
    placeholder = 'Boxes',
    style = 'width:100%;',
    columns = {
        {
            kind = 'picture',
            head = 'Image',
            id = 'image',
            field = 'image_file',
            noted = { note = 'picture', format = '{}.png' },
            size = 50,
            link = false,
        },
        { kind = 'link', head = 'Name', id = 'name', field = 'name', to = { field = 'calculator' } },
        {
            kind = 'spread',
            id = 'bonus',
            field = 'bonuses',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    fill = {
                        kind = 'perLevel',
                        field = 'fill',
                        before = '+',
                        after = { field = 'tail' },
                        under = {
                            {
                                kind = 'amount',
                                field = 'at_most',
                                before = { field = 'most_before' },
                                small = true,
                            },
                        },
                    },
                    plain = { kind = 'amount', field = 'at_most', before = '+', after = { field = 'tail' } },
                },
            },
            heads = { 'Bonus 1', 'Bonus 2', 'Bonus 3' },
        },
        { kind = 'amount', head = 'Maximum Boxes', id = 'most', field = 'most' },
    },
}

layout.orders = {
    caption = 'Orders',
    collapsed = true,
    sortable = true,
    columns = {
        { kind = 'item', head = 'Item', id = 'item', field = 'item' },
        {
            kind = 'amount',
            head = 'Base Amount',
            id = 'base',
            field = 'base',
            cell = 'style="text-align:center;"',
        },
    },
}

layout.rewards = {
    caption = 'Rewards',
    collapsed = true,
    sortable = true,
    columns = {
        { kind = 'item', head = 'Item', id = 'item', field = 'item' },
        {
            kind = 'amount',
            head = 'Base Amount',
            id = 'quantity',
            field = 'quantity',
            cell = 'style="text-align:center;"',
        },
        {
            kind = 'chance',
            head = "{{Tooltip|The chance one pick lands on this reward once every reward is on offer, counted from the game's own pick.|Chance|symbol=?|nocolor=y}}",
            id = 'chance',
            field = 'chance',
        },
        {
            kind = 'amount',
            head = '{{Tooltip|Some items cannot be rolled until a minimum number of shipments have been completed.|Min Ship #|symbol=?|nocolor=y}}',
            id = 'least',
            field = 'least',
        },
    },
}

layout.calculator = {
    template = 'Boxdata',
    row_sep = [[


]],
    columns = {
        { kind = 'plain', field = 'name' },
        {
            kind = 'plain',
            id = 'fileName',
            field = 'no_file',
            empty = '',
            noted = { note = 'picture', table = 'boxes', key = 'name' },
        },
        { kind = 'plain', field = 'max' },
        { kind = 'plain', field = 'textArr1' },
        { kind = 'plain', field = 'form1' },
        { kind = 'plain', field = 'x1' },
        { kind = 'plain', field = 'x2' },
        { kind = 'plain', field = 'textArr2' },
        { kind = 'plain', field = 'form2' },
        { kind = 'plain', field = 'y1' },
        { kind = 'plain', field = 'y2' },
        { kind = 'plain', field = 'offset2' },
        { kind = 'plain', field = 'textArr3' },
        { kind = 'plain', field = 'form3' },
        { kind = 'plain', field = 'z1' },
        { kind = 'plain', field = 'z2' },
        { kind = 'plain', field = 'offset3' },
    },
}

return T.subject('PostOffice', layout)

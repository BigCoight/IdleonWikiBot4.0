-- Module:EventShop: lays out the tables of Module:EventShop/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:EventShop|<table>}}. The tables: shop.

local T = require('Module:GameTable')

local layout = {}

layout.shop = {
    caption = 'Event Shop',
    -- Cards by default: the upgrade on top, its description, its sources, then
    -- the price at the card's foot.
    view = 'cards',
    columns = {
        {
            kind = 'picture',
            head = 'Upgrade',
            id = 'upgrade',
            field = 'upgrade_file',
            noted = { note = 'image' },
            size = 40,
            name = 'name',
            card = 'head',
        },
        {
            kind = 'amount',
            head = '{{Icons|Event Point|18}} Price',
            id = 'price',
            field = 'price',
            card = 'foot',
            ['then'] = {
                {
                    kind = 'list',
                    field = 'past',
                    before = ' {{Tooltip|Sold for ',
                    after = '|*}}',
                    each = {
                        kind = 'amount',
                        field = 'price',
                        after = ' in ',
                        ['then'] = { { kind = 'plain', field = 'editions' } },
                    },
                    sep = '; ',
                },
            },
        },
        {
            kind = 'text',
            head = 'Description',
            id = 'description',
            field = 'description',
            card = 'body',
            ['then'] = { { kind = 'plain', before = "<br>''", after = "''", noted = { note = 'also' } } },
        },
        {
            kind = 'list',
            head = 'Source',
            id = 'source',
            field = 'sources',
            card = 'fields',
            each = {
                kind = 'link',
                field = 'edition',
                to = { field = 'page' },
                ['then'] = { { kind = 'plain', field = 'as_name', before = ' (as ', after = ')' } },
            },
            sep = ', ',
        },
    },
}

return T.subject('EventShop', layout)

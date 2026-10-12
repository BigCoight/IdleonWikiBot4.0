-- Module:Vendors: lays out the tables of Module:Vendors/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Vendors|<table>}}. The tables: shop.

local T = require('Module:GameTable')

local layout = {}

layout.shop = {
    caption = 'Vendors',
    sections = {
        field = 'shop',
        level = 2,
        sep = [[


]],
        picker = true,
        image = '{vendor_file}',
        count = '{n} items',
    },
    columns = {
        { kind = 'number', head = 'No.', id = 'number', field = 'number' },
        { kind = 'item', head = 'Item', id = 'item', field = 'item' },
        { kind = 'coins', head = 'Buy Price', id = 'price', field = 'price', format = '%.0f' },
        { kind = 'number', head = 'Daily Stock', id = 'stock', field = 'stock', commas = true },
    },
}

return T.subject('Vendors', layout)

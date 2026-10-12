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
    form = 'table',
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

local p = T.subject('Vendors', layout)

-- The shops also fill Cargo's VendorItems table, a row per item, which item
-- pages read (their infobox's shop table, Module:SourcesQuery): stored when
-- the page drawing the shops is saved.
local draw = p.shop

-- A whole number written out in full from its 15 significant figures, as the
-- game's data writes it (4e32 is 4 and 32 zeros, not the double's own digits).
local function whole(value)
    local mantissa, exponent = string.format('%.15g', value):match('^([%d%.]+)e%+?(%d+)$')
    if not mantissa then return string.format('%.0f', value) end
    local digits = mantissa:gsub('%.', '')
    local point = mantissa:find('.', 1, true)
    return digits .. string.rep('0', tonumber(exponent) - (point and (#mantissa - point) or 0))
end
function p.shop(frame)
    for _, row in ipairs(T.rows('Vendors', 'shop', frame.args)) do
        -- The table is the parser function's first, unnamed argument.
        local stored = { '_table=VendorItems', OrderNumber = string.format('%d', row.number), Item = row.item,
            Vendor = row.shop, Stock = string.format('%d', row.stock) }
        if row.price then stored.Price = whole(row.price) end
        frame:callParserFunction('#cargo_store', stored)
    end
    return draw(frame)
end

return p
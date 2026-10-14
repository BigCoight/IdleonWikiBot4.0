-- Module:PetMart: lays out the tables of Module:PetMart/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:PetMart|<table>}}. The tables: offer, pool, stats, discounts, bundles.

local T = require('Module:GameTable')

local layout = {}

layout.offer = {
    caption = 'Shop Day {day} ({date})',
    columns = {
        { kind = 'picture', head = 'Pet', id = 'picture', field = 'picture_file', size = 60, name = 'name' },
        {
            kind = 'number',
            head = 'Price',
            id = 'price',
            field = 'price',
            after = 'x {{ItemDisplay|Pet Crystal}}',
            commas = true,
            under = { { kind = 'number', field = 'was', before = '<s>', after = '</s>', empty = '', commas = true } },
        },
        {
            kind = 'amount',
            head = 'Discount',
            id = 'discount',
            field = 'discount',
            after = '% off',
            empty = '',
        },
    },
}

layout.pool = {
    caption = 'Offered Since {since}',
    form = 'table',
    sortable = true,
    columns = {
        { kind = 'picture', head = 'Pet', id = 'picture', field = 'picture_file', size = 40, name = 'name' },
        {
            kind = 'number',
            head = 'Full Price',
            id = 'base',
            field = 'base',
            after = 'x {{ItemDisplay|Pet Crystal}}',
            commas = true,
        },
        { kind = 'plain', head = 'First Seen', id = 'first', field = 'first' },
    },
}

layout.stats = {
    caption = '{days} Recorded Days',
    form = 'table',
    sortable = true,
    columns = {
        { kind = 'picture', head = 'Pet', id = 'picture', field = 'picture_file', size = 40, name = 'name' },
        { kind = 'number', head = 'Full Price', id = 'base', field = 'base', commas = true },
        { kind = 'amount', head = 'Days Seen', id = 'seen', field = 'seen' },
        { kind = 'chance', head = 'Share of Days', id = 'share', field = 'share' },
        { kind = 'amount', head = 'Discounted', id = 'discounted', field = 'discounted' },
        {
            kind = 'amount',
            head = 'Deepest Discount',
            id = 'deepest',
            field = 'deepest',
            after = '% off',
            empty = '&mdash;',
        },
        { kind = 'plain', head = 'Last Seen', id = 'last', field = 'last' },
        { kind = 'amount', head = 'Mean Gap', id = 'mean_gap', field = 'mean_gap', empty = '&mdash;' },
        {
            kind = 'amount',
            head = 'Longest Gap',
            id = 'longest_gap',
            field = 'longest_gap',
            empty = '&mdash;',
        },
    },
}

layout.discounts = {
    caption = 'Discounts',
    form = 'table',
    columns = {
        { kind = 'amount', head = 'Discount', id = 'discount', field = 'discount', after = '% off' },
        { kind = 'amount', head = 'Times', id = 'times', field = 'times' },
        { kind = 'chance', head = 'Share of Offers', id = 'share', field = 'share' },
    },
}

layout.bundles = {
    caption = 'Pet Mart Bundles',
    sortable = true,
    columns = {
        { kind = 'plain', head = 'Bundle', id = 'bundle', field = 'bundle' },
        { kind = 'picture', head = 'Pet', id = 'picture', field = 'picture_file', size = 60, name = 'pet' },
        { kind = 'amount', head = 'Offer Order', id = 'offered', field = 'offered', empty = '&mdash;' },
        { kind = 'amount', head = 'Gems', id = 'gems', field = 'gems', after = 'x {{ItemDisplay|Gem}}' },
        {
            kind = 'amount',
            head = 'Pet Crystals',
            id = 'crystals',
            field = 'crystals',
            after = 'x {{ItemDisplay|Pet Crystal}}',
        },
        { kind = 'number', head = 'Price', id = 'price', field = 'price', before = '$', format = '%.2f' },
    },
}

local module = T.subject('PetMart', layout)

-- One of a table's values, for an article's text: {{#invoke:PetMart|value|offer|slots}}.
-- A list is joined with commas.
function module.value(frame)
    local value = T.values('PetMart', frame.args[1])[frame.args[2]]
    if type(value) == 'table' then
        local parts = {}
        for _, one in ipairs(value) do parts[#parts + 1] = tostring(one) end
        return mw.text.listToText(parts)
    end
    return value == nil and '' or tostring(value)
end

-- Each companion's share of the recorded days as a bar, highest first:
-- {{#invoke:PetMart|bars|mart=Pet Mart}}. Draws nothing until the history
-- holds the stats table's graphFrom days.
function module.bars(frame)
    local values = T.values('PetMart', 'stats')
    if (values.days or 0) < (values.graphFrom or math.huge) then
        return ''
    end
    local rows = {}
    for _, row in ipairs(T.rows('PetMart', 'stats', frame.args)) do rows[#rows + 1] = row end
    table.sort(rows, function(a, b)
        if a.share ~= b.share then return a.share > b.share end
        return a.name < b.name
    end)
    local top = rows[1] and rows[1].share or 1
    local out = { '<table class="wikitable gt-bars"><tr><th>Pet</th><th>Share of Days</th></tr>' }
    for _, row in ipairs(rows) do
        out[#out + 1] = string.format(
            '<tr><td>%s</td><td style="min-width:12em"><div style="display:flex;align-items:center;gap:6px">'
                .. '<div style="height:1em;width:%.1f%%;background:var(--accent-1)"></div>'
                .. '<span>{{Chancedisplay|%s}}</span></div></td></tr>',
            row.name, row.share / top * 80, string.format('%.6f', row.share))
    end
    out[#out + 1] = '</table>'
    return frame:preprocess(table.concat(out))
end

return module
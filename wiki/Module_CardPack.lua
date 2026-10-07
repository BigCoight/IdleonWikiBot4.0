-- Module:CardPack: lays out the tables of Module:CardPack/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:CardPack|<table>}}. The tables: odds, sets, bosses.

local T = require('Module:GameTable')

local layout = {}

layout.odds = {
    caption = 'Card Odds',
    collapsed = true,
    footer_form = 'small',
    footer = 'Rates for a new account; they change with {depends}.',
    columns = {
        { kind = 'item', head = 'Card', id = 'card', field = 'card' },
        { kind = 'chance', head = 'Rate', id = 'rate', field = 'chance' },
        {
            kind = 'list',
            head = '{{Tooltip|A pull gives one of these amounts of the card, as often as the shares say. The larger amounts are whole star tiers.|Cards given ({shares})|symbol=?|nocolor=y}}',
            id = 'given',
            field = 'given',
            each = { kind = 'amount', field = 'cards', empty = '&mdash;' },
            sep = ' / ',
        },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

layout.sets = {
    columns = {
        {
            kind = 'picture',
            head = 'Img',
            id = 'image',
            field = 'image_file',
            params = 'alt=|frameless',
            link = false,
        },
        { kind = 'plain', head = 'Card Set', id = 'set', field = 'set_name' },
        {
            kind = 'spread',
            id = 'pack',
            field = 'shares',
            each = { kind = 'chance', field = 'chance' },
            heads = { value = 'pack_heads' },
        },
    },
}

layout.bosses = {
    columns = {
        { kind = 'item', head = 'Card', id = 'card', field = 'card' },
        {
            kind = 'spread',
            id = 'pack',
            field = 'shares',
            each = { kind = 'chance', field = 'chance' },
            heads = { value = 'pack_heads' },
        },
    },
}

return T.subject('CardPack', layout)

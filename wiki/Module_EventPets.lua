-- Module:EventPets: lays out the tables of Module:EventPets/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:EventPets|<table>}}. The tables: gambles.
-- An event page draws its own edition's: {{#invoke:EventPets|gambles|edition=Giftmas 2025}}.

local T = require('Module:GameTable')

local layout = {}

layout.gambles = {
    caption = 'Event Pet',
    form = 'table',
    columns = {
        { kind = 'link', head = 'Pet', id = 'pet', field = 'pet', to = 'Pets', noted = { note = 'pet' } },
        { kind = 'amount', head = 'Cost per Try', id = 'cost', field = 'cost', after = ' [[Pet Crystal]]s' },
        { kind = 'number', head = 'Crystals Held to Open', id = 'least', field = 'least', commas = true, empty = '&mdash;' },
        { kind = 'chance', head = 'Odds, First Try', id = 'first', field = 'first_chance' },
        { kind = 'chance', head = 'Odds, Last Try Before the Guarantee', id = 'last', field = 'last_chance' },
        { kind = 'amount', head = 'Guaranteed on Try', id = 'sure', field = 'sure' },
        {
            kind = 'plain', head = 'Tries Carry to the Next Event', id = 'carries', field = 'kind',
            draw = function(row) return row.carries and 'Yes' or 'No' end,
        },
    },
}

return T.subject('EventPets', layout)

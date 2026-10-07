-- Module:Forging: lays out the tables of Module:Forging/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Forging|<table>}}. The tables: cards, multipliers, chances.

local T = require('Module:GameTable')

local layout = {}

layout.cards = {
    caption = 'Card Tabs',
    after_tables = { 'multipliers', 'chances' },
    after_sep = [[

]],
    columns = {
        { kind = 'plain', head = 'Tab', id = 'tab', field = 'tab' },
        { kind = 'plain', head = 'Slots', id = 'slots', field = 'slots' },
        { kind = 'item', head = 'Card', id = 'card', field = 'card' },
        { kind = 'number', head = 'Roll', id = 'roll', field = 'roll', before = '1 to ', commas = true },
    },
}

layout.multipliers = {
    caption = 'Card Multipliers',
    columns = {
        { kind = 'plain', head = 'Puff Puff Go level', id = 'level', field = 'levels' },
        {
            kind = 'template',
            head = 'Multiplier',
            id = 'multiplier',
            before = '&times;',
            template = 'Numdisplay',
            args = { '{multiplier}' },
            named = {},
        },
    },
}

layout.chances = {
    caption = 'Card Chances',
    form = 'table',
    head = false,
    style = 'text-align:center',
    head_rows = { value = 'head_rows' },
    columns = {
        {
            kind = 'choose',
            id = 'bars',
            by = { field = 'row_kind' },
            kinds = {
                example = {
                    kind = 'template',
                    id = 'numdisplay',
                    template = 'Numdisplay',
                    args = { '{bars_text}' },
                    named = {},
                },
                certain = { kind = 'plain', field = 'bars_text', bold = true },
            },
        },
        {
            kind = 'spread',
            id = 'r',
            field = 'cells',
            each = {
                kind = 'choose',
                by = { field = 'kind' },
                kinds = {
                    certain = { kind = 'plain', field = 'text' },
                    none = { kind = 'plain', field = 'text' },
                    chance = {
                        kind = 'template',
                        id = 'chancedisplay',
                        template = 'Chancedisplay',
                        args = { '{text}' },
                        named = {},
                    },
                    bars = { kind = 'number', field = 'bars', commas = true },
                },
            },
            heads = { value = 'r_heads' },
        },
    },
}

local p = T.subject('Forging', layout)

-- The rule's numbers a sentence writes: {{#invoke:Forging|value|exponent}}, one
-- of moreThanBars, fewestBars, exponent, perLevel, maxLevel, maxBonus.
local data = mw.loadJsonData('Module:Forging/data.json')
local VALUES = {
    moreThanBars = true, fewestBars = true, exponent = true,
    perLevel = true, maxLevel = true, maxBonus = true,
}

function p.value(frame)
    local name = frame.args[1] or ''
    local cards = data.cards
    if not VALUES[name] or not cards or cards[name] == nil then
        return '<span class="error">Module:Forging: no value ' .. mw.text.nowiki(name) .. '</span>'
    end
    return frame:preprocess('{{Numdisplay|' .. string.format('%.10g', cards[name]) .. '}}')
end

return p

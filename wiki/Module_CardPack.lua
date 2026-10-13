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

-- The words for a test's comparison.
local SAYS = { ['<'] = 'below', ['>'] = 'above', ['<='] = 'at most', ['>='] = 'at least', ['=='] = '', ['!='] = 'not' }

-- One test of the player's state: a card's level, or an account value (by its name where the game's is known).
local function test(atom)
    local says = SAYS[atom.op] or atom.op
    if atom.card then
        return 'the {{ItemDisplay|' .. atom.card .. ' Card}} at level ' .. says .. ' ' .. atom.level
    end
    if atom.account then
        return (atom.name or ('account value ' .. atom.account)) .. ' ' .. says .. ' '
            .. mw.getContentLanguage():formatNum(atom.value)
    end
    return atom.code or ''
end

-- A card's rate under each player state its outcomes test, one line each.
local function states(list)
    local lines = {}
    for _, one in ipairs(list or {}) do
        local tests = {}
        for _, atom in ipairs(one.when) do tests[#tests + 1] = test(atom) end
        lines[#lines + 1] = '<br><small>' .. string.format('%.3g', one.chance * 100) .. '% with '
            .. mw.text.listToText(tests) .. '</small>'
    end
    return table.concat(lines)
end

layout.odds = {
    caption = 'Card Odds',
    collapsed = true,
    footer_form = 'small',
    footer = 'Rates for a new account; they change with {depends}.',
    columns = {
        { kind = 'item', head = 'Card', id = 'card', field = 'card' },
        { kind = 'chance', head = 'Rate', id = 'rate', field = 'chance', draw = function(row, drawn)
            return drawn .. states(row.states)
        end },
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
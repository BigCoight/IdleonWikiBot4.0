-- Module:Leaderboards: lays out the tables of Module:Leaderboards/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Leaderboards|<table>}}. The tables: latest, players, history; boards draws every board; graph the first-place score by day.

local T = require('Module:GameTable')

local layout = {}

layout.latest = {
    form = 'table',
    caption = '{board_name}, Day {day}',
    columns = {
        { kind = 'amount', head = 'Place', id = 'place', field = 'place' },
        { kind = 'plain', head = 'Player', id = 'name', field = 'name' },
        { kind = 'number', head = 'Score', id = 'score', field = 'score', commas = true },
        {
            kind = 'number',
            head = 'Pet Power',
            id = 'pet_power',
            field = 'pet_power',
            empty = '',
            commas = true,
        },
        {
            kind = 'list',
            head = 'Pets',
            id = 'pets',
            field = 'pets',
            role = 'long',
            each = { kind = 'picture', id = 'picture', field = 'picture_file', size = 24 },
            sep = ' ',
        },
    },
}

layout.players = {
    form = 'table',
    caption = '{board_name} Players',
    sortable = true,
    columns = {
        { kind = 'plain', head = 'Player', id = 'name', field = 'name' },
        { kind = 'amount', head = 'Days Placed', id = 'placed', field = 'placed' },
        { kind = 'amount', head = 'Best Place', id = 'best', field = 'best' },
        { kind = 'amount', head = 'Days First', id = 'firsts', field = 'firsts' },
        { kind = 'number', head = 'Best Score', id = 'top_score', field = 'top_score', commas = true },
    },
}

layout.history = {
    form = 'table',
    caption = '{board_name} by Day',
    sortable = true,
    columns = {
        { kind = 'amount', head = 'Day', id = 'day', field = 'day' },
        { kind = 'plain', head = 'First', id = 'first', field = 'first' },
        { kind = 'plain', head = 'Second', id = 'second', field = 'second' },
        { kind = 'plain', head = 'Third', id = 'third', field = 'third' },
    },
}

local module = T.subject('Leaderboards', layout)

-- One of a table's values, for an article's text: {{#invoke:Leaderboards|value|scores|graphFrom}}.
function module.value(frame)
    local value = T.values('Leaderboards', frame.args[1])[frame.args[2]]
    return value == nil and '' or tostring(value)
end

-- A board's first-place score by day as a bar per day, once the board has
-- the scores table's graphFrom recorded days: {{#invoke:Leaderboards|graph|board=T0}}.
function module.graph(frame)
    local from = T.values('Leaderboards', 'scores').graphFrom or math.huge
    local rows = {}
    for _, row in ipairs(T.rows('Leaderboards', 'scores', { board = frame.args.board })) do rows[#rows + 1] = row end
    if #rows < from then return '' end
    table.sort(rows, function(a, b) return a.day < b.day end)
    local top = 1
    for _, row in ipairs(rows) do top = math.max(top, row.first_score) end
    local out = { '<table class="wikitable gt-bars"><tr><th>Day</th><th>First Place Score</th></tr>' }
    for _, row in ipairs(rows) do
        out[#out + 1] = string.format(
            '<tr><td>%d</td><td style="min-width:12em"><div style="display:flex;align-items:center;gap:6px">'
                .. '<div style="height:1em;width:%.1f%%;background:var(--accent-1)"></div>'
                .. '<span>{{Numdisplay|%d}}</span></div></td></tr>',
            row.day, row.first_score / top * 80, row.first_score)
    end
    out[#out + 1] = '</table>'
    return frame:preprocess(table.concat(out))
end

-- Every board in a tab of its own, tournament divisions then raid tiers, each
-- with its latest top three, its graph, its top three by day and its players:
-- {{#invoke:Leaderboards|boards}}.
function module.boards(frame)
    local tabs = {}
    local boards = {}
    for _, board in ipairs(T.values('Leaderboards', 'latest').boards or {}) do boards[#boards + 1] = board end
    -- Tournament divisions first, then raid tiers.
    table.sort(boards, function(a, b)
        local ra, rb = a.board:sub(1, 1) == 'R', b.board:sub(1, 1) == 'R'
        if ra ~= rb then return rb end
        return a.board < b.board
    end)
    for _, board in ipairs(boards) do
        local parts = {}
        for _, name in ipairs({ 'latest', 'graph', 'history', 'players' }) do
            parts[#parts + 1] = frame:preprocess('{{#invoke:Leaderboards|' .. name .. '|board=' .. board.board .. '}}')
        end
        tabs[#tabs + 1] = board.board_name .. '=' .. table.concat(parts, '\n')
    end
    return frame:extensionTag('tabber', '\n' .. table.concat(tabs, '\n|-|') .. '\n')
end

return module
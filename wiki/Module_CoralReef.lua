-- Module:CoralReef: lays out the tables of Module:CoralReef/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:CoralReef|<table>}}. The tables: fish, kid, dancing.

local T = require('Module:GameTable')

local layout = {}

layout.fish = {
    caption = 'Fish',
    columns = {
        { kind = 'picture', head = ' Fish ', id = 'image', field = 'image_file', size = 100 },
        {
            kind = 'picture',
            head = ' Coral Unlocked ',
            id = 'coral',
            field = 'coral_file',
            size = 40,
            ['then'] = { { kind = 'plain', before = ' ', noted = { note = 'coralName' } } },
        },
        { kind = 'area', head = ' Location ', id = 'place', field = 'place' },
        { kind = 'amount', head = ' POW Required', id = 'pow', field = 'pow' },
    },
}

layout.kid = {
    caption = 'Coral Kid Upgrades',
    columns = {
        { kind = 'plain', head = 'Upgrade #', id = 'number', field = 'number' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'effect_text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'curve' },
                ['}'] = { kind = 'perLevel', field = 'curve', form = 'multi' },
            },
            under = {
                { kind = 'plain', noted = { note = 'after' } },
                { kind = 'plain', field = 'withCompanion', before = "''With the ", after = " companion:''", empty = '' },
                {
                    kind = 'text',
                    field = 'textWithCompanion',
                    empty = '',
                    fill = {
                        ['{'] = { kind = 'perLevel', field = 'curve' },
                        ['}'] = { kind = 'perLevel', field = 'curve', form = 'multi' },
                    },
                },
            },
        },
        {
            kind = 'choose',
            head = 'Unlocked at',
            id = 'unlock',
            by = { field = 'unlock_kind' },
            kinds = {
                cost = { kind = 'amount', field = 'unlock_cost', after = { field = 'unlock_after' } },
                level = { kind = 'amount', field = 'unlock_level', before = 'Total Divinity level ' },
            },
        },
        {
            kind = 'costs',
            head = 'Upgrade cost',
            id = 'cost',
            formula = { field = 'cost_formula' },
            today = {
                kind = 'amount',
                field = 'cost',
                before = "'''Base: '''",
                ['then'] = {
                    {
                        kind = 'number',
                        field = 'cost_growth',
                        before = "<br>'''Increment: ''' ",
                        after = 'x',
                        format = '%.10g',
                    },
                },
            },
        },
    },
}

layout.dancing = {
    caption = 'Upgrades',
    columns = {
        {
            kind = 'template',
            head = 'Coral Type',
            id = 'coral',
            field = 'currency',
            empty = '',
            template = 'Icons',
            args = { '{currency}' },
            named = { text = '{currency}' },
        },
        { kind = 'amount', head = 'Cost', id = 'cost', field = 'cost' },
        {
            kind = 'plain',
            head = 'Bonus',
            id = 'bonus',
            field = 'first_line',
            under = {
                {
                    kind = 'text',
                    field = 'text',
                    after = { field = 'bonus_after' },
                    fill = {
                        ['{'] = { kind = 'perLevel', field = 'curve' },
                        ['}'] = { kind = 'perLevel', field = 'curve', form = 'multi' },
                    },
                    screen = 'Coral Reef Dancing',
                },
            },
        },
    },
}

local p = T.subject('CoralReef', layout)

-- The module's own functions, drawing no table of the data page.
local PerLevel = require('Module:PerLevel')
local notes

local function reader()
    notes = notes or T.notes('Data:Coral Reef Notes')
    return notes
end

local function figure(value)
    return string.format('%.10g', value)
end

-- Coral i is drawn as the reef's picture of it: the wiki's file of it, by i.
local CORAL_FILES = { [0] = 'Brain Coral.png', [2] = 'Anemone Coral.png', [3] = 'Pillar Coral.png',
    [4] = 'Paragorgia Coral.png' }

-- A coral's levels and what each unlocks, folded into its Bonus cell.
-- A table inside a coral's bonus: a table at every width, never cards in a card.
local function levelList(frame, one)
    local pillar = one.levels[1] and one.levels[1].upgrade ~= nil
    local rows = {}
    for _, level in ipairs(one.levels) do
        local cell = pillar
            and ('[[File:' .. level.upgrade .. '.png|link=]] [[Sneaking|' .. level.upgrade .. ']]')
            or T.text(level.bonus)
        rows[#rows + 1] = { key = level.level, cells = { level = level.level, upgrade = cell } }
    end
    return T.draw(frame, { name = 'levels', form = 'table', title = false,
        class = 'wikitable mw-collapsible mw-collapsed', rows = rows, columns = {
            { id = 'level', head = 'Level' }, { id = 'upgrade', head = pillar and 'Upgrade Unlocked' or 'Upgrade' } } })
end

-- The coral's costs at the level in its row's box, from the bot's formula
-- (base x growth^level, the game's ReefCost): the next level, spent and to max.
-- Before a level is typed it is the first level's cost.
local function nextCost(one)
    local first = "Next level: '''" .. T.amount(math.ceil(one.costBase)) .. "'''"
    if not one.costFormula then return first end
    return T.costs({ formula = one.costFormula, max = one.maxLevel, today = first })
end

function p.corals(frame)
    local rows = {}
    for _, one in ipairs(T.rows('CoralReef', 'corals')) do
        local key = tostring(one.index)
        -- The coral's name is the wiki's, the fish table's coralName note.
        local named = reader().get('fish', key) or {}
        local name = named.coralName and named.coralName ~= '' and named.coralName or ('Coral ' .. key)
        -- Each mark the screen fills, as a curve of the coral's level.
        local fill = {}
        for mark, curve in pairs(one.fills or {}) do fill[mark] = PerLevel.text(curve) end
        local bonus = T.text(one.text, fill)
        if one.levels then bonus = bonus .. '<br/>\n' .. levelList(frame, one) .. '\n' end
        rows[#rows + 1] = { key = key, cells = {
            coral = (CORAL_FILES[one.index] and ('[[File:' .. CORAL_FILES[one.index] .. '|link=|40px]] ') or '') .. name,
            bonus = bonus, max = figure(one.maxLevel), cost = figure(one.costBase),
            growth = figure(one.costGrowth), costs = nextCost(one),
        }, maxLevel = one.maxLevel }
    end
    return T.draw(frame, { name = 'corals', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'coral', head = 'Coral' }, { id = 'bonus', head = 'Bonus' },
            { id = 'max', head = 'Max Level' }, { id = 'cost', head = 'Initial cost' },
            { id = 'growth', head = 'Cost increase multi' }, { id = 'costs', head = 'Level Cost' } },
        rows = rows })
end

return p
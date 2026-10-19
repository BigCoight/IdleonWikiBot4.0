-- Module:Cooking: lays out the tables of Module:Cooking/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Cooking|<table>}}. The tables:
-- meals, recipes, ribbons, kitchens, plates.

local T = require('Module:GameTable')

local layout = {}

layout.meals = {
    caption = 'Meals',
    max_level = 'max_level',
    collapsible = true,
    columns = {
        {
            kind = 'template',
            head = 'Name',
            id = 'name',
            template = 'Icons',
            args = { '{name}' },
            named = { text = '{name}' },
        },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = { ['{'] = { kind = 'perLevel', field = 'per_level' } },
        },
        { kind = 'text', head = 'Flavor Text', id = 'flavour', field = 'flavour' },
    },
}

-- A spice, drawn by the wiki's name for the territory that forages it: the
-- territory= of its note on Data:Breeding Notes, keyed by the territory's
-- battle name.
local function spice(field)
    return {
        note = 'territory',
        table = 'territories',
        key = field,
        format = '{{Spice|{}}}',
        page = 'Data:Breeding Notes',
    }
end

-- Every meal a table can unlock and three spice combinations for it: the
-- highest chance, the lowest fire, and the earliest spices. A meal the game
-- renamed is drawn by its Meals note. Compared across: a table.
local recipeColumns = {
    {
        kind = 'template',
        id = 'meal',
        noted = { note = 'name', table = 'meals', key = 'meal', page = 'Data:Cooking Notes' },
        template = 'Icons',
        args = { '{meal}' },
        named = { text = '{meal}' },
    },
}
for _, combo in ipairs({ 'luck', 'fire', 'earliest' }) do
    table.insert(recipeColumns, { kind = 'amount', id = combo .. 'Fire', field = combo .. '_fire' })
    table.insert(recipeColumns, { kind = 'chance', id = combo .. 'Luck', field = combo .. '_chance' })
    table.insert(recipeColumns, {
        kind = 'list',
        id = combo .. 'Spices',
        field = combo .. '_spices',
        sep = '<br/>',
        each = { kind = 'template', id = 'spice', field = 'fight', noted = spice('fight'), template = 'Spice',
            args = { '{fight}' }, named = {} },
    })
end

layout.recipes = {
    caption = 'Unlocking Recipes',
    form = 'table',
    class_name = 'wikitable mw-collapsible mw-uncollapsed',
    head = false,
    head_rows = {
        "! rowspan='2' | Meal Name !! colspan='3' | Best recipe by Luck !! colspan='3' | Best recipe by Fire Time !! colspan='3' | Recipe for the Earliest Chance",
        '! Fire Requirement !! Luck !! Spice Combo !! Fire Requirement !! Luck !! Spice Combo !! Fire Requirement !! Luck !! Spice Combo',
    },
    columns = recipeColumns,
}

-- A heading with the game's text for its bonus on hover, where the game has one.
local values = T.values('Cooking', 'ribbons')

-- One mark in a bonus text filled with its number, as the game fills it; the
-- text as given where the data carries no number.
local function filled(text, mark, number)
    if text == nil or number == nil then return text end
    return (mw.ustring.gsub(text, mark, function() return number end))
end

-- The Emperor text's `}` is the set's multiplier, written with two decimals
-- as the game's multiplier notation writes one; the Jelly text's `{` is the
-- bonus's amount.
local bonus = {
    emperor = filled(values.emperor, '}',
        values.emperorMulti and string.format('%.2f', values.emperorMulti)),
    equinox = values.equinox,
    jelly = filled(values.jelly, '{', values.jellyAmount and string.format('%g', values.jellyAmount)),
}
local function tip(label, text)
    return label .. (text and ('{{Tooltip|' .. text .. '|*}}') or '')
end

-- Every ribbon rank: the multiplier alone, the step from the rank before, the
-- rank-1 ribbons it merges from, and with each of the three bonuses the game
-- adds. Read down by rank: a table.
layout.ribbons = {
    caption = 'Ribbon Multipliers By Rank',
    form = 'table',
    collapsed = true,
    style = 'width:100%; table-layout:fixed; text-align:center',
    columns = {
        {
            kind = 'picture',
            head = 'Rank',
            id = 'rank',
            field = 'picture',
            ['then'] = { { kind = 'plain', field = 'rank', before = '<br>Rank ' } },
        },
        { kind = 'amount', head = 'Multiplier', id = 'base', field = 'base', after = 'x' },
        {
            kind = 'amount',
            head = 'Bonus Compared to Rank Before',
            id = 'step',
            field = 'step',
            after = 'x',
            empty = '',
        },
        {
            kind = 'number',
            head = 'Rank 1 Ribbons Required',
            id = 'ones',
            field = 'ones',
            empty = '',
            commas = true,
        },
        { kind = 'amount', head = tip('With Emperor Set', bonus.emperor), id = 'emperor', field = 'emperor', after = 'x' },
        { kind = 'amount', head = tip('With Equinox', bonus.equinox), id = 'equinox', field = 'equinox', after = 'x' },
        { kind = 'amount', head = 'With Emperor Set and Equinox', id = 'both', field = 'both', after = 'x' },
        { kind = 'amount', head = tip('With all three', bonus.jelly), id = 'all', field = 'all', after = 'x' },
    },
}

-- A kitchen upgrade's spice; Spice <n> where the wiki names no territory.
local function upgrade(head, name)
    return { kind = 'plain', head = head, id = name, field = name .. '_fallback', noted = spice(name .. '_fight') }
end

layout.kitchens = {
    caption = 'Table Upgrades',
    form = 'table',
    columns = {
        { kind = 'number', head = 'Unlock Order', id = 'order', field = 'order', format = '%d' },
        {
            kind = 'coins',
            head = 'Unlock Cost',
            id = 'cost',
            field = 'coin_cost',
            empty = 'Initially Unlocked',
            format = '%d',
        },
        upgrade('Speed Upgrade', 'speed'),
        upgrade('Fire Upgrade', 'fire'),
        upgrade('Luck Upgrade', 'luck'),
    },
}

-- A plate's line: its letter, what it means on hover, then the amount (a dash
-- where there is none: level 1 costs nothing).
local function line(letter, meaning, field)
    return {
        kind = 'plain',
        after = ': ',
        draw = function() return '{{Tooltip|' .. meaning .. '|' .. letter .. '}}' end,
        ['then'] = { { kind = 'amount', field = field, empty = '—' } },
    }
end

-- A card per meal level, ten to a row. A plate's name is the wiki's: the name=
-- of its note, by the plate's number. Any level, from the bot's formulas, in
-- the box over it.
layout.plates = {
    caption = 'Meal Level Requirements',
    board = true,
    id = 'meal-levels',
    row = 'row',
    column = 'column',
    label = 'level',
    columns = 10,
    at_level = {
        name = 'mealLevel',
        label = 'Meal LV',
        least = 1,
        outputs = { { 'Cost', { value = 'cost' } }, { 'Total', { value = 'total' } } },
    },
    body = {
        { kind = 'picture', field = 'picture' },
        { kind = 'plain', field = 'level', before = "'''Lvl ", after = "'''" },
        { kind = 'plain', noted = { note = 'name' } },
        line('C', 'Cost for this level.', 'cost'),
        line('T', 'Total cost to this level.', 'total'),
    },
}

-- Cooking Mastery's yellow points: a meal's multiplier for each number of
-- points spent on it, read down by points: a table.
layout.mastery_points = {
    caption = 'Cooking Mastery: Meal Multiplier by Yellow Points',
    form = 'table',
    collapsible = true,
    columns = {
        { kind = 'plain', head = 'Yellow Points', id = 'points', field = 'points', align = 'center' },
        { kind = 'amount', head = 'Meal Multiplier', id = 'multiplier', field = 'multiplier', after = 'x' },
    },
}

-- Cooking Mastery's pink flavors: the rank that unlocks each and its effect,
-- the game's `{` the amount at the flavor's level and `$` SMOKY's chance.
layout.mastery_flavours = {
    caption = 'Cooking Mastery: Flavors',
    columns = {
        { kind = 'plain', head = 'Flavor', id = 'flavour', field = 'flavour' },
        { kind = 'plain', head = 'Mastery Rank', id = 'rank', field = 'rank' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'text',
            fill = {
                ['{'] = { kind = 'perLevel', field = 'per_level' },
                ['$'] = { kind = 'perLevel', field = 'curve' },
            },
        },
    },
}

local p = T.subject('Cooking', layout)

-- The yellow points' table with a box above it: a meal's multiplier at any
-- number of points, from the game's rule.
local drawPoints = p.mastery_points
function p.mastery_points(frame)
    local values = T.values('Cooking', 'mastery_points')
    local box = ''
    if values.multiplier then
        box = T.atLevel({ name = 'cookingMastery', label = 'Yellow points', min = 1,
            outputs = { { label = 'Meal multiplier', formula = values.multiplier } } }) .. '\n'
    end
    return box .. drawPoints(frame)
end

-- The flavors' table with the calculator combining the EXP flavors under it:
-- a box for each flavor's level and each quantity they multiply by, and the
-- product of their multipliers, from the game's rule.
local drawFlavours = p.mastery_flavours
function p.mastery_flavours(frame)
    local values = T.values('Cooking', 'mastery_flavours')
    local out = { drawFlavours(frame) }
    if values.combined and values.inputs then
        local parts = { '<div class="gtc-container" style="margin:0.5em 0">' }
        for _, one in ipairs(values.inputs) do
            parts[#parts + 1] = T.pageInput({ name = one[1], label = one[2], min = 0 })
        end
        parts[#parts + 1] = '<b>Combined EXP multiplier:</b> <span class="gtc-field" id="gtc-field-masteryExp"' ..
            ' data-calculator-type="plain" data-calculator-formula="' .. mw.text.encode(values.combined) ..
            '" data-calculator-format="game"></span>x</div>'
        out[#out + 1] = table.concat(parts)
    end
    return table.concat(out, '\n')
end

return p
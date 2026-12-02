-- Module:JellyOperator: lays out the tables of Module:JellyOperator/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:JellyOperator|<table>}}. The tables: upgrades, tiers, obstructions, cells, cellLevels.

local T = require('Module:GameTable')

local layout = {}

layout.upgrades = {
    caption = 'Upgrades',
    max_level = 'max_level',
    columns = {
        { kind = 'amount', head = '#', id = 'order', field = 'order', align = 'center' },
        {
            kind = 'picture',
            head = 'colspan="2" | Upgrade',
            id = 'image',
            field = 'image_file',
            align = 'center',
        },
        { kind = 'plain', field = 'name', bold = true },
        {
            kind = 'amount',
            head = 'Max LV',
            id = 'max',
            field = 'max_level',
            empty = 'No limit',
            align = 'center',
        },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'effect',
            without_totals = true,
            fill = {
                ['{'] = { kind = 'perLevel', field = 'curve' },
                ['}'] = { kind = 'perLevel', field = 'curve', form = 'multi' },
                ['$'] = { kind = 'perLevel', field = 'dollarCurve' },
            },
            ['then'] = { { kind = 'plain', field = 'offers' } },
            under = {
                { kind = 'plain', field = 'dollarNote', small = true, italic = true },
                { kind = 'plain', field = 'capNote', small = true, italic = true },
            },
        },
        { kind = 'amount', head = 'Research LV', id = 'research', field = 'researchLevel', align = 'center' },
        {
            kind = 'costs',
            head = 'First Cost',
            card = 'chips',
            id = 'first',
            align = 'center',
            formula = { field = 'cost_formula' },
            max = { field = 'max_level' },
            note = 'Before discounts.',
            today = { kind = 'amount', field = 'firstCost', empty = 'Cannot be bought' },
        },
        { kind = 'amount', head = 'Cost ×/LV', id = 'growth', field = 'growth', align = 'center' },
        { kind = 'amount', head = 'Cost to Max', id = 'total', field = 'costToMax', align = 'center' },
    },
}

layout.tiers = {
    caption = 'Upgrade Tiers',
    form = 'table',
    sections = {
        field = 'upgrade',
        level = 4,
        sep = [[


]],
        heading = ' {value} ',
    },
    columns = {
        { kind = 'amount', head = 'LV', id = 'level', field = 'level', align = 'center' },
        {
            kind = 'text',
            head = 'Effect',
            id = 'effect',
            field = 'level_text',
            trim = true,
            fill = {
                ['{'] = { kind = 'plain', field = 'bonus' },
                ['}'] = { kind = 'plain', field = 'times' },
                ['$'] = { kind = 'plain', field = 'dollar' },
            },
        },
        {
            kind = 'plain',
            head = 'Fever Unlocked',
            id = 'fever',
            field = 'fever_name',
            bold = true,
            trim = true,
            ['then'] = { { kind = 'plain', field = 'fever_effect', before = '<br>' } },
        },
        { kind = 'amount', head = 'Cost of LV', id = 'cost', field = 'cost', align = 'center' },
        { kind = 'amount', head = 'Total Cost', id = 'total', field = 'costTotal', align = 'center' },
    },
}

layout.obstructions = {
    caption = 'Obstructions',
    columns = {
        { kind = 'amount', head = '#', id = 'number', field = 'number', align = 'center' },
        {
            kind = 'picture',
            head = 'colspan="2" | Obstruction',
            id = 'image',
            field = 'image_file',
            align = 'center',
        },
        { kind = 'plain', field = 'name', bold = true },
        { kind = 'amount', head = 'HP', id = 'hp', field = 'hp', align = 'center' },
        {
            kind = 'amount',
            head = 'Time Limit',
            id = 'seconds',
            field = 'seconds',
            after = ' s',
            align = 'center',
        },
        {
            kind = 'amount',
            head = 'Critical Condition Kill Every',
            id = 'kill',
            field = 'killEvery',
            after = ' s',
            align = 'center',
        },
        { kind = 'text', head = 'Bonus for Removing It', id = 'bonus', field = 'bonus', empty = '&mdash;' },
    },
}

layout.cells = {
    caption = 'Cells',
    columns = {
        {
            kind = 'picture',
            head = 'colspan="2" | Cell',
            id = 'image',
            field = 'image_file',
            align = 'center',
        },
        { kind = 'plain', field = 'name', bold = true },
        { kind = 'plain', head = 'Unlocked By', id = 'upgrade', field = 'upgrade', empty = '&mdash;' },
        { kind = 'amount', head = 'Slots', id = 'slots', field = 'slots', align = 'center' },
        { kind = 'amount', head = 'Base DMG', id = 'damage', field = 'damage', align = 'center' },
        {
            kind = 'amount',
            head = 'Attacks Every',
            id = 'attack',
            field = 'attackEvery',
            after = ' s',
            align = 'center',
        },
        { kind = 'amount', head = 'Base DPS', id = 'dps', field = 'dps', align = 'center' },
        { kind = 'text', head = 'Passive (All Cells)', id = 'passive', field = 'passive', empty = '&mdash;' },
        {
            kind = 'text',
            head = 'Special',
            id = 'special',
            field = 'special',
            empty = '&mdash;',
            screen = 'Jelly Operator Cells',
        },
    },
}

layout.cellLevels = {
    caption = 'Cell Levels',
    form = 'table',
    at_level = {
        name = 'cellLevels',
        label = 'Cell LV',
        least = 0,
        outputs = {
            { 'EXP to Next LV', { value = 'exp_to_next_lv' } },
            { 'EXP from LV 0', { value = 'exp_from_lv_0' } },
            { 'Damage Bonus %', { value = 'damage_bonus' } },
        },
    },
    columns = {
        { kind = 'amount', head = 'LV', id = 'level', field = 'level', align = 'center' },
        { kind = 'amount', head = 'EXP to Next LV', id = 'next', field = 'expToNext', align = 'center' },
        { kind = 'amount', head = 'EXP from LV 0', id = 'total', field = 'expFromZero', align = 'center' },
        {
            kind = 'amount',
            head = 'Cell DMG Bonus',
            id = 'damage',
            field = 'damageBonus',
            before = '+',
            after = '%',
            align = 'center',
        },
    },
}

return T.subject('JellyOperator', layout)
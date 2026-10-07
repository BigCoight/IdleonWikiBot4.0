-- Module:Dungeons: lays out the tables of Module:Dungeons/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Dungeons|<table>}}. The tables: ranks, party, traits, keychains, talents, gear, enhancers, passives.

local T = require('Module:GameTable')

local layout = {}

layout.ranks = {
    caption = 'Dungeon Ranks',
    form = 'table',
    columns = {
        { kind = 'plain', head = '+', id = 'tens', field = 'tens', bold = true },
        {
            kind = 'spread',
            id = 'u',
            field = 'icons',
            each = {
                kind = 'template',
                id = 'icons',
                field = 'icon',
                template = 'Icons',
                args = { '{icon}', '20' },
                named = {},
            },
            heads = { '0', '1', '2', '3', '4', '5', '6', '7', '8', '9' },
        },
    },
}

layout.party = {
    caption = 'Party Chance Multiplier',
    form = 'table',
    columns = {
        { kind = 'number', head = 'Number of people', id = 'size', field = 'size', format = '%d' },
        { kind = 'plain', head = 'Effective droprate', id = 'rate', field = 'rate' },
    },
}

layout.traits = {
    caption = 'Traits',
    form = 'table',
    columns = {
        { kind = 'plain', head = 'Set', id = 'set', field = 'set' },
        { kind = 'number', head = 'Rank Req.', id = 'rank', field = 'rank', format = '%d' },
        {
            kind = 'list',
            head = 'Description',
            id = 'description',
            field = 'traits',
            each = { kind = 'picture', id = 'trait', field = 'trait_file', link = false, name = 'text' },
            sep = '<br>',
        },
    },
}

layout.keychains = {
    caption = 'Keychains',
    form = 'upgrade',
    columns = {
        {
            kind = 'choose',
            head = 'Item',
            id = 'item',
            by = { field = 'item_kind' },
            kinds = {
                talent = {
                    kind = 'template',
                    id = 'talenticon',
                    template = 'TalentIcon',
                    args = { '{talent}', 'Special Talents', 'y' },
                    named = {},
                },
                item = { kind = 'item', field = 'item' },
                name = { kind = 'plain', field = 'name' },
            },
        },
        { kind = 'plain', head = 'Description', id = 'description', field = 'description' },
        {
            kind = 'number',
            head = '[[File:Dungeon Credits Flurbo Edition.png|24px|link=]] Cost',
            id = 'cost',
            field = 'cost',
            commas = true,
        },
        { kind = 'plain', head = 'Unlock Req', id = 'unlock', field = 'unlock', trim = true },
    },
}

layout.talents = {
    caption = 'Talent Books',
    form = 'upgrade',
    columns = {
        {
            kind = 'choose',
            head = 'Item',
            id = 'item',
            by = { field = 'item_kind' },
            kinds = {
                talent = {
                    kind = 'template',
                    id = 'talenticon',
                    template = 'TalentIcon',
                    args = { '{talent}', 'Special Talents', 'y' },
                    named = {},
                },
                item = { kind = 'item', field = 'item' },
                name = { kind = 'plain', field = 'name' },
            },
        },
        { kind = 'plain', head = 'Description', id = 'description', field = 'description' },
        {
            kind = 'number',
            head = '[[File:Dungeon Credits Flurbo Edition.png|24px|link=]] Cost',
            id = 'cost',
            field = 'cost',
            commas = true,
        },
        { kind = 'plain', head = 'Unlock Req', id = 'unlock', field = 'unlock', trim = true },
    },
}

layout.gear = {
    caption = 'Equipment',
    form = 'upgrade',
    columns = {
        {
            kind = 'choose',
            head = 'Item',
            id = 'item',
            by = { field = 'item_kind' },
            kinds = {
                talent = {
                    kind = 'template',
                    id = 'talenticon',
                    template = 'TalentIcon',
                    args = { '{talent}', 'Special Talents', 'y' },
                    named = {},
                },
                item = { kind = 'item', field = 'item' },
                name = { kind = 'plain', field = 'name' },
            },
        },
        { kind = 'plain', head = 'Description', id = 'description', field = 'description' },
        {
            kind = 'number',
            head = '[[File:Dungeon Credits Flurbo Edition.png|24px|link=]] Cost',
            id = 'cost',
            field = 'cost',
            commas = true,
        },
        { kind = 'plain', head = 'Unlock Req', id = 'unlock', field = 'unlock', trim = true },
    },
}

layout.enhancers = {
    caption = 'Equipment Enhancers',
    form = 'table',
    columns = {
        { kind = 'picture', head = 'Icon', id = 'icon', field = 'icon_file', size = 34, link = false },
        {
            kind = 'plain',
            head = 'Type',
            id = 'type',
            field = 'type_name',
            noted = { note = 'name', table = 'enhancerTypes', key = 'tier' },
        },
        {
            kind = 'amount',
            head = 'Bonus',
            id = 'bonus',
            field = 'low',
            ['then'] = {
                { kind = 'amount', field = 'high', before = '-', after = '% ' },
                { kind = 'name', field = 'effect_name' },
            },
        },
    },
}

layout.passives = {
    max_level = 'max_level',
    columns = {
        { kind = 'plain', head = 'Stat', id = 'stat', field = 'name' },
        {
            kind = 'perLevel',
            head = 'Bonus',
            id = 'bonus',
            field = 'curve',
            before = '+',
            after = { field = 'unit' },
        },
        {
            kind = 'amount',
            head = '{most_head}',
            id = 'most',
            field = 'most',
            before = '+',
            after = { field = 'unit' },
            empty = '',
        },
    },
}

return T.subject('Dungeons', layout)

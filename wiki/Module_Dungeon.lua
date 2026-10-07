-- Module:Dungeon: lays out the tables of Module:Dungeon/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Dungeon|<table>}}. The tables: enemies, rooms, jobs, frogParts, grandfroggers, summonItems, keychains.

local T = require('Module:GameTable')

local layout = {}

layout.enemies = {
    template = 'DungeonEnemy',
    columns = {
        { kind = 'plain', field = 'name' },
        { kind = 'plain', field = 'hp' },
        { kind = 'plain', field = 'dmg' },
        { kind = 'plain', field = 'dcred' },
        { kind = 'plain', field = 'fcred' },
        { kind = 'plain', field = 'itemdr' },
        { kind = 'plain', field = 'coins' },
        { kind = 'plain', field = 'cdc' },
    },
}

layout.rooms = {
    columns = {
        { kind = 'picture', head = ' Img ', id = 'image', field = 'image_file', params = 'center' },
        { kind = 'plain', head = ' Room ', id = 'room', field = 'goal' },
        {
            kind = 'amount',
            head = ' style="width:25%" | Pass ',
            id = 'pass',
            field = 'pass',
            before = 'Score ',
            after = '+',
            empty = '&mdash;',
        },
        {
            kind = 'amount',
            head = ' style="width:25%" | Wazam',
            id = 'wazam',
            field = 'wazam',
            before = 'Score ',
            after = '+',
            empty = '&mdash;',
        },
    },
}

layout.jobs = {
    columns = {
        { kind = 'picture', head = ' Icon ', id = 'icon', field = 'icon_file', link = false },
        { kind = 'plain', head = ' Job Description ', id = 'text', field = 'goal' },
        { kind = 'amount', head = ' Req Amt ', id = 'required', field = 'required' },
        { kind = 'note', head = ' Notes', id = 'note' },
    },
}

layout.frogParts = {
    caption = 'Frog Parts',
    form = 'table',
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'image_file', link = false },
        { kind = 'link', head = 'Name', id = 'name', field = 'item' },
        { kind = 'plain', head = 'Description', id = 'description', field = 'description' },
        {
            kind = 'link',
            head = 'Source',
            id = 'source',
            field = 'source',
            empty = '&mdash;',
            noted = { note = 'name', table = 'enemies', key = 'source' },
        },
        {
            kind = 'link',
            head = 'Summons',
            id = 'summons',
            field = 'summons',
            empty = '&mdash;',
            noted = { note = 'name', table = 'enemies', key = 'summons' },
        },
        { kind = 'chance', head = 'Drop chance', id = 'chance', field = 'chance' },
    },
}

layout.grandfroggers = {
    caption = 'Summoning Grandfrogger',
    form = 'table',
    columns = {
        {
            kind = 'picture',
            head = 'Image',
            id = 'image',
            field = 'image_file',
            noted = { note = 'boss', format = '{} Idle.gif' },
            size = 72,
            link = false,
        },
        { kind = 'link', head = 'Boss', id = 'boss', field = 'stage_name', noted = { note = 'boss' } },
        {
            kind = 'list',
            head = 'Ingredients',
            id = 'parts',
            field = 'ingredients',
            before = [[

]],
            each = {
                kind = 'amount',
                field = 'count',
                before = '* ',
                after = 'x ',
                ['then'] = { { kind = 'plain', field = 'item' } },
            },
            sep = [[

]],
        },
    },
}

layout.summonItems = {
    caption = 'Items needed to summon {{PAGENAME}}',
    form = 'table',
    collapsible = true,
    style = 'margin:left',
    columns = {
        {
            kind = 'item',
            head = 'Items Needed',
            id = 'item',
            field = 'item',
            quantity = { kind = 'amount', field = 'count' },
        },
    },
}

layout.keychains = {
    caption = 'Tier {tier} Keychains',
    form = 'table',
    columns = {
        { kind = 'plain', head = 'Bonus', id = 'bonus', field = 'bonus' },
        { kind = 'amount', head = 'Low', id = 'low', field = 'low' },
        { kind = 'amount', head = 'Medium', id = 'medium', field = 'medium' },
        { kind = 'amount', head = 'High', id = 'high', field = 'high' },
    },
}

return T.subject('Dungeon', layout)

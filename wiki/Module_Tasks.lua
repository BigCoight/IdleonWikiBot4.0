-- Module:Tasks: lays out the tables of Module:Tasks/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Tasks|<table>}}. The tables: task, dailies, shop, unlocks, trophies, tabs.

local T = require('Module:GameTable')

local layout = {}

layout.task = {
    caption = '{name}',
    class_name = 'wikitable sortable mw-collapsible',
    caption_anchor = true,
    title = false,
    style = 'width:100%',
    columns = {
        { kind = 'plain', head = 'style="width:10%;"|#', id = 'tier', field = 'tier_shown', align = 'center' },
        {
            kind = 'text',
            head = 'style="width:40%;"|Description',
            id = 'text',
            field = 'text',
            align = 'center',
            autolink = 'before',
            fill = {
                ['{'] = { kind = 'amount', field = 'threshold', whole = true },
                ['}'] = { kind = 'plain', field = 'word' },
            },
            under = {
                { kind = 'coins', field = 'tier_cost', before = "''This tier costs'' ", empty = '' },
                { kind = 'coins', field = 'total_cost', before = "''Every tier to here costs'' ", empty = '' },
                { kind = 'amount', field = 'achievements', whole = true,
                    before = "''Achievements this task can count:'' ", empty = '' },
            },
        },
        {
            kind = 'amount',
            head = 'style="width:10%;"|Rewards',
            id = 'rewards',
            field = 'points',
            before = '[[File:Unlockpoint.png|20px|link=]] ',
            align = 'center',
            whole = true,
            ['then'] = { { kind = 'amount', field = 'merits', before = { field = 'merit_before' }, whole = true } },
        },
        { kind = 'note', head = 'style="width:40%;"|Notes', id = 'note', align = 'center' },
    },
}

layout.dailies = {
    caption = 'Daily Tasks',
    class_name = 'wikitable sortable mw-collapsible',
    caption_anchor = true,
    title = 'name',
    style = 'width:100%',
    columns = {
        { kind = 'plain', head = 'style="width:10%;"|Name', id = 'name', field = 'name', align = 'center' },
        {
            kind = 'text',
            head = 'style="width:40%;"|Description',
            id = 'text',
            field = 'text',
            align = 'center',
            autolink = 'before',
            fill = { ['{'] = { kind = 'amount', field = 'threshold', whole = true } },
        },
        {
            kind = 'amount',
            head = 'style="width:10%;"|Rewards',
            id = 'rewards',
            field = 'points',
            before = '[[File:Unlockpoint.png|20px|link=]] ',
            align = 'center',
            whole = true,
        },
        { kind = 'note', head = 'style="width:40%;"|Notes', id = 'note', align = 'center' },
    },
}

layout.shop = {
    caption = 'Merit Shop',
    max_level = 'max_purchases',
    class_name = 'wikitable sortable mw-collapsible',
    caption_anchor = true,
    title = false,
    columns = {
        {
            kind = 'picture',
            head = 'style="width:15%"|Img',
            id = 'image',
            field = 'image_file',
            align = 'center',
            size = 50,
        },
        {
            kind = 'text',
            head = 'Description',
            id = 'text',
            field = 'text',
            align = 'center',
            autolink = true,
            fill = { ['}'] = { kind = 'plain', field = 'fills' }, ['{'] = { kind = 'perLevel', field = 'per' } },
            ['then'] = {
                {
                    kind = 'amount',
                    field = 'required_tier',
                    before = { field = 'needs_before' },
                    after = ", one more for each purchase''</small>",
                    whole = true,
                },
            },
            -- The anvil recipe each purchase unlocks, in purchase order.
            under = {
                { kind = 'list', field = 'recipes', sep = '<br>', each = { kind = 'item' } },
            },
        },
        {
            kind = 'amount',
            head = 'Cost',
            id = 'cost',
            field = 'cost',
            before = { field = 'merit' },
            align = 'center',
            whole = true,
        },
        {
            kind = 'amount',
            head = 'Tiers',
            id = 'tiers',
            field = 'max_purchases',
            align = 'center',
            whole = true,
        },
        { kind = 'note', head = 'Notes', id = 'note' },
    },
}

layout.unlocks = {
    caption = 'Unlockables',
    class_name = 'wikitable sortable mw-collapsible',
    caption_anchor = true,
    columns = {
        {
            kind = 'plain',
            head = 'style="width:15%"|Number',
            id = 'number',
            field = 'tier_shown',
            align = 'center',
        },
        {
            kind = 'choose',
            head = 'Unlock 1',
            id = 'first',
            by = { field = 'first_kind' },
            kinds = {
                item = {
                    kind = 'picture',
                    id = 'first_item',
                    field = 'first_item_file',
                    size = 50,
                    name = 'first',
                    name_link = true,
                },
                gems = { kind = 'amount', field = 'first', before = '[[File:Gem.png|50px|link=]] ', whole = true },
            },
        },
        {
            kind = 'choose',
            head = 'Unlock 2',
            id = 'second',
            by = { field = 'second_kind' },
            kinds = {
                item = {
                    kind = 'picture',
                    id = 'second_item',
                    field = 'second_item_file',
                    size = 50,
                    name = 'second',
                    name_link = true,
                },
                gems = { kind = 'amount', field = 'second', before = '[[File:Gem.png|50px|link=]] ', whole = true },
            },
        },
    },
}

layout.trophies = {
    caption = 'Task Trophies Required for Unlocks',
    columns = {
        { kind = 'plain', head = 'Unlock', id = 'unlock', field = 'unlock' },
        {
            kind = 'amount',
            head = 'Task Trophies Required',
            id = 'trophies',
            field = 'trophies',
            whole = true,
        },
        { kind = 'amount', head = 'From Previous', id = 'step', field = 'step', whole = true },
    },
}

layout.tabs = {
    caption = 'Unlocks Required for Tabs',
    columns = {
        { kind = 'plain', head = 'Tab', id = 'tab', field = 'tab' },
        { kind = 'amount', head = 'Unlocks Required', id = 'unlocks', field = 'unlocks', whole = true },
    },
}

return T.subject('Tasks', layout)
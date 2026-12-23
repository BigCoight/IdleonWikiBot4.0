-- Module:WindWalker: lays out the tables of Module:WindWalker/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:WindWalker|<table>}}. The tables: abominations, compass, tempestGear.

local T = require('Module:GameTable')

local layout = {}

layout.abominations = {
    caption = 'Abominations',
    collapsible = true,
    columns = {
        { kind = 'area', head = 'Area', id = 'area', field = 'area' },
        { kind = 'plain', head = 'Name', id = 'name', field = 'name' },
        { kind = 'amount', head = 'HP', id = 'hp', field = 'hp' },
        { kind = 'picture', head = 'Weakness', id = 'weakness', field = 'weakness_file', name = 'weakness' },
        {
            kind = 'text',
            head = 'Upgrade',
            id = 'bonus',
            field = 'bonus',
            fill = { ['{'] = { kind = 'number', field = 'value' } },
        },
        {
            kind = 'picture',
            head = 'Upgrade cost',
            id = 'dust',
            field = 'dust_file',
            size = 27,
            name = 'dust',
        },
    },
}

layout.compass = {
    caption = '{tab_caption}',
    max_level = 'level_max',
    class_name = 'wikitable sortable mw-collapsible mw-collapsed',
    columns = {
        {
            kind = 'choose',
            head = 'Name',
            id = 'name',
            by = { field = 'picture_check' },
            kinds = {
                no = { kind = 'picture', id = 'picture', field = 'picture_file', after = '<br>' },
                yes = {
                    kind = 'picture',
                    id = 'shared_picture',
                    field = 'shared_picture_file',
                    after = '<br>',
                    if_exists = true,
                },
            },
            ['then'] = { { kind = 'plain', field = 'name' } },
        },
        {
            kind = 'text',
            head = 'Description',
            id = 'text',
            field = 'text',
            without_totals = true,
            fill = {
                ['{'] = { kind = 'perLevel', field = 'curve' },
                ['}'] = { kind = 'perLevel', field = 'multi_curve', form = 'multi' },
                ['$'] = { kind = 'perLevel', field = 'dollar_curve' },
            },
            under = {
                { kind = 'plain', field = 'dollar_note', small = true, italic = true },
                { kind = 'plain', field = 'capNote', small = true, italic = true },
            },
        },
        {
            kind = 'picture',
            head = 'Cost',
            id = 'cost',
            field = 'cost_file',
            size = 27,
            name = 'dust',
            ['then'] = {
                {
                    kind = 'costs',
                    formula = { field = 'cost_formula' },
                    max = { field = 'level_max' },
                    note = 'At the least dust price, before reductions.',
                    today = {
                        kind = 'amount',
                        field = 'cost',
                        before = "<br>'''Base Cost: '''",
                        ['then'] = {
                            {
                                kind = 'number',
                                field = 'growth',
                                before = "<br>'''Increment: '''",
                                after = "&times;<br>'''Total Cost: '''",
                            },
                            { kind = 'amount', field = 'cost_to_max', empty = '&mdash;' },
                        },
                    },
                },
            },
        },
        { kind = 'amount', head = 'Max Lv.', id = 'max', field = 'max_shown' },
    },
}

layout.tempestGear = {
    caption = 'Tempest Weapons and Rings',
    collapsible = true,
    columns = {
        { kind = 'item', head = 'Item', id = 'name', field = 'name' },
        { kind = 'plain', head = 'Misc Bonus', id = 'misc', field = 'misc' },
        { kind = 'text', head = 'Maps', id = 'maps', field = 'span', fill = { ['#'] = { kind = 'amount', field = 'mapLeast' }, ['$'] = { kind = 'amount', field = 'mapMost' } } },
        { kind = 'text', head = 'Weapon Power', id = 'power', field = 'span', fill = { ['#'] = { kind = 'amount', field = 'powerLeast' }, ['$'] = { kind = 'amount', field = 'powerMost' } } },
        { kind = 'text', head = 'Misc', id = 'miscRange', field = 'span', fill = { ['#'] = { kind = 'amount', field = 'miscLeast' }, ['$'] = { kind = 'amount', field = 'miscMost' } } },
        { kind = 'plain', head = 'Stone', id = 'stone', field = 'stone' },
        { kind = 'text', head = 'Weapon Power, all slots', id = 'stonedPower', field = 'span', fill = { ['#'] = { kind = 'amount', field = 'stonedPowerLeast' }, ['$'] = { kind = 'amount', field = 'stonedPowerMost' } } },
        { kind = 'text', head = 'Misc, all slots', id = 'stonedMisc', field = 'span', fill = { ['#'] = { kind = 'amount', field = 'stonedMiscLeast' }, ['$'] = { kind = 'amount', field = 'stonedMiscMost' } } },
        { kind = 'text', head = 'Weapon Power on the map', id = 'powerAt', field = 'atSpan', fill = { ['#'] = { kind = 'calc', id = 'powerAtLeast', field = 'powerAtLeast' }, ['$'] = { kind = 'calc', id = 'powerAtMost', field = 'powerAtMost' } } },
        { kind = 'text', head = 'On the map, all slots', id = 'stonedAt', field = 'atSpan', fill = { ['#'] = { kind = 'calc', id = 'stonedAtLeast', field = 'stonedAtLeast' }, ['$'] = { kind = 'calc', id = 'stonedAtMost', field = 'stonedAtMost' } } },
        { kind = 'list', head = 'Formula', id = 'formulas', field = 'formulas', each = { kind = 'plain' } },
    },
}

local p = T.subject('WindWalker', layout)

-- The maps the Tempest gear drops on, as the gadget's select mapping: each world, in map order, its
-- maps by name, each worth its map number.
local function tempestMaps()
    local worlds, order, seen = {}, {}, {}
    for _, row in ipairs(T.rows('WindWalker', 'tempestGear')) do
        for _, map in ipairs(row.onMaps or {}) do
            if not seen[map.number] then
                seen[map.number] = true
                if not worlds[map.world] then worlds[map.world] = {}; order[#order + 1] = map.world end
                table.insert(worlds[map.world], map)
            end
        end
    end
    for _, world in ipairs(order) do
        table.sort(worlds[world], function(a, b) return a.number < b.number end)
    end
    table.sort(order, function(a, b) return worlds[a][1].number < worlds[b][1].number end)
    local groups = {}
    for _, world in ipairs(order) do
        local maps = {}
        for _, map in ipairs(worlds[world]) do
            maps[#maps + 1] = mw.text.jsonEncode(map.name) .. ':' .. string.format('%d', map.number)
        end
        groups[#groups + 1] = mw.text.jsonEncode(world) .. ':{' .. table.concat(maps, ',') .. '}'
    end
    return '{' .. table.concat(groups, ',') .. '}'
end

-- The Tempest table under one Map pick: every row's weapon power on the picked map.
local drawTempest = p.tempestGear
function p.tempestGear(frame)
    return T.pageInput({ name = 'tempestMap', label = 'Map', mapping = tempestMaps() }) .. drawTempest(frame)
end

-- The module's own functions, drawing no table of the data page.
-- A world's name compared without case, spaces or hyphens (Yum-Yum Desert).
local function same(a, b)
    local function flat(s) return (tostring(s or ''):lower():gsub('[^%a]', '')) end
    return flat(a) == flat(b)
end

local function monstersOf(world)
    for _, one in ipairs(T.values('WindWalker', 'drops').worlds or {}) do
        if same(one.world, world) then return one.monsters end
    end
    return {}
end

-- A Tempest weapon or ring as the tile shows it.
local function gear(one)
    if not one then return '' end
    return '[[File:' .. one.name .. '.png|25px|link=]] [[' .. one.name .. ']]'
end

function p.drops(frame)
    local skip = {}
    for name in mw.text.gsplit(frame.args['except'] or '', ',', true) do
        if mw.text.trim(name) ~= '' then skip[mw.text.trim(name)] = true end
    end
    local monsters = {}
    for _, one in ipairs(monstersOf(frame.args.world)) do
        if not skip[one.name] then monsters[#monsters + 1] = one end
    end
    -- The game places a boss on no map: the page names those it shows here.
    local also = {}
    for name in mw.text.gsplit(frame.args.also or '', ',', true) do
        if mw.text.trim(name) ~= '' then also[mw.text.trim(name)] = true end
    end
    for _, one in ipairs(T.values('WindWalker', 'drops').unplaced or {}) do
        if also[one.name] then monsters[#monsters + 1] = one end
    end
    table.sort(monsters, function(a, b) return a.coins < b.coins end)
    local out = {}
    for _, one in ipairs(monsters) do
        out[#out + 1] = table.concat({
            '<div style="display: flex; align-items: top; padding-right: 10px;">',
            '<div class="tile-halves" style="min-width: 32.3%; max-width: 32.3%">',
            '<div class="tile-top-best tile-image-best">[[File:' .. one.name .. ' Idle.gif|link=' .. one.name .. ']]</div>',
            '<div class="tile-bottom link-button"><h3>[[' .. one.name .. '|' .. one.name .. ']]</h3></div>',
            '</div>',
            '<div style="flex-grow: 1; display: flex; flex-direction: column; justify-content: space-around; ' ..
                'height: 100%; white-space: nowrap; margin-top: -7px">',
            one.area and ('<p style="margin: 0;">' .. T.area(one.area) .. '</p>') or '',
            '<p style="margin: 0;">[[File:Weakness ' .. one.weakness .. '.png|link=]] <b>' .. one.weakness .. '</b></p>',
            '<p style="margin: 0;">[[File:' .. one.dust.name .. '.png|25px|link=]] ' .. one.dust.name ..
                ' (&times;' .. T.amount(one.dust.quantity) .. ')</p>',
            '<p style="margin: 0;">{{Icons|HP Icon|25}} Health: ' .. T.amount(one.hp) .. '</p>',
            '<p style="margin: 0;">{{Icons|Accuracy Icon|25}} ACC Req: ' .. T.amount(one.accuracy[1]) .. '-' ..
                T.amount(one.accuracy[2]) .. '</p>',
            '<p style="margin: 0;">' .. gear(one.weapon) .. '</p>',
            '<p style="margin: 0;">' .. gear(one.ring) .. '</p>',
            '</div>',
            '</div>',
        }, '\n')
    end
    return frame:preprocess(table.concat(out, '\n'))
end

function p.medallion(frame)
    local first = monstersOf(frame.args.world)[1]
    if not first then return '' end
    return frame:preprocess('[[File:Medallion.png|link=]] Medallion ' .. T.chance(first.medallion))
end

return p
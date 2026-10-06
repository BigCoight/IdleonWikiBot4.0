-- Draws the Wind Walker's Tempest drop tiles from the data IdleonWikiBot publishes.
--
-- The data lives at Module:WindWalker/data.json and is written by the bot from
-- the game's own lists and code. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation.
--
-- The abominations and the Compass tabs are declared on the data page and drawn
-- by Module:GameTable (#invoke:GameTable|table|WindWalker|<table>). These stay
-- here, being no table rows:
-- p.drops       one world's fighting monsters as tiles, each with what it drops
--               in Tempest Form (world=Blunder Hills ...), by coins as the game
--               keys them; also= names monsters on no map (bosses) the page
--               shows there, except= monsters the page leaves out
-- p.medallion   the medallion's chance on one world's maps, as a line

local data = mw.loadJsonData('Module:WindWalker/data.json')
local T = require('Module:GameTable')

local p = {}

-- A world's name compared without case, spaces or hyphens (Yum-Yum Desert).
local function same(a, b)
    local function flat(s) return (tostring(s or ''):lower():gsub('[^%a]', '')) end
    return flat(a) == flat(b)
end

local function monstersOf(world)
    for _, one in ipairs((data.drops or {}).worlds or {}) do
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
    for _, one in ipairs((data.drops or {}).unplaced or {}) do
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
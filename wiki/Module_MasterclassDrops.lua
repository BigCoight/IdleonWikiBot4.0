-- Module:MasterclassDrops: draws the Death Bringer's and the Arcane Cultist's drops from Module:MasterclassDrops/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how the
-- drops look, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows
-- how to change a table; Module:GameTable/doc lists every option.
--
-- {{#invoke:MasterclassDrops|drops|class=Death Bringer|world=Blunder Hills}} draws one world's
-- monsters as tiles, least coins first; also= adds monsters on no map by name,
-- except= leaves monsters out by name. {{#invoke:MasterclassDrops|roll|class=...}}
-- writes the class's chance per kill and the most one kill drops.

local T = require('Module:GameTable')

local layout = {}

local p = T.subject('MasterclassDrops', layout)

-- A world's name compared without case, spaces or hyphens (Yum-Yum Desert).
local function same(a, b)
    local function flat(s) return (tostring(s or ''):lower():gsub('[^%a]', '')) end
    return flat(a) == flat(b)
end

local function classOf(frame)
    local class = (T.values('MasterclassDrops', 'drops') or {})[frame.args.class or '']
    if not class then
        error('MasterclassDrops: no class named "' .. tostring(frame.args.class) .. '"')
    end
    return class
end

local function names(list)
    local out = {}
    for name in mw.text.gsplit(list or '', ',', true) do
        if mw.text.trim(name) ~= '' then out[mw.text.trim(name)] = true end
    end
    return out
end

function p.drops(frame)
    local class = classOf(frame)
    local skip, also = names(frame.args['except']), names(frame.args.also)
    local monsters = {}
    for _, one in ipairs(class.worlds or {}) do
        if same(one.world, frame.args.world) then
            for _, monster in ipairs(one.monsters) do
                if not skip[monster.name] then monsters[#monsters + 1] = monster end
            end
        end
    end
    -- The game places a boss on no map: the page names those it shows here.
    for _, one in ipairs(class.unplaced or {}) do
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
            '<p style="margin: 0;">[[File:' .. one.item.name .. '.png|25px|link=' .. one.item.name .. ']] ' ..
                T.amount(one.quantity) .. 'x [[' .. one.item.name .. ']]</p>',
            '<p style="margin: 0;">{{Icons|HP Icon|25}} Health: ' .. T.amount(one.hp) .. '</p>',
            '</div>',
            '</div>',
        }, '\n')
    end
    return frame:preprocess(table.concat(out, '\n'))
end

function p.roll(frame)
    local class = classOf(frame)
    return frame:preprocess('Chance per kill: {{Chancedisplay|' .. class.chance .. '}}, up to {{Numdisplay|' ..
        class.most .. '}} per kill, before your own bonuses.')
end

return p

-- An area (a map): a link to its place on the Worlds page, with its world's map
-- on hover.
--
-- The data lives in the tables of Module:Area/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
-- The wiki's own facts live on Data:Area Notes: an area's label on the map (BT,
-- B1), the page its heading links to, the wiki's spelling of its name, and a marker
-- for a map the game does not draw.
--
-- p.run                 Template:Area (name): the link, with the map on hover
-- p.getAreaTooltipHtml  the hover map alone, for names separated by ;
-- p.problems            the notes that match no area, for Data:Area Notes
-- p.index               every area by name and by world, for Module:AreaMapDisplay

local T = require('Module:GameTable')
local p = T.subject('Area', {})

local TEMPLATE_OUTER = [=[[[Worlds#%s|<span class="simple-tooltip simple-tooltip-inline tooltipstered" data-simple-tooltip="%s">%s</span>]]]=]
-- The same tooltip on other words, linked elsewhere (an NPC's name and page).
local TEMPLATE_LINKED = [=[[[%s|<span class="simple-tooltip simple-tooltip-inline tooltipstered" data-simple-tooltip="%s">%s</span>]]]=]
local TEMPLATE_ROOT = [=[&lt;div class='Infobox Detailbox'&gt;%s%s&lt;/div&gt;]=]
local TEMPLATE_TOOLTIP_ROOT = [=[&lt;div class='Infobox Detailbox'&gt;%s&lt;/div&gt;]=]
local TEMPLATE_MAP = [=[&lt;b class='Header'&gt;%s&lt;/b&gt;%s]=]
local TEMPLATE_SVG = [=[&lt;svg width=&quot;100%%&quot; height=&quot;100%%&quot; viewBox=&quot;0 0 %d %d&quot; version=&quot;1.1&quot; xmlns=&quot;http://www.w3.org/2000/svg&quot; xmlns:xlink=&quot;http://www.w3.org/1999/xlink&quot;&gt;
&lt;use id=&quot;MapIMG&quot; xlink:href=&quot;#_MapIMG&quot; x=&quot;0&quot; y=&quot;0&quot; width=&quot;%dpx&quot; height=&quot;%dpx&quot; /&gt;
%s
%s
&lt;defs&gt;&lt;image id=&quot;_MapIMG&quot; width=&quot;%dpx&quot; height=&quot;%dpx&quot; xlink:href=&quot;{{filepath:%s}}&quot; /&gt;&lt;/defs&gt;
&lt;/svg&gt;]=]
local TEMPLATE_HERE = [=[&lt;circle cx=&quot;%s&quot; cy=&quot;%s&quot; r=&quot;15&quot; style=&quot;fill:#f0f;stroke:#000;stroke-width:2px;&quot; /&gt;]=]
local TEMPLATE_OTHER = [=[&lt;circle cx=&quot;%s&quot; cy=&quot;%s&quot; r=&quot;7.5&quot; style=&quot;fill:#ff0;stroke:#000;stroke-width:1px;&quot; /&gt;]=]
local TEMPLATE_ENEMY = [=[&lt;b class='SubHeader'&gt;The %s map&lt;/b&gt;&lt;i class='HeaderImage'&gt;&lt;img src='{{filepath:%s}}'&gt;&lt;/i&gt;]=]
local TEMPLATE_MISSING = [=[&lt;span style=&quot;color: red; font-weight: bold; font-size: larger;&quot;&gt;No area is named `%s`. Check for typo.&lt;/span&gt;]=]

local given = T.given

--- A name as a key: the case and the apostrophe's spelling do not matter.
local function key(name)
    name = mw.text.decode(mw.text.trim(name or ''))
    return mw.ustring.lower(name)
end

--- A world's name as a key: the case, hyphens and spaces do not matter, so
--- "Yum Yum Desert" and "Yum-Yum Desert" are one world.
local function worldKey(name)
    return (mw.ustring.lower(mw.text.trim(name or '')):gsub('[%s%-]+', ' '))
end

--- The number of the world a name spells, or nil.
function p.worldNumber(name)
    local wanted = worldKey(name)
    for _, world in ipairs(T.rows('Area', 'worlds')) do
        if worldKey(world.name) == wanted then return world.world end
    end
    return nil
end

--- The name of world number n as the wiki titles it, or nil.
function p.worldName(number)
    for _, world in ipairs(T.rows('Area', 'worlds')) do
        if world.world == number then return world.name end
    end
    return nil
end

local index

--- Every area, by name (the game's and the wiki's) and by world, with the
--- wiki's notes on it.
function p.index()
    if index then return index end
    -- Data:Area Notes, read once per page: Module:Area/notes returns it parsed,
    -- and mw.loadData keeps what a module returns for the rest of the page.
    local read = mw.loadData('Module:Area/Notes')
    local noted = {}
    for _, one in ipairs(read.notes) do
        if one.args[1] == 'areas' and one.args[2] then noted[one.args[2]] = one.args end
    end
    local byName, byWorld, worlds = {}, {}, {}
    for _, world in ipairs(T.rows('Area', 'worlds')) do
        worlds[world.world] = world
        byWorld[world.world] = {}
    end
    for _, area in ipairs(T.rows('Area', 'areas')) do
        local note = noted[area.name] or {}
        noted[area.name] = nil
        local one = {
            name = area.name,
            title = given(note.name) or area.name,
            world = area.world,
            id = given(note.id),
            link = given(note.link),
            node = area.node,
            x = area.x,
            y = area.y,
            unlockOnly = area.unlockOnly,
            constellation = area.constellation,
            wiki = false,
        }
        if not one.x and given(note.x) and given(note.y) then
            one.node, one.x, one.y, one.wiki = given(note.node) or 'area', tonumber(note.x), tonumber(note.y), true
        end
        byName[key(area.name)] = one
        if given(note.name) then byName[key(note.name)] = one end
        if byWorld[area.world] then table.insert(byWorld[area.world], one) end
    end
    local problems = {}
    for _, line in ipairs(read.problems) do
        problems[#problems + 1] = 'Data:Area Notes, ' .. line
    end
    local stray = {}
    for name, _ in pairs(noted) do stray[#stray + 1] = name end
    table.sort(stray)
    for _, name in ipairs(stray) do
        problems[#problems + 1] = 'Data:Area Notes: TableNote areas|' .. name .. ' matches no area'
    end
    index = { byName = byName, byWorld = byWorld, worlds = worlds, problems = problems, nodes = T.values('Area', 'values').nodes }
    return index
end

--- One area by any of its names, or nil.
function p.find(name)
    return p.index().byName[key(name)]
end

--- The centre of an area's node on its world's picture, or nil.
function p.centre(area)
    if not area.x then return nil end
    local node = T.values('Area', 'values').nodes[area.node]
    return area.x + node.width / 2, area.y + node.height / 2
end

local function mapHtml(area)
    local world = p.index().worlds[area.world]
    local svg = ''
    local x, y = p.centre(area)
    if world and x then
        local others = {}
        for _, one in ipairs(p.index().byWorld[area.world]) do
            local ox, oy = p.centre(one)
            if ox then others[#others + 1] = string.format(TEMPLATE_OTHER, ox, oy) end
        end
        svg = string.format(TEMPLATE_SVG, world.width, world.height, world.width, world.height,
            table.concat(others, '\n'), string.format(TEMPLATE_HERE, x, y),
            world.width, world.height, world.file)
    end
    return string.format(TEMPLATE_MAP, area.title, svg)
end

--- A name as the enemy tables key it: the apostrophe in either spelling removed.
local function enemyKey(name)
    return (mw.text.decode(name or ''):gsub("'", ''))
end

--- The monsters whose main area this is: EnemyData's (Module:Enemy), with an
--- area an EnemyNote gives on the monster's article taking its place.
local function enemyHtml(area)
    local out = {}
    local keys = string.format('"%s","%s"', enemyKey(area.name), enemyKey(area.title))
    local results = mw.ext.cargo.query(
        'EnemyData, EnemyNotes',
        'EnemyData.Page=Enemy',
        {
            join = 'EnemyData.PageKey=EnemyNotes.EnemyKey',
            where = 'EnemyData.Page<>"" AND (EnemyNotes.AreaKey IN (' .. keys .. ') OR ('
                .. '(EnemyNotes.AreaKey IS NULL OR EnemyNotes.AreaKey="") AND EnemyData.AreaKey IN (' .. keys .. ')))',
        }
    )
    for _, record in ipairs(results) do
        local page = mw.text.decode(record.Enemy)
        out[#out + 1] = string.format(TEMPLATE_ENEMY, page, page .. ' Idle.gif')
    end
    return table.concat(out)
end

--- Template:Area: the link to the area's place on the Worlds page, with its
--- world's map and its enemies on hover.
function p.run(frame)
    local shown = mw.text.decode(frame.args.Area or '')
    local area = p.find(shown)
    if not area then
        local root = string.format(TEMPLATE_MISSING, mw.text.nowiki(shown))
        return string.format(TEMPLATE_OUTER, shown, root, shown) .. '[[Category:Error Template Area]]'
    end
    local root = string.format(TEMPLATE_ROOT, mapHtml(area), enemyHtml(area))
    -- `text` and `link`: other words carrying the area's map, linked to another page.
    local text = mw.text.trim(frame.args.text or '')
    if text ~= '' then
        local link = mw.text.trim(frame.args.link or '')
        return string.format(TEMPLATE_LINKED, link ~= '' and link or ('Worlds#' .. area.title), root, text)
    end
    return string.format(TEMPLATE_OUTER, area.title, root, shown)
end

--- The hover maps alone, for a list of names separated by `;`.
function p.getAreaTooltipHtml(frame)
    local out = {}
    for _, name in ipairs(mw.text.split(mw.text.decode(frame.args[1] or ''), ';')) do
        local area = p.find(name)
        if area then
            out[#out + 1] = string.format(TEMPLATE_TOOLTIP_ROOT, mapHtml(area))
        end
    end
    return table.concat(out, '<hr>')
end

--- The notes on Data:Area Notes that match no area, as error lines.
function p.problems(frame)
    local out = {}
    for _, line in ipairs(p.index().problems) do
        out[#out + 1] = '<span class="error">' .. mw.text.nowiki(line) .. '</span>'
    end
    return table.concat(out, '\n')
end

return p
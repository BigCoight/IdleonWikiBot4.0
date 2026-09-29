-- A world's map, as the game's world map screen draws it, with the wiki's label
-- on each area; and the heading of an area's section on the Worlds page.
--
-- The picture is the game's own (File:<World> Area Map.png). Each area's node
-- is the game's glyph, placed where the game draws it, from
-- Module:Area/data.json; the labels, links and the wiki's spellings come from
-- Data:Area Notes (see Module:Area). An area a new build adds appears here when
-- the data page is refreshed.
--
-- p.map       #invoke:AreaMapDisplay|map|World=1: one world's map;
--             constellations=1 draws its constellations instead of its areas
-- p.section   Template:AreaSection (Area=...): an area's heading on the Worlds
--             page. Store templates are named here without braces: Cargo
--             re-parses a module page, and a call written in a comment stores.

local Area = require('Module:Area')

local p = {}

-- Each world's colours, dark then light: the wiki's, not the game's. A label is
-- white on the dark, bordered in the light (10.2:1 to 17.1:1 contrast).
local COLOURS = {
    [1] = { '#392927', '#C0985C' },
    [2] = { '#392827', '#C68D5C' },
    [3] = { '#272F39', '#85BACB' },
    [4] = { '#261C27', '#9F6671' },
    [5] = { '#372626', '#A5796B' },
    [6] = { '#2D4732', '#9FB582' },
    [7] = { '#1a1a2b', '#606895' },
}
local DEFAULT_COLOURS = { '#000000', '#FFFFFF' }

-- The map's stylesheet: how its pictures scale, and the world banners beside a
-- floated contents box.
local STYLES = 'Template:AreaMapDisplay/styles.css'

--- The anchor of a world's map on the page, which its jump links use.
local function mapAnchor(world)
    return world.anchor
end

--- A length on a world's picture as a share of the picture, so the map scales.
local function share(value, total)
    return string.format('%.3f%%', value / total * 100)
end

--- The map's box: the game's picture at its own size, or narrower when the
--- page is; everything on it is placed as a share of the picture.
local function mapBox(frame, world)
    local root = mw.html.create('div')
        :attr('id', mapAnchor(world))
        :addClass('areamap')
        :css({ ['max-width'] = world.width .. 'px', ['aspect-ratio'] = world.width .. ' / ' .. world.height })
    root:wikitext(frame:extensionTag('templatestyles', '', { src = STYLES }))
    root:tag('div')
        :addClass('areamap-picture')
        :wikitext('[[File:' .. world.file .. '|' .. world.width .. 'px|link=]]')
    return root
end

--- A picture placed on the map: `x`, `y` its top-left corner and `w`, `h` its
--- size on the world's picture.
local function place(root, world, x, y, w, h, title, file, link, alt)
    root:tag('div')
        :addClass('areamap-node')
        :attr('title', title)
        :css({ left = share(x, world.width), top = share(y, world.height),
               width = share(w, world.width), height = share(h, world.height) })
        :wikitext('[[File:' .. file .. '|' .. w .. 'px|link=' .. link .. '|' .. alt .. ']]')
end

--- A label under a point of the map.
local function label(root, world, x, y, text, link, dark, light)
    root:tag('div')
        :addClass('areamap-label')
        :css({ left = share(x, world.width), top = share(y, world.height),
               border = '1px solid ' .. light, ['background-color'] = dark })
        :wikitext('[[' .. link .. '|<span style="color:#FFFFFF">' .. text .. '</span>]]')
end

--- One world's map: the game's picture, a node and a label per area.
function p.map(frame)
    local index = Area.index()
    local number = tonumber(frame.args.World) or 1
    local world = index.worlds[number]
    if not world then
        return '<span class="error">Module:AreaMapDisplay: World=' ..
            mw.text.nowiki(tostring(frame.args.World)) .. ' is not a world</span>'
    end
    local root = mapBox(frame, world)
    if frame.args.constellations == '1' then
        return tostring(p.constellations(root, index, number))
    end
    local colours = COLOURS[number] or DEFAULT_COLOURS
    for _, area in ipairs(index.byWorld[number]) do
        if area.x then
            local node = index.nodes[area.node]
            place(root, world, area.x, area.y, node.width, node.height, area.title, node.file,
                '#' .. area.title, area.title)
            if area.id then
                label(root, world, area.x + node.width / 2, area.y + node.height, area.id,
                    '#' .. area.title, colours[1], colours[2])
            end
        end
    end
    return tostring(root)
end

--- The constellations of a world on its map: each one's own picture, as the
--- game shows it once done, at its map's node, with its name linked to its
--- place on Constellation Locations.
function p.constellations(root, index, number)
    local look = index.nodes.constellation
    local world = index.worlds[number]
    for _, area in ipairs(index.byWorld[number]) do
        local x, y = Area.centre(area)
        if area.constellation and x and not area.wiki then
            local link = 'Constellation Locations#' .. area.constellation
            place(root, world, x - look.width / 2, y - look.height / 2, look.width, look.height,
                area.constellation .. ': ' .. area.title, string.format(look.file, area.constellation),
                link, area.constellation)
            label(root, world, x, y + look.height / 2, area.constellation, link, '#0b1c33', '#7fb8e0')
        end
    end
    return root
end

--- An area's heading on the Worlds page: a jump to its world's map when the
--- map shows it, its label, and its name linked to its page.
function p.section(frame)
    local shown = mw.text.decode(frame.args.Area or '')
    local area = Area.find(shown)
    if not area then
        return '<span class="error">Module:AreaMapDisplay: no area is named ' ..
            mw.text.nowiki(shown) .. '</span>'
    end
    local world = Area.index().worlds[area.world]
    local div = mw.html.create('div'):attr('id', area.title):css('margin', '2em 0 -1em')
    if world and area.x then
        div:tag('span')
            :css({ ['font-size'] = '1.5rem', ['font-family'] = "'Idleon'" })
            :wikitext('[[#' .. mapAnchor(world) .. '|^ ]]')
    end
    local name = area.link and ('[[' .. area.link .. '|' .. area.title .. ']]') or area.title
    div:tag('h3'):css('display', 'inline'):wikitext(area.id and (area.id .. ' - ' .. name) or name)
    return tostring(div)
end

--- The old interface: each world's picture and colours, by world number.
function p.getWorldImageData()
    local out = {}
    for number, world in pairs(Area.index().worlds) do
        local colours = COLOURS[number] or DEFAULT_COLOURS
        out[number] = { image = world.file, color_text = colours[1], color_fill = colours[2] }
    end
    return out
end

return p
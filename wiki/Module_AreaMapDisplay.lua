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

--- The anchor of a world's map on the page, which its jump links use.
local function mapAnchor(world)
    return world.anchor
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
    local colours = COLOURS[number] or DEFAULT_COLOURS
    local root = mw.html.create('div')
        :attr('id', mapAnchor(world))
        :css({ position = 'relative', left = '0px', top = '0px',
               width = world.width .. 'px', height = world.height .. 'px' })
    root:tag('span')
        :css({ position = 'absolute', left = '0px', top = '0px', ['z-index'] = 0,
               width = world.width .. 'px', height = world.height .. 'px' })
        :wikitext('[[File:' .. world.file .. '|' .. world.width .. 'x' .. world.height .. 'px|link=]]')
    if frame.args.constellations == '1' then
        return tostring(p.constellations(root, index, number))
    end
    for _, area in ipairs(index.byWorld[number]) do
        if area.x then
            local node = index.nodes[area.node]
            root:tag('div')
                :attr('title', area.title)
                :css({ position = 'absolute', left = area.x .. 'px', top = area.y .. 'px',
                       width = node.width .. 'px', height = node.height .. 'px',
                       ['line-height'] = '0', ['z-index'] = 2 })
                :wikitext('[[File:' .. node.file .. '|' .. node.width .. 'x' .. node.height ..
                    'px|link=#' .. area.title .. '|' .. area.title .. ']]')
            if area.id then
                root:tag('div')
                    :css({ position = 'absolute', left = (area.x + node.width / 2) .. 'px',
                           top = (area.y + node.height) .. 'px', transform = 'translateX(-50%)',
                           ['z-index'] = 3, ['white-space'] = 'nowrap', ['line-height'] = '1',
                           padding = '0 2px', ['border-radius'] = '3px',
                           border = '1px solid ' .. colours[2], ['background-color'] = colours[1],
                           ['font-family'] = "'Helvetica', sans-serif", ['font-weight'] = 'bold',
                           ['font-size'] = '10px' })
                    :wikitext('[[#' .. area.title .. '|<span style="color:#FFFFFF">' ..
                        area.id .. '</span>]]')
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
    for _, area in ipairs(index.byWorld[number]) do
        local x, y = Area.centre(area)
        if area.constellation and x and not area.wiki then
            local left, top = x - look.width / 2, y - look.height / 2
            root:tag('div')
                :attr('title', area.constellation .. ': ' .. area.title)
                :css({ position = 'absolute', left = left .. 'px', top = top .. 'px',
                       width = look.width .. 'px', height = look.height .. 'px',
                       ['line-height'] = '0', ['z-index'] = 2 })
                :wikitext('[[File:' .. string.format(look.file, area.constellation) .. '|' ..
                    look.width .. 'x' .. look.height .. 'px|link=Constellation Locations#' ..
                    area.constellation .. '|' .. area.constellation .. ']]')
            root:tag('div')
                :css({ position = 'absolute', left = x .. 'px', top = (top + look.height) .. 'px',
                       transform = 'translateX(-50%)', ['z-index'] = 3, ['white-space'] = 'nowrap',
                       ['line-height'] = '1', padding = '0 2px', ['border-radius'] = '3px',
                       border = '1px solid #7fb8e0', ['background-color'] = '#0b1c33',
                       ['font-family'] = "'Helvetica', sans-serif", ['font-weight'] = 'bold',
                       ['font-size'] = '10px' })
                :wikitext('[[Constellation Locations#' .. area.constellation ..
                    '|<span style="color:#ffffff">' .. area.constellation .. '</span>]]')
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

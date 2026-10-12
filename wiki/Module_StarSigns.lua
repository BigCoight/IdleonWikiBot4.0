-- Draws the star signs from the data IdleonWikiBot publishes.
--
-- The data lives in the tables of Module:StarSigns/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
-- The wiki's own facts live on Data:Star Signs Notes (see Template:TableNote); a
-- sign's place on its chart (the # column) and the notes are among them.
--
-- p.signs   one chart's signs (chart=Chronus, Hydron or Seraph) as
--           {{Starsigns/row}} calls, in the game's order; raw=1 returns the calls
--           unexpanded. The table itself is opened by {{Starsigns/head}}.
-- p.chart   one chart as the game draws it (chart=Chronus, Hydron or Seraph),
--           each sign's icon at its place and its number from the notes under it.
-- p.constellations every constellation: map, requirement, points, the editors' notes

local T = require('Module:GameTable')

local p = T.subject('StarSigns', {})

-- Each chart's signs, as the game's positions: the charts hold 34, 30 and 30.
local CHARTS = { Chronus = { 0, 33 }, Hydron = { 34, 63 }, Seraph = { 64, 93 } }

-- A chance in percent as the page writes it: up to two decimals, no trailing zeros.
local function percent(chance)
    return (string.format('%.2f', chance):gsub('%.?0+$', '')) .. '%'
end

-- The fifth column: what the sign gives beyond its bonus, then the sign's note.
-- A Time Candy roll (a claim of at least candyHours hours rolls the sign's
-- chance, then one candy by these odds) and an item a kill drops while the
-- sign is equipped (one kill in dropOneIn).
local function gives(one, noted)
    local lines = {}
    if one.startsUnlocked then lines[#lines + 1] = 'Unlocked from the start' end
    if one.candy then
        local odds = {}
        for _, candy in ipairs(one.candy) do
            odds[#odds + 1] = percent(candy.chance) .. ' {{ItemDisplay|' .. candy.item .. '}}'
        end
        lines[#lines + 1] = 'A claim of ' .. one.candyHours .. '+ hours rolls for:<br>' .. table.concat(odds, '<br>')
    end
    if one.drop then
        lines[#lines + 1] = 'Each kill: 1 in ' .. mw.getContentLanguage():formatNum(one.dropOneIn)
            .. ' to drop {{ItemDisplay|' .. one.drop .. '}}'
    end
    if noted and noted ~= '' then lines[#lines + 1] = noted end
    return table.concat(lines, '<br>')
end

function p.signs(frame)
    local range = CHARTS[frame.args.chart or '']
    if not range then
        return '<span class="error">Module:StarSigns: chart=' .. mw.text.nowiki(tostring(frame.args.chart)) ..
            ' is not a star chart</span>'
    end
    local notes = T.notes('Data:Star Signs Notes')
    local out = {}
    for _, one in ipairs(T.rows('StarSigns', 'signs')) do
        if one.index >= range[1] and one.index <= range[2] then
            local note = notes.get('signs', one.name) or {}
            local function given(position, value)
                local noted = note[tostring(position)]
                return (noted and noted ~= '') and noted or value
            end
            -- The star sign screen writes in font 75, whose & is drawn as > (If Lv&60).
            local bonus = T.text((tostring(one.bonus):gsub('&', '>')))
            out[#out + 1] = '{{Starsigns/row|' .. given(1, '') .. '|' .. given(2, one.name) .. '|' ..
                given(3, bonus) .. '|' .. given(4, string.format('%.0f', one.cost)) .. '|' ..
                gives(one, note['5']) .. '}}'
        end
    end
    -- The three charts read one notes table: a note on another chart's sign is
    -- not a stray here.
    for _, one in ipairs(T.rows('StarSigns', 'signs')) do notes.get('signs', one.name) end
    for _, line in ipairs(notes.problems('signs')) do out[#out + 1] = line end
    local text = table.concat(out, '\n')
    if frame.args.raw == '1' then return text end
    return frame:preprocess(text)
end

--- One chart as the game's star chart draws it with every sign unlocked: the
--- chart's picture, each sign's icon where the game places it, and the sign's
--- number on the chart (the # column of Data:Star Signs Notes) under it.
function p.chart(frame)
    local chart
    for _, one in ipairs(T.rows('StarSigns', 'charts')) do
        if one.chart == frame.args.chart then chart = one end
    end
    if not chart then
        return '<span class="error">Module:StarSigns: chart=' .. mw.text.nowiki(tostring(frame.args.chart)) ..
            ' is not a star chart</span>'
    end
    local notes = T.notes('Data:Star Signs Notes')
    local root = mw.html.create('div')
        :css({ position = 'relative', width = chart.width .. 'px', height = chart.height .. 'px' })
    root:tag('span')
        :css({ position = 'absolute', left = '0px', top = '0px', ['z-index'] = 0 })
        :wikitext('[[File:' .. chart.file .. '|' .. chart.width .. 'x' .. chart.height .. 'px|link=]]')
    for _, one in ipairs(T.rows('StarSigns', 'signs')) do
        if one.row and one.row >= chart.first and one.row <= chart.last then
            local icon = one.row == chart.cosmos and chart.cosmosIcon or chart.icon
            local size = one.row == chart.cosmos and { chart.cosmosWidth, chart.cosmosHeight }
                or { chart.iconWidth, chart.iconHeight }
            root:tag('div')
                :attr('title', one.name)
                :css({ position = 'absolute', left = one.x .. 'px', top = one.y .. 'px',
                       ['line-height'] = '0', ['z-index'] = 2 })
                :wikitext('[[File:' .. icon .. '|' .. size[1] .. 'x' .. size[2] .. 'px|link=|' .. one.name .. ']]')
            local note = notes.get('signs', one.name) or {}
            local label = note['1']
            if label and label ~= '' then
                root:tag('div')
                    :attr('title', one.name)
                    :css({ position = 'absolute', left = (one.x + size[1] / 2) .. 'px',
                           top = (one.y + size[2]) .. 'px', transform = 'translateX(-50%)',
                           ['z-index'] = 3, ['white-space'] = 'nowrap', ['line-height'] = '1',
                           padding = '0 2px', ['border-radius'] = '3px', color = '#ffffff',
                           border = '1px solid #7fb8e0', ['background-color'] = '#0b1c33',
                           ['font-family'] = "'Helvetica', sans-serif", ['font-weight'] = 'bold',
                           ['font-size'] = '10px' })
                    :wikitext(label)
            end
        end
    end
    return tostring(root)
end

local constellationNotes
local function constellationReader()
    constellationNotes = constellationNotes or T.notes('Data:Star Signs Notes')
    return constellationNotes
end

-- A constellation's name as the wiki writes it and names its picture: A1 is A-1.
local function constellation(name)
    return (name:gsub('^(%a+)(%d+)$', '%1-%2'))
end

-- Every constellation in the game's order: its picture on hover, its map, its
-- requirement as the game writes it (without the screen's progress line), the
-- star chart points it gives, and the editors' notes on where it is; then the
-- points of them all.
function p.constellations(frame)
    local rows, total = {}, 0
    for _, one in ipairs(T.rows('StarSigns', 'constellations')) do
        local named = constellation(one.name)
        local requirement = mw.text.trim((one.requirement:gsub('%s*@%s*Progress:.*$', '')))
        rows[#rows + 1] = { key = one.name, cells = {
            name = '[[Constellation Locations#' .. named .. '|{{#simple-tooltip:' .. named ..
                '|<span class="Infobox Detailbox">[[File:' .. named .. '.png|200px|link=]]</span>}}]]',
            area = T.area(one.map), requirement = requirement, points = T.amount(one.points), notes = '',
        } }
        total = total + one.points
    end
    rows[#rows + 1] = { raw = '|colspan="3" style="text-align:right"|\'\'\'Total:\'\'\'||style="text-align:center"|' ..
        T.amount(total) .. '||' }
    local caption = frame.args.caption or 'Constellations'
    return T.draw(frame, { name = 'constellations', notes = constellationReader(), form = 'table',
        class = 'wikitable sortable mw-collapsible', style = 'width:100%;', caption = '<span id="' .. caption .. '">' .. caption .. '</span>',
        rows = rows, columns = {
            { id = 'name', head = 'Name', align = 'center' }, { id = 'area', head = 'Area', align = 'center' },
            { id = 'requirement', head = 'Requirement', align = 'center' }, { id = 'points', head = 'Star Chart Points', align = 'center' },
            { id = 'notes', head = 'Notes', align = 'center' } } })
end

return p
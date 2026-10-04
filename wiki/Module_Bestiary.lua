-- The Bestiary and its comparison table, drawn from the enemy data.
--
-- The data is Module:Enemy/data.json, written by IdleonWikiBot from the game's
-- own files. This module is presentation: which monsters a box holds, in the
-- game's order, and how a tile and a table row look. It reads the JSON directly,
-- so a page needs no Cargo table and one #invoke draws every box.
--
-- p.boxes  the Bestiary's boxes of tiles (box= draws one box, by its key; entry= names
--          the tile template to draw with, for a trial: Bestiary/entry by default)
-- p.table  Bestiary/Table: one comparison table per box that has stats
--
-- A box holds the monsters with an article whose category (or area) it names,
-- walked along the game's prev/next chain. The wiki's own facts are the lists
-- below: the picture files, the monsters with no picture yet, the monsters no
-- box holds, and the Dungeon box, whose order and rows the game data does not
-- hold.

local T = require('Module:GameTable')
local Numbers = require('Module:NumberFormater')
local Area = require('Module:Area')

local data = mw.loadJsonData('Module:Enemy/data.json')

local p = {}

--- The boxes, in the page's order. `category` or `area` selects the monsters;
--- `order = 'array'` keeps the data's order where the game gives no chain.
--- `caption` is the comparison table's caption; a box without one has no table.
local BOXES = {
    { key = 'World 1', header = 'BH_header.png', category = 'Blunder Hills', caption = 'Blunder Hills Enemies' },
    { key = 'World 2', header = 'YYD_header.png', category = 'Yum Yum Desert', caption = 'Yum Yum Desert Enemies' },
    { key = 'World 3', header = 'FT_header.png', category = 'Frostbite Tundra', caption = 'Frostbite Tundra Enemies' },
    { key = 'World 4', header = 'HN_header.png', category = 'Hyperion Nebula', caption = 'Hyperion Nebula Enemies' },
    { key = 'World 5', header = 'SP_header.png', category = "Smolderin' Plateau",
        caption = "Smolderin' Plateau Enemies" },
    { key = 'World 6', header = 'SV_header.png', category = 'Spirited Valley', caption = 'Spirited Valley Enemies' },
    { key = 'World 7', header = 'SD_header.png', category = 'Shimmerfin Deep', caption = 'Shimmerfin Deep Enemies' },
    { key = 'Boss', header = 'Boss_header.png', category = 'Bosses', caption = 'Boss Enemies' },
    { key = 'Events', header = 'Events_header.png', category = 'Event', order = 'array', caption = 'Event Enemies' },
    { key = 'Dungeon', header = 'Dungeon_header.png', dungeon = true },
    { key = 'The Rift', header = 'The Rift_header.png', area = 'The Rift', order = 'array' },
}

--- The Dungeon box: names as the wiki spells them, in the page's rows. The game
--- gives neither the order nor the rows, and Dungeon Frog and Blue Gigafrog are
--- the wiki's names for the dungeon's `frogG` and `frogBIG`, which the data holds
--- as Frog and Gigafrog; so those two have no row and their tiles no hover.
local DUNGEON = {
    { 'Dungeon Frog', 'Poisonic Frog', 'Blue Gigafrog', 'Globohopper', 'King Frog', 'Lava Slimer',
        'Chromatium Frog', 'Eldritch Croaker', 'Grandfrogger', 'Rotting Grandfrogger',
        'Forlorn Grandfrogger', 'Vengeful Grandfrogger' },
    { 'Target', 'Grumblo', 'Lazlo', 'Beefie', 'Cactopunk', 'Crescent Spud', 'Snakenhotep',
        'Enraged Snakenhotep', 'Inevitable Snakenhotep' },
    { 'Ice Guard', 'Glaciaxus', 'Golden Glaciaxus', 'Caustic Glaciaxus' },
}

--- A picture file other than `<page> Idle.gif`: its suffix and extension.
local PICTURE = {
    ['Flying Worm'] = { '_Walking', 'gif' }, ['Biggole Wurm'] = { '_Walking', 'gif' },
    ['Flombeige'] = { '_Walking', 'gif' },
    ['Amarok'] = { '_Bestiary', 'png' }, ['Efaunt'] = { '_Bestiary', 'png' },
    ['Chizoar'] = { '_Bestiary', 'png' }, ['Massive Troll'] = { '_Bestiary', 'png' },
    ['Kattlekruk'] = { '_(boss)', 'png' }, ['Emperor'] = { '_(boss)', 'png' },
}

--- Monsters that have an article and are in no box: Bandit Bob is the NPC's page.
local NOT_DRAWN = { Bandit_Bob = true }

--- Monsters with no picture uploaded yet (World 7's second half): the entry
--- template draws its own placeholder for them.
local function pictureless(one)
    return one.id:match('^w7b%d+$') ~= nil
end

local PLACEHOLDER = 'World_7_Embargo.gif'
local ICON = '40x40px'

--- A number written out in full: Numdisplay refuses an exponent below one and a
--- signed one above it.
local function positional(value)
    if value == math.floor(value) and math.abs(value) < 1e15 then
        return string.format('%d', value)
    end
    local text = string.format('%.15g', value)
    local mantissa, exponent = text:match('^(-?[%d%.]+)e([-+]%d+)$')
    if not mantissa then return text end
    exponent = tonumber(exponent)
    if exponent > 0 then return (text:gsub('e%+', 'e')) end
    local sign = mantissa:sub(1, 1) == '-' and '-' or ''
    local digits = mantissa:gsub('^-', ''):gsub('%.', '')
    return sign .. '0.' .. string.rep('0', -exponent - 1) .. digits
end

--- The game scales these stats in code: the infobox shows "Variable".
local function scaled(one)
    return one.scaled ~= nil
end

-- ---------------------------------------------------------------------------
-- Which monsters a box holds
-- ---------------------------------------------------------------------------

local function holds(box, one)
    if box.category then return one.category == box.category end
    return one.area == box.area
end

--- The monsters in the game's order: the prev/next chain from the one that has
--- no predecessor in the list, then any the chain does not reach.
local function chained(list)
    local byName = {}
    for _, one in ipairs(list) do byName[one.name] = one end
    local out, seen = {}, {}
    for _, one in ipairs(list) do
        if not (one.prev and byName[one.prev]) then
            local at = one
            while at and not seen[at.id] do
                seen[at.id] = true
                out[#out + 1] = at
                at = at.next and byName[at.next] or nil
            end
        end
    end
    for _, one in ipairs(list) do
        if not seen[one.id] then out[#out + 1] = one end
    end
    return out
end

local function monsters(box)
    local list = {}
    for _, one in ipairs(data.enemies) do
        if one.page and not NOT_DRAWN[one.id] and holds(box, one) then list[#list + 1] = one end
    end
    if box.order == 'array' then return list end
    return chained(list)
end

-- ---------------------------------------------------------------------------
-- A monster's picture and hover
-- ---------------------------------------------------------------------------

--- The article a monster's tile links to: a Dungeon monster has none in the data, and the
--- wiki's article takes the game's name.
local function title(one)
    return one.page or one.name
end

local function picture(one)
    local named = PICTURE[title(one)]
    return named and named[1] or '_Idle', named and named[2] or 'gif'
end

--- A stat as the hover and the table say it: the game's notation, or "Variable".
local function plainStat(one, value)
    if scaled(one) then return 'Variable' end
    if value == nil then return nil end
    return Numbers.formatnumber(positional(value))
end

--- The monster's hover box, as an item's hover is drawn: the details box written
--- as entities, for a `data-simple-tooltip` attribute. Figures are plain text: a
--- hover cannot sit inside the attribute.
local function hover(one)
    local function line(label, value)
        if value == nil or value == '' then return '' end
        return string.format('&lt;dt&gt;%s&lt;/dt&gt;&lt;dd&gt;%s&lt;/dd&gt;', label,
            (mw.ustring.gsub(tostring(value), '"', '&quot;')))
    end
    local suffix, extension = picture(one)
    local image = ''
    if not pictureless(one) then
        image = string.format("&lt;i class='HeaderImage'&gt;&lt;img src='{{filepath:%s%s.%s|nowiki}}'&gt;&lt;/i&gt;",
            title(one), suffix, extension)
    end
    local accuracy = one.accuracy or {}
    local respawn = one.scaled ~= 'crystal' and one.respawn ~= nil and Numbers.formatnumber(positional(one.respawn)) or nil
    return table.concat({
        string.format("&lt;div class='Infobox Detailbox'&gt;&lt;b class='Header'&gt;%s&lt;/b&gt;", title(one)),
        image,
        string.format("&lt;b class='SubHeader'&gt;%s&lt;/b&gt;&lt;dl&gt;", one.world or 'Monster'),
        line('Attack', plainStat(one, one.attack)),
        line('Health', plainStat(one, one.health)),
        line('5% Accuracy', plainStat(one, accuracy[1])),
        line('100% Accuracy', plainStat(one, accuracy[2])),
        line('Experience', plainStat(one, one.exp)),
        line('Def for 0', plainStat(one, one.defence0)),
        line('Respawn', respawn),
        line('Weakness', one.weakness),
        line('Area', one.area),
        '&lt;/dl&gt;&lt;/div&gt;',
    })
end

-- ---------------------------------------------------------------------------
-- The Bestiary
-- ---------------------------------------------------------------------------

--- One tile: Template:Bestiary/entry, kept, with its hover given and no background of its own
--- (Flat: other pages draw the tile with it).
local function tile(frame, one, name)
    local entry = frame.args.entry or 'Bestiary/entry'
    if not one then
        return frame:expandTemplate { title = entry, args = { Name = name, Flat = '1' } }
    end
    local suffix, extension = picture(one)
    return frame:expandTemplate { title = entry, args = {
        Name = title(one), Idle = suffix, Gif = extension, Tooltip = hover(one), Flat = '1',
        w7 = pictureless(one) and '1' or nil,
    } }
end

local function box(frame, spec)
    local tiles = {}
    if spec.dungeon then
        local byName = {}
        for _, one in ipairs(data.enemies) do
            if one.category == 'Dungeons' then byName[one.name] = one end
        end
        for row, names in ipairs(DUNGEON) do
            tiles[row] = {}
            for _, name in ipairs(names) do tiles[row][#tiles[row] + 1] = tile(frame, byName[name], name) end
        end
    else
        tiles[1] = {}
        for _, one in ipairs(monsters(spec)) do tiles[1][#tiles[1] + 1] = tile(frame, one) end
    end
    local rows = {}
    for row, list in ipairs(tiles) do rows[row] = table.concat(list, '\n  ') end
    -- The page draws each further Dungeon row as a row of tiles of its own.
    local content = '\n  ' .. table.concat(rows, '\n  </div>\n  <div class="mainpage-features tile-row">\n  ')
    return frame:expandTemplate { title = 'Special/FeaturesBox', args = {
        header = string.format('[[File:%s|link=|class=headerimg]]', spec.header), content = content } }
end

function p.boxes(frame)
    local only = frame.args.box
    local out = {}
    for _, spec in ipairs(BOXES) do
        if not only or only == spec.key then out[#out + 1] = box(frame, spec) end
    end
    return frame:preprocess(table.concat(out, '\n'))
end

-- ---------------------------------------------------------------------------
-- Bestiary/Table
-- ---------------------------------------------------------------------------

local COLUMNS = {
    { id = 'name', head = 'Name' },
    { id = 'image', head = 'Image', align = 'center', role = 'image' },
    { id = 'attack', head = 'Attack', align = 'center', role = 'number' },
    { id = 'health', head = 'Health', align = 'center', role = 'number' },
    { id = 'speed', head = 'Speed', align = 'center', role = 'number' },
    { id = 'accuracy5', head = 'Accuracy 5%', align = 'center', role = 'number' },
    { id = 'accuracy100', head = 'Accuracy 100%', align = 'center', role = 'number' },
    { id = 'defence0', head = 'Defense for 0', align = 'center', role = 'number' },
    { id = 'exp', head = 'Experience', align = 'center', role = 'number' },
    { id = 'respawn', head = 'Respawn', align = 'center', role = 'number' },
    { id = 'weakness', head = 'Weakness', align = 'center', role = 'plain' },
    { id = 'area', head = 'Area', role = 'plain' },
}

--- A stat's cell and its sort value: Numdisplay's text, the number to sort on.
local function stat(one, value)
    if scaled(one) then return 'Variable', '' end
    if value == nil then return '&mdash;', '' end
    return '{{Numdisplay|' .. positional(value) .. '}}', positional(value)
end

--- An area as a link to its place on the Worlds page. The map on hover (`{{Area}}`) is left
--- out: a table of 150 rows drawing one map each is too large for a page.
local function areaLink(name)
    if not name then return '&mdash;' end
    local found = Area.find(name)
    return string.format('[[Worlds#%s|%s]]', found and found.title or name, name)
end

local function row(one)
    local accuracy = one.accuracy or {}
    local cells, sorts = {}, {}
    local suffix, extension = picture(one)
    cells.name = '[[' .. one.page .. ']]'
    cells.image = pictureless(one) and string.format('[[File:%s|%s|link=%s]]', PLACEHOLDER, ICON, one.page)
        or string.format('[[File:%s%s.%s|%s|link=%s]]', one.page, suffix, extension, ICON, one.page)
    cells.attack, sorts.attack = stat(one, one.attack)
    cells.health, sorts.health = stat(one, one.health)
    cells.speed, sorts.speed = '{{Numdisplay|' .. positional(one.speed) .. '}}', positional(one.speed)
    cells.accuracy5, sorts.accuracy5 = stat(one, accuracy[1])
    cells.accuracy100, sorts.accuracy100 = stat(one, accuracy[2])
    cells.defence0, sorts.defence0 = stat(one, one.defence0)
    cells.exp, sorts.exp = stat(one, one.exp)
    if one.scaled == 'crystal' then
        cells.respawn, sorts.respawn = '&mdash;', ''
    else
        cells.respawn, sorts.respawn = stat({}, one.respawn)
    end
    cells.weakness = one.weakness
        and string.format('[[File:Weakness_%s.png|link=]] %s', one.weakness, one.weakness) or '&mdash;'
    cells.area = areaLink(one.area)
    local attrs = {}
    for _, column in ipairs(COLUMNS) do
        if sorts[column.id] ~= nil then
            attrs[column.id] = 'align="center" data-sort-value="' .. sorts[column.id] .. '"'
        end
    end
    return { key = one.page, cells = cells, attrs = attrs }
end

function p.table(frame)
    local only = frame.args.box
    local out = {}
    for _, spec in ipairs(BOXES) do
        if spec.caption and (not only or only == spec.key) then
            local rows = {}
            for _, one in ipairs(monsters(spec)) do rows[#rows + 1] = row(one) end
            out[#out + 1] = T.draw(frame, { name = spec.key, form = 'upgrade', class = 'wikitable sortable mw-collapsible stickyHeader',
                caption = string.format('<span id="%s">%s</span>', spec.caption, spec.caption),
                rows = rows, columns = COLUMNS })
        end
    end
    return table.concat(out, '\n')
end

return p

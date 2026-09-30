-- A monster's page: its infobox, its navigation bar and its drop table.
--
-- The data lives at Module:Enemy/data.json and is written by IdleonWikiBot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. What only the wiki knows about
-- a monster is on its own page: the infobox's area, world and type parameters,
-- and Template:EnemyNote.
--
-- p.infobox  Template:EnemyInfobox: the box, the navigation bar and the
--            Master Classes table; stores the monster's Enemies row
-- p.drops    Template:EnemyDropTable: every drop, shared tables expanded;
--            stores the NormalDropTables rows
--
-- Both store only on an article. Enemies and NormalDropTables are the tables
-- Template:InfoEnemy and Template:DropTable filled, kept filled for the pages
-- that still read them (Module:Area, Module:SourcesQuery, the DropTable pages).

local data = mw.loadJsonData('Module:Enemy/data.json')

local p = {}

local WORLD_NUMBER = {
    ['Blunder Hills'] = 1, ['Yum-Yum Desert'] = 2, ['Yum Yum Desert'] = 2, ['Frostbite Tundra'] = 3,
    ['Hyperion Nebula'] = 4, ["Smolderin' Plateau"] = 5, ['Spirited Valley'] = 6,
    ['Shimmerfin Deep'] = 7,
}
local RECIPE_TIER = { 'Beginner', 'Novice', 'Apprentice', 'Journeyman', 'Adept', 'Master', 'Virtuoso' }
local MEGA_PREFIX = 'Super'

local function given(value)
    if value == nil or value == '' then return nil end
    return value
end

local byPage
--- The row drawn on a page, by its article title.
local function find(title)
    if not byPage then
        byPage = {}
        for _, one in ipairs(data.enemies) do
            if one.page then byPage[one.page] = one end
        end
    end
    return byPage[title]
end

--- A number written out in full: Numdisplay and Chancedisplay refuse an
--- exponent below one and a signed one above it.
local function positional(value)
    if value == nil then return '' end
    if value == math.floor(value) and math.abs(value) < 1e15 then
        return string.format('%d', value)
    end
    if math.abs(value) >= 1e15 then
        return (string.format('%.15g', value):gsub('e%+', 'e'))
    end
    local text = string.format('%.20f', value):gsub('0+$', ''):gsub('%.$', '')
    return text
end

local function amount(value)
    return '{{Numdisplay|' .. positional(value) .. '}}'
end

local function chance(value)
    return '{{Chancedisplay|' .. positional(value) .. '}}'
end

--- The template's arguments, with any given to the #invoke itself on top.
local function arguments(frame)
    local out = {}
    local parent = frame:getParent()
    if parent then
        for key, value in pairs(parent.args) do out[key] = value end
    end
    for key, value in pairs(frame.args) do out[key] = value end
    return out
end

local function current()
    return mw.title.getCurrentTitle()
end

local function onArticle()
    return current().namespace == 0
end

-- ---------------------------------------------------------------------------
-- The infobox
-- ---------------------------------------------------------------------------

local function data_row(label, value)
    if not value or value == '' then return '' end
    return '<data><label>' .. label .. '</label><default>' .. value .. '</default></data>'
end

local function stat(one, field)
    if one.scaled then return 'Variable' end
    return amount(one[field])
end

local function worldLink(world)
    if not world then return nil end
    local number = WORLD_NUMBER[world]
    if not number then return '[[' .. world .. ']]' end
    return '[[Worlds#World ' .. number .. ' - ' .. world .. '|' .. world .. ']]'
end

local function areas(list)
    local out = {}
    for _, name in ipairs(list) do out[#out + 1] = '{{Area|' .. name .. '}}' end
    return table.concat(out, ', ')
end

local function gallery(page, idleOnly)
    local lines
    if idleOnly then
        lines = { page .. ' Idle.gif|Idle/Walking' }
    else
        lines = { page .. ' Idle.gif|Idle', page .. ' Walking.gif|Walking' }
    end
    lines[#lines + 1] = page .. ' Death.gif|Death'
    return '{{#tag:gallery|' .. table.concat(lines, '\n'):gsub('|', '{{!}}') .. '}}'
end

local function cardDrop(one)
    for _, drop in ipairs(one.drops) do
        if drop.kind == 'Card' then return drop.chance end
    end
    return nil
end

local function cardEffect(card)
    return (card.effect:gsub('{', positional(card.bonus)))
end

local function nav(one)
    local left, right = '', ''
    local function side(name)
        -- Not every monster has an icon uploaded; a missing one is left out
        -- rather than drawn as a broken link.
        local icon = mw.title.new('File:' .. name .. '_icon.png')
        if icon and icon.file and icon.file.exists then
            return string.format('[[File:%s_icon.png|16px|link=%s]] [[%s]]', name, name, name)
        end
        return string.format('[[%s]]', name)
    end
    if one.prev then left = string.format('[[File:ArrowLeft.png|15px|link=%s]]', one.prev) .. side(one.prev) end
    if one.next then right = side(one.next) .. string.format('[[File:ArrowRight.png|15px|link=%s]]', one.next) end
    return string.format("<div class='EnemyNav'><div class='EnemyNavLeft'>%s</div>"
        .. "<div class='EnemyNavCenter'>Enemies</div><div class='EnemyNavRight'>%s</div></div>", left, right)
end

local function store(frame, one, args)
    if not onArticle() or one.scaled == 'crystal' then return '' end
    frame:callParserFunction('#cargo_store', {
        '',
        _table = 'Enemies',
        Image = one.page .. ' Idle.gif',
        Attack = positional(one.attack),
        Accuracy5 = positional(math.ceil(one.defence * 0.5)),
        Accuracy100 = positional(math.ceil(one.defence * 1.5)),
        Health = positional(one.health),
        Defence = positional(one.defence),
        Speed = positional(one.speed),
        World = one.world or args.world or '',
        Areas = one.area or args.area or '',
        SpecialAreas = args.customarea or '',
        EXP = positional(one.exp),
        RespawnTime = positional(one.respawn),
        Defence0 = positional(one.defence0),
    })
    return ''
end

function p.infobox(frame)
    local args = arguments(frame)
    local title = given(args.enemy) or current().text
    local one = find(title)
    if not one then
        return '<strong class="error">No monster in Module:Enemy/data.json has the article "'
            .. title .. '".</strong>'
    end
    local page = one.page
    local out = { '<infobox><title><default>' .. page .. '</default></title>' }
    out[#out + 1] = '<panel><section><image><default>' .. gallery(page, given(args.idleonly)) .. '</default></image></section></panel>'
    out[#out + 1] = '<header>Information</header><panel><section><label>Monster Stats</label><group row-items="2">'
    out[#out + 1] = data_row('{{Icons|Attack Icon|17|text=Attack}}', stat(one, 'attack'))
    out[#out + 1] = data_row('{{Icons|HP Icon|18|text=Health}}', stat(one, 'health'))
    if one.accuracy then
        out[#out + 1] = data_row('{{Icons|Accuracy Icon|15|text=5% Accuracy}}',
            one.scaled and 'Variable' or amount(one.accuracy[1]))
        out[#out + 1] = data_row('100% Accuracy', one.scaled and 'Variable' or amount(one.accuracy[2]))
    end
    out[#out + 1] = data_row('Experience', stat(one, 'exp'))
    out[#out + 1] = data_row('Def for 0', one.scaled and 'Variable' or amount(one.defence0))
    out[#out + 1] = '</group>'
    out[#out + 1] = data_row('Respawn', one.scaled == 'crystal' and '' or amount(one.respawn))
    if one.weakness then
        out[#out + 1] = data_row('Weakness', string.format('[[File:Weakness_%s.png|link=]] <b>%s</b>',
            one.weakness, one.weakness))
    end
    if given(args.type) then out[#out + 1] = data_row('Type', args.type .. ' Monster') end
    out[#out + 1] = '</section>'
    local crystal = one.crystal
    if crystal and crystal.page then
        out[#out + 1] = '<section><label>Crystal Stats</label><group row-items="2">'
        out[#out + 1] = data_row('{{Icons|Attack Icon|17|text=Attack}}', amount(crystal.attack))
        out[#out + 1] = data_row('{{Icons|HP Icon|18|text=Health}}', amount(crystal.health))
        out[#out + 1] = data_row('{{Icons|Accuracy Icon|15|text=5% Accuracy}}', amount(crystal.accuracy[1]))
        out[#out + 1] = data_row('100% Accuracy', amount(crystal.accuracy[2]))
        out[#out + 1] = data_row('Experience', amount(crystal.exp))
        out[#out + 1] = data_row('Def for 0', amount(crystal.defence0))
        out[#out + 1] = '</group>' .. data_row('Name', '[[' .. crystal.page .. ']]') .. '</section>'
    end
    out[#out + 1] = '</panel>'
    if one.card then
        out[#out + 1] = '<group><header>Card Info</header>'
        out[#out + 1] = data_row('Card', '{{ItemDisplay|' .. one.card.name .. '|24px}}')
        out[#out + 1] = data_row('Effect', cardEffect(one.card))
        local dropped = cardDrop(one)
        if dropped then out[#out + 1] = data_row('Dropchance', chance(dropped)) end
        out[#out + 1] = '</group>'
    end
    out[#out + 1] = '<header>Location</header>'
    local world = one.world or given(args.world)
    out[#out + 1] = data_row('World', worldLink(world))
    if one.area then
        out[#out + 1] = data_row('Area', areas({ one.area }))
        if #one.alsoAreas > 0 then
            out[#out + 1] = data_row('Also the AFK target on', areas(one.alsoAreas))
        end
    elseif one.scaled == 'crystal' and world then
        out[#out + 1] = data_row('Area', 'Any ' .. worldLink(world) .. ' map')
    elseif given(args.area) then
        out[#out + 1] = data_row('Area', args.area)
    end
    out[#out + 1] = '</infobox>'
    local text = table.concat(out)
    if world then frame:callParserFunction('#vardefine', { 'World', world }) end
    local after = { nav(one) }
    if one.coins and not one.scaled then
        after[#after + 1] = frame:expandTemplate { title = 'MasterClassesMisc', args = { Amount = positional(one.coins) } }
    end
    after[#after + 1] = '{{#seo:|image=' .. page .. ' Idle.gif|description=Attack: '
        .. positional(one.attack) .. '&#10;Health: ' .. positional(one.health)
        .. '&#10;World: ' .. (world or '') .. '}}'
    if onArticle() then
        after[#after + 1] = '[[Category:Enemies]]'
        if given(args.type) then after[#after + 1] = '[[Category:' .. args.type .. ' Enemy]]' end
    end
    store(frame, one, args)
    return frame:preprocess(text .. table.concat(after, '\n'))
end

-- ---------------------------------------------------------------------------
-- The drop table
-- ---------------------------------------------------------------------------

local function gate(drop)
    local found = drop.gate
    if not found then return '' end
    if found.npc then
        return string.format(' ([[%s#%s|%s]])', found.npc, found.quest, found.npc)
    end
    if found.condition == 'none_held' then return ' (If none in inventory)' end
    return ' ' .. (found.text or '')
end

local function tooltip(name)
    return string.format('[[%s|<span class="simple-tooltip simple-tooltip-inline tooltipstered" '
        .. 'data-simple-tooltip="{{ItemDetails|%s|tooltip=yes}}">%s</span>]]', name, name, name)
end

--- The icon, the name and the quantity of one drop.
local function cells(drop, page)
    if drop.kind == 'Coin' then
        return '[[File:Coins.gif|link=Coins]]', 'Coin', amount(drop.quantity)
    elseif drop.kind == 'Card' then
        return '[[File:' .. drop.name .. '.png|link=Cards]]', '[[' .. drop.name .. ']]', '1'
    elseif drop.kind == 'Talent' then
        return '[[File:Special Talent Book.png|link=Special Talents]]',
            string.format('[[Special Talents#%s|%s (Special Talent Book)]]', drop.name, drop.name), '1'
    elseif drop.kind == 'Recipe' then
        local tier = RECIPE_TIER[drop.tab] or 'Unknown'
        return '[[File:' .. tier .. '_Recipe.png|link=' .. drop.name .. ']]', tooltip(drop.name), '1'
    end
    return '[[File:' .. drop.name .. '.png|link=' .. drop.name .. ']]', tooltip(drop.name), amount(drop.quantity)
end

local function separator(drop, effective)
    local mega = mw.ustring.sub(drop.table, 1, #MEGA_PREFIX) == MEGA_PREFIX
    local arrow = mega and 'Magenta' or 'Blue'
    local label = mega and 'Mega Rare Drops' or 'Rare Drops'
    return string.format('<tr><td colspan="4" class="drop-separator" style="text-align:center;">'
        .. '[[File:Arrow Down %s.png|link=]][[File:%s.png|link=%s]][[File:Arrow Down %s.png|link=]]<br/>'
        .. '{{Tooltip|text=[[File:Dungeon Loot Dice.png|18px|link=]]x%s:|Rolls x times}} %s - [[%s]]</td></tr>',
        arrow, label, drop.table, arrow, positional(drop.rolls), chance(effective), drop.table)
end

local function mainDrops(frame, name, source, rate, quantity, recipe)
    if not onArticle() then return end
    frame:expandTemplate { title = 'MainDrops', args = {
        name, source, positional(rate), positional(quantity), recipe = recipe and 'y' or nil } }
end

--- Rows for a list of drops at a multiplier, expanding each shared table in place.
local function rows(frame, list, times, out, depth, page, storing)
    for _, drop in ipairs(list) do
        local effective = drop.chance * times
        if drop.kind == 'SubTable' then
            out[#out + 1] = separator(drop, effective)
            if storing then mainDrops(frame, drop.table, page, drop.chance, drop.rolls) end
            local nested = data.tables[drop.table]
            if nested and depth < 3 then rows(frame, nested, effective, out, depth + 1, page, false) end
        else
            local icon, name, quantity = cells(drop, page)
            out[#out + 1] = string.format('<tr><td>%s</td><td>%s%s</td><td style="text-align:center;">%s</td>'
                .. '<td>%s</td></tr>', icon, name, gate(drop), quantity, chance(effective))
            if storing then
                local stored = drop.kind == 'Coin' and 'Coin' or drop.name
                mainDrops(frame, stored, page, drop.chance, drop.quantity or 1, drop.kind == 'Recipe')
            end
        end
    end
end

function p.drops(frame)
    local args = arguments(frame)
    local title = given(args.enemy) or current().text
    local one = find(title)
    if not one then
        return '<strong class="error">No monster in Module:Enemy/data.json has the article "'
            .. title .. '".</strong>'
    end
    local out = {
        '<table class="wikitable mw-collapsible CenterColumn1Image" style="min-width:60%">',
        '<caption class="nowrap">Droptable for ' .. one.page .. '</caption>',
        '<tr><th>Icon</th><th>Item</th><th>Quantity</th><th>Chance</th></tr>',
    }
    rows(frame, one.drops, 1, out, 0, one.page, true)
    out[#out + 1] = '</table>'
    if onArticle() then out[#out + 1] = '[[Category:Droptables]]' end
    return frame:preprocess(table.concat(out, '\n'))
end

return p
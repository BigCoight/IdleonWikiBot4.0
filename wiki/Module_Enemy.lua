-- A monster's page: its infobox, its navigation bar, its Master Classes table
-- and its drop table, and the Cargo tables they are drawn from.
--
-- The data lives at Module:Enemy/data.json and is written by IdleonWikiBot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store       Data:Enemies: one EnemyStore per monster (the EnemyData table)
-- p.storeDrops  Data:Enemy Drops: one EnemyDropStore per drop of each monster
--               and of each shared table (the EnemyDrops table); part=/of=
--               split the rows across pages
-- p.infobox     Template:EnemyInfobox: the box, the navigation bar and the
--               Master Classes table, from EnemyData and EnemyDrops
-- p.drops       Template:EnemyDropTable: every drop, shared tables expanded in
--               place; on an article, also the NormalDropTables rows
--               Template:MainDrops stored, for the pages that still read them.
--               With table=, a shared table's own rows, for its page; with id=,
--               the monster of that id (a boss difficulty with no article of
--               its own), and rolls= says how many times a kill rolls the list;
--               name= is the name its caption gives
-- p.sources     a shared table's sources: each monster that rolls it, and each
--               shared table that rolls it with that table's monsters
-- p.appendRows  Template:DropTable/append: a shared table's rows at a rate,
--               for the drop pages not drawn from the data yet
--
-- Where the game places a monster on no map, EnemyData holds the wiki's answer;
-- an EnemyNote on the monster's article (the EnemyNotes table) overrides it.

local T = require('Module:GameTable')
local p = {}

local WORLD_NUMBER = {
    ['Blunder Hills'] = 1, ['Yum-Yum Desert'] = 2, ['Yum Yum Desert'] = 2, ['Frostbite Tundra'] = 3,
    ['Hyperion Nebula'] = 4, ["Smolderin' Plateau"] = 5, ['Spirited Valley'] = 6,
    ['Shimmerfin Deep'] = 7,
}
local RECIPE_TIER = { 'Beginner', 'Novice', 'Apprentice', 'Journeyman', 'Adept', 'Master', 'Virtuoso' }
local MEGA_PREFIX = 'Super'
--- How each class's header is drawn in the Master Classes table.
--- The Master Classes, each with its colour: a tint behind its rows, the solid
--- colour as the bar down their left edge.
local CLASSES = {
    { name = 'Death Bringer', colour = '252, 173, 76', link = 'Death_Bringer#Wraith Form', form = 'Wraith Form' },
    { name = 'Wind Walker', colour = '143, 207, 255', link = 'Wind_Walker#Tempest Form', form = 'Tempest Mode' },
    { name = 'Arcane Cultist', colour = '218, 105, 255', link = 'Arcane Cultist#Arcane Form', form = 'Arcane Form' },
    { name = 'Royal Guardian', colour = '255, 215, 0', link = 'Royal Guardian' },
    -- Every class but the one a drop names: no icon and no page.
    { name = 'Other classes', colour = '160, 160, 160' },
}
--- The largest an item's icon is drawn, either way, in the drop and Master Classes tables.
local ICON = '36x36px'

local function given(value)
    if value == nil or value == '' then return nil end
    return value
end

--- A number written out in full: Numdisplay and Chancedisplay refuse an
--- exponent below one and a signed one above it.
local function positional(value)
    if value == nil then return '' end
    if value == math.floor(value) and math.abs(value) < 1e15 then
        return string.format('%d', value)
    end
    -- Fifteen significant figures: what a double holds, without its noise.
    local text = string.format('%.15g', value)
    local mantissa, exponent = text:match('^(-?[%d%.]+)e([-+]%d+)$')
    if not mantissa then return text end
    exponent = tonumber(exponent)
    if exponent > 0 then return (text:gsub('e%+', 'e')) end
    local sign = mantissa:sub(1, 1) == '-' and '-' or ''
    local digits = mantissa:gsub('^-', ''):gsub('%.', '')
    return sign .. '0.' .. string.rep('0', -exponent - 1) .. digits
end

local function amount(value)
    return '{{Numdisplay|' .. value .. '}}'
end

local function chance(value)
    return '{{Chancedisplay|' .. value .. '}}'
end

--- A name as a Cargo key: the apostrophe in either spelling removed.
local function key(name)
    return (mw.text.decode(name or ''):gsub("'", ''))
end

--- The template's arguments, with any given to the #invoke itself on top.
local function arguments(frame)
    local out = {}
    local parent = frame:getParent()
    if parent then
        for name, value in pairs(parent.args) do out[name] = value end
    end
    for name, value in pairs(frame.args) do out[name] = value end
    return out
end

local function onArticle()
    return mw.title.getCurrentTitle().namespace == 0
end

-- ---------------------------------------------------------------------------
-- Storing, from the JSON
-- ---------------------------------------------------------------------------

local function text(value)
    if value == nil then return '' end
    if type(value) == 'number' then return positional(value) end
    return tostring(value)
end

--- One monster's EnemyData row, as EnemyStore's parameters.
local function enemyArgs(one)
    local card, crystal = one.card or {}, one.crystal or {}
    local accuracy, crystalAccuracy = one.accuracy or {}, crystal.accuracy or {}
    local cardChance
    for _, drop in ipairs(one.drops) do
        if drop.kind == 'Card' then cardChance = drop.chance end
    end
    local also = {}
    for _, name in ipairs(one.alsoAreas) do also[#also + 1] = name end
    return {
        Id = one.id, Page = text(one.page), PageKey = key(text(one.page)), Name = one.name,
        TitledBy = text(one.titledBy), Skill = text(one.skill), Link = text(one.link), Label = text(one.label),
        Category = text(one.category), World = text(one.world),
        Area = text(one.area), AreaKey = key(text(one.area)), AlsoAreas = table.concat(also, ';'),
        AlsoFound = text(one.where), PlacedBy = text(one.placedBy),
        Speed = text(one.speed), Respawn = text(one.respawn), Attack = text(one.attack),
        Health = text(one.health), Defence = text(one.defence), Exp = text(one.exp),
        Accuracy5 = text(accuracy[1]), Accuracy100 = text(accuracy[2]), Defence0 = text(one.defence0),
        Scaled = text(one.scaled), Coins = text(one.coins), Weakness = text(one.weakness),
        CardItem = text(card.item), CardName = text(card.name),
        CardEffect = card.effect and (card.effect:gsub('{', positional(card.bonus))) or '',
        CardChance = text(cardChance), Prev = text(one.prev), Next = text(one.next),
        CrystalId = text(crystal.id), CrystalPage = text(crystal.page), CrystalAttack = text(crystal.attack),
        CrystalHealth = text(crystal.health), CrystalDefence = text(crystal.defence),
        CrystalExp = text(crystal.exp), CrystalAccuracy5 = text(crystalAccuracy[1]),
        CrystalAccuracy100 = text(crystalAccuracy[2]), CrystalDefence0 = text(crystal.defence0),
    }
end

--- One drop's EnemyDrops row, as EnemyDropStore's parameters.
local function dropArgs(source, kind, ordering, drop)
    local gate = drop.gate or {}
    return {
        Source = source, SourceKind = kind, Ordering = tostring(ordering),
        Kind = drop.class and 'Class' or drop.kind, Class = text(drop.class), Item = text(drop.item),
        Name = text(drop.name), Tab = text(drop.tab), Quantity = text(drop.quantity), Most = text(drop.most),
        Chance = text(drop.chance), SubTable = text(drop.table), Rolls = text(drop.rolls),
        GateNpc = text(gate.npc), GateQuest = text(gate.quest), GateCondition = text(gate.condition),
        GateText = text(gate.text),
    }
end

function p.store(frame)
    local data = mw.loadJsonData('Module:Enemy/data.json')
    for _, one in ipairs(data.enemies) do
        frame:expandTemplate { title = 'EnemyStore', args = enemyArgs(one) }
    end
    return ''
end

function p.storeDrops(frame)
    local data = mw.loadJsonData('Module:Enemy/data.json')
    local part, of = tonumber(frame.args.part) or 1, tonumber(frame.args.of) or 1
    local at = 0
    local function mine()
        at = at + 1
        return (at - 1) % of == part - 1
    end
    for _, one in ipairs(data.enemies) do
        if mine() then
            local ordering = 0
            for _, drop in ipairs(one.drops) do
                ordering = ordering + 1
                frame:expandTemplate { title = 'EnemyDropStore', args = dropArgs(one.id, 'Enemy', ordering, drop) }
            end
            for _, drop in ipairs(one.classDrops) do
                ordering = ordering + 1
                frame:expandTemplate { title = 'EnemyDropStore', args = dropArgs(one.id, 'Enemy', ordering, drop) }
            end
        end
    end
    for name, list in pairs(data.tables) do
        if mine() then
            for ordering, drop in ipairs(list) do
                frame:expandTemplate { title = 'EnemyDropStore', args = dropArgs(name, 'Table', ordering, drop) }
            end
        end
    end
    return ''
end

-- ---------------------------------------------------------------------------
-- Reading, from Cargo
-- ---------------------------------------------------------------------------

local ENEMY_FIELDS = 'Id,Page,Name,Category,World,Area,AlsoAreas,AlsoFound,PlacedBy,Speed,Respawn,Attack,Health,'
    .. 'Defence,Exp,Accuracy5,Accuracy100,Defence0,Scaled,Coins,Weakness,CardItem,CardName,CardEffect,'
    .. 'CardChance,Prev,Next,CrystalId,CrystalPage,CrystalAttack,CrystalHealth,CrystalDefence,CrystalExp,'
    .. 'CrystalAccuracy5,CrystalAccuracy100,CrystalDefence0'
local DROP_FIELDS = 'Kind,Class,Item,Name,Tab,Quantity,Most,Chance,SubTable,Rolls,GateNpc,GateQuest,'
    .. 'GateCondition,GateText'

local function decoded(row)
    local out = {}
    for name, value in pairs(row) do out[name] = given(mw.text.decode(value)) end
    return out
end

--- The monster of an id, which a boss difficulty with no article is found by.
local function enemyById(id)
    local found = mw.ext.cargo.query('EnemyData', ENEMY_FIELDS, { where = 'Id="' .. key(id) .. '"', limit = 1 })
    return found[1] and decoded(found[1]) or nil
end

--- The monster drawn on a page, with any EnemyNote on its article on top.
local function enemy(title)
    local found = mw.ext.cargo.query('EnemyData', ENEMY_FIELDS,
        { where = 'PageKey="' .. key(title) .. '"', limit = 1 })
    if not found[1] then return nil end
    local one = decoded(found[1])
    local note = mw.ext.cargo.query('EnemyNotes', 'Area,World,AlsoFound',
        { where = 'EnemyKey="' .. key(one.Page) .. '"', limit = 1 })[1]
    if note then
        note = decoded(note)
        one.Area = note.Area or one.Area
        one.World = note.World or one.World
        one.AlsoFound = note.AlsoFound or one.AlsoFound
        if note.Area or note.World or note.AlsoFound then one.PlacedBy = 'note' end
    end
    return one
end

local stored = {}
--- A monster's or a shared table's rows, in the game's order.
local function dropsOf(source, kind)
    local cached = stored[kind .. ':' .. source]
    if cached then return cached end
    local rows = {}
    for _, row in ipairs(mw.ext.cargo.query('EnemyDrops', DROP_FIELDS, {
        where = 'Source="' .. source .. '" AND SourceKind="' .. kind .. '"',
        orderBy = 'Ordering', limit = 500 })) do
        rows[#rows + 1] = decoded(row)
    end
    stored[kind .. ':' .. source] = rows
    return rows
end

-- ---------------------------------------------------------------------------
-- The infobox
-- ---------------------------------------------------------------------------

local function data_row(label, value)
    if not value or value == '' then return '' end
    return '<data><label>' .. label .. '</label><default>' .. value .. '</default></data>'
end

local function stat(one, value)
    if one.Scaled then return 'Variable' end
    return value and amount(value) or nil
end

local function worldLink(world)
    if not world then return nil end
    local number = WORLD_NUMBER[world]
    if not number then return '[[' .. world .. ']]' end
    return '[[Worlds#World ' .. number .. ' - ' .. world .. '|' .. world .. ']]'
end

local function areaList(list)
    local out = {}
    for _, name in ipairs(list) do out[#out + 1] = '{{Area|' .. name .. '}}' end
    return table.concat(out, ', ')
end

local function split(list)
    local out = {}
    for name in mw.text.gsplit(list or '', '[;,]') do
        name = mw.text.trim(name)
        if name ~= '' then out[#out + 1] = name end
    end
    return out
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
    if one.Prev then left = string.format('[[File:ArrowLeft.png|15px|link=%s]]', one.Prev) .. side(one.Prev) end
    if one.Next then right = side(one.Next) .. string.format('[[File:ArrowRight.png|15px|link=%s]]', one.Next) end
    return string.format("<div class='EnemyNav'><div class='EnemyNavLeft'>%s</div>"
        .. "<div class='EnemyNavCenter'>Enemies</div><div class='EnemyNavRight'>%s</div></div>", left, right)
end

--- The Master Classes table: what a kill gives each class, from the class rows.
local function masterClasses(frame, rows)
    local byClass = {}
    for _, row in ipairs(rows) do
        if row.Kind == 'Class' then
            byClass[row.Class] = byClass[row.Class] or {}
            table.insert(byClass[row.Class], row)
        end
    end
    local drawn = {}
    for _, class in ipairs(CLASSES) do
        local list = byClass[class.name]
        if list then
            local bar = string.format('border-left: 4px solid rgb(%s);', class.colour)
            local icon = class.link and string.format('[[File:%s_Class_Icon.png|28x28px|link=%s]] ',
                (class.name:gsub(' ', '_')), class.link) or ''
            local form = class.form and string.format(' <small>(in [[%s|%s]])</small>', class.link, class.form) or ''
            drawn[#drawn + 1] = { raw = string.format('|- class="gt-group"\n! colspan="4" style="%s background: rgba(%s, 0.35); '
                .. 'text-align: left;" | %s%s%s', bar, class.colour, icon, class.name, form) }
            for _, row in ipairs(list) do
                local quantity = row.Quantity and amount(row.Quantity) or '1'
                if row.Most then quantity = quantity .. ' ×1–' .. row.Most end
                drawn[#drawn + 1] = { key = class.name .. ' ' .. row.Name,
                    line = string.format(' style="background: rgba(%s, 0.12);"', class.colour),
                    attrs = { icon = string.format('style="%s text-align: center; width: 44px;"', bar) },
                    cells = { icon = string.format('[[File:%s.png|%s|link=%s]]', row.Name, ICON, row.Name),
                        item = '[[' .. row.Name .. ']]', amount = quantity,
                        chance = tonumber(row.Chance) == 1 and 'Every kill' or chance(row.Chance) } }
            end
        end
    end
    if #drawn == 0 then return '' end
    return T.draw(frame, { name = 'classes', class = 'wikitable mw-collapsible mw-collapsed', style = 'min-width: 60%;',
        caption = "Master Classes' Related Info", rows = drawn, columns = { { id = 'icon', head = 'Icon' },
            { id = 'item', head = 'Item' }, { id = 'amount', head = 'Amount', align = 'center' },
            { id = 'chance', head = 'Chance' } } })
end

function p.infobox(frame)
    local args = arguments(frame)
    local title = given(args.enemy) or mw.title.getCurrentTitle().text
    local one = enemy(title)
    if not one then
        return '<strong class="error">No monster in the EnemyData table has the article "' .. title .. '".</strong>'
    end
    local page = one.Page
    local out = { '{{TableNotes|note=EnemyNote}}' .. '<templatestyles src="Template:Infobox/styles.css" /><infobox><title><default>' .. page .. '</default></title>' }
    out[#out + 1] = '<panel><section><image><default>' .. gallery(page, given(args.idleonly))
        .. '</default></image></section></panel>'
    out[#out + 1] = '<header>Information</header><panel><section><label>Monster Stats</label><group row-items="2">'
    out[#out + 1] = data_row('{{Icons|Attack Icon|17|text=Attack}}', stat(one, one.Attack))
    out[#out + 1] = data_row('{{Icons|HP Icon|18|text=Health}}', stat(one, one.Health))
    out[#out + 1] = data_row('{{Icons|Accuracy Icon|15|text=5% Accuracy}}', stat(one, one.Accuracy5))
    out[#out + 1] = data_row('100% Accuracy', stat(one, one.Accuracy100))
    out[#out + 1] = data_row('Experience', stat(one, one.Exp))
    out[#out + 1] = data_row('Def for 0', stat(one, one.Defence0))
    out[#out + 1] = '</group>'
    out[#out + 1] = data_row('Respawn', one.Scaled ~= 'crystal' and one.Respawn and amount(one.Respawn) or nil)
    if one.Weakness then
        out[#out + 1] = data_row('Weakness', string.format('[[File:Weakness_%s.png|link=]] <b>%s</b>',
            one.Weakness, one.Weakness))
    end
    if given(args.type) then out[#out + 1] = data_row('Type', args.type .. ' Monster') end
    out[#out + 1] = '</section>'
    if one.CrystalPage then
        out[#out + 1] = '<section><label>Crystal Stats</label><group row-items="2">'
        out[#out + 1] = data_row('{{Icons|Attack Icon|17|text=Attack}}', amount(one.CrystalAttack))
        out[#out + 1] = data_row('{{Icons|HP Icon|18|text=Health}}', amount(one.CrystalHealth))
        out[#out + 1] = data_row('{{Icons|Accuracy Icon|15|text=5% Accuracy}}', amount(one.CrystalAccuracy5))
        out[#out + 1] = data_row('100% Accuracy', amount(one.CrystalAccuracy100))
        out[#out + 1] = data_row('Experience', amount(one.CrystalExp))
        out[#out + 1] = data_row('Def for 0', amount(one.CrystalDefence0))
        out[#out + 1] = '</group>' .. data_row('Name', '[[' .. one.CrystalPage .. ']]') .. '</section>'
    end
    out[#out + 1] = '</panel>'
    if one.CardName then
        out[#out + 1] = '<group><header>Card Info</header>'
        out[#out + 1] = data_row('Card', '{{ItemDisplay|' .. one.CardName .. '|24px}}')
        out[#out + 1] = data_row('Effect', one.CardEffect)
        if one.CardChance then out[#out + 1] = data_row('Dropchance', chance(one.CardChance)) end
        out[#out + 1] = '</group>'
    end
    out[#out + 1] = '<header>Location</header>'
    out[#out + 1] = data_row('World', worldLink(one.World))
    if one.Area then
        out[#out + 1] = data_row('Area', areaList({ one.Area }))
        local also = split(one.AlsoAreas)
        if #also > 0 then out[#out + 1] = data_row('Also the AFK target on', areaList(also)) end
    elseif one.Scaled == 'crystal' and one.World then
        out[#out + 1] = data_row('Area', 'Any ' .. worldLink(one.World) .. ' map')
    end
    out[#out + 1] = data_row('Also found', one.AlsoFound)
    out[#out + 1] = '</infobox>'
    local after = { nav(one), masterClasses(frame, dropsOf(one.Id, 'Enemy')) }
    after[#after + 1] = '{{#seo:|image=' .. page .. ' Idle.gif|description=Attack: '
        .. (one.Attack or '') .. '&#10;Health: ' .. (one.Health or '') .. '&#10;World: ' .. (one.World or '') .. '}}'
    if onArticle() then
        after[#after + 1] = '[[Category:Enemies]]'
        if given(args.type) then after[#after + 1] = '[[Category:' .. args.type .. ' Enemy]]' end
    end
    return frame:preprocess(table.concat(out) .. table.concat(after, '\n'))
end

-- ---------------------------------------------------------------------------
-- The drop table
-- ---------------------------------------------------------------------------

local function gate(drop)
    if drop.GateNpc then
        return string.format(' ([[%s#%s|%s]])', drop.GateNpc, drop.GateQuest or '', drop.GateNpc)
    end
    if drop.GateCondition == 'none_held' then return ' (If none in inventory)' end
    local text = drop.GateText and (' ' .. drop.GateText) or ''
    -- A boss kill adds these once, after rolling its list.
    if drop.GateCondition == 'per_kill' then return ' (Once per kill)' .. text end
    return text
end

local function tooltip(name)
    return string.format('[[%s|<span class="simple-tooltip simple-tooltip-inline tooltipstered" '
        .. 'data-simple-tooltip="{{ItemDetails|%s|tooltip=yes}}">%s</span>]]', name, name, name)
end

--- The icon, the name and the quantity of one drop.
local function cells(drop)
    local function icon(file, link)
        return string.format('[[File:%s|%s|link=%s]]', file, ICON, link)
    end
    if drop.Kind == 'Coin' then
        return icon(mw.loadJsonData('Module:Enemy/data.json').pictures.coin, 'Coins'), 'Coin', amount(drop.Quantity)
    elseif drop.Kind == 'Card' then
        return icon(drop.Name .. '.png', 'Cards'), '[[' .. drop.Name .. ']]', '1'
    elseif drop.Kind == 'Talent' then
        return icon(mw.loadJsonData('Module:Enemy/data.json').pictures.talentBook, 'Special Talents'),
            string.format('[[Special Talents#%s|%s (Special Talent Book)]]', drop.Name, drop.Name), '1'
    elseif drop.Kind == 'Recipe' then
        local tier = RECIPE_TIER[tonumber(drop.Tab)] or 'Unknown'
        return icon(tier .. '_Recipe.png', drop.Name), tooltip(drop.Name), '1'
    end
    return icon(drop.Name .. '.png', drop.Name), tooltip(drop.Name), amount(drop.Quantity)
end

-- A shared table's heading inside the drops: its rolls and its chance.
local function separator(drop, effective)
    local mega = mw.ustring.sub(drop.SubTable, 1, #MEGA_PREFIX) == MEGA_PREFIX
    local arrow = mega and 'Magenta' or 'Blue'
    local label = mega and 'Mega Rare Drops' or 'Rare Drops'
    local inside = string.format('[[File:Arrow Down %s.png|link=]][[File:%s.png|link=%s]]'
        .. '[[File:Arrow Down %s.png|link=]]<br/>{{Tooltip|text=[[File:Dungeon Loot Dice.png|18px|link=]]x%s:|'
        .. 'Rolls x times}} %s - [[%s]]', arrow, label, drop.SubTable, arrow, drop.Rolls or '1',
        chance(positional(effective)), drop.SubTable)
    return { raw = '|- class="gt-group"\n| colspan="4" class="drop-separator" style="text-align:center;" | ' .. inside,
        html = '<tr><td colspan="4" class="drop-separator" style="text-align:center;">' .. inside .. '</td></tr>' }
end

local function mainDrops(frame, name, source, rate, quantity, recipe)
    if not onArticle() then return end
    frame:expandTemplate { title = 'MainDrops', args = {
        name, source, rate, quantity or '1', recipe = recipe and 'y' or nil } }
end

--- Rows for a list of drops at a multiplier, expanding each shared table in place.
local function rows(frame, list, times, out, depth, page, storing)
    for _, drop in ipairs(list) do
        if drop.Kind ~= 'Class' then
            local effective = tonumber(drop.Chance) * times
            if drop.Kind == 'SubTable' then
                out[#out + 1] = separator(drop, effective)
                if storing then mainDrops(frame, drop.SubTable, page, drop.Chance, drop.Rolls) end
                if depth < 3 then
                    rows(frame, dropsOf(drop.SubTable, 'Table'), effective, out, depth + 1, page, false)
                end
            else
                local icon, name, quantity = cells(drop)
                out[#out + 1] = { key = drop.Name or drop.Kind, cells = { icon = icon, item = name .. gate(drop),
                    quantity = quantity, chance = chance(positional(effective)) } }
                if storing then
                    mainDrops(frame, drop.Kind == 'Coin' and 'Coin' or drop.Name, page, drop.Chance, drop.Quantity,
                        drop.Kind == 'Recipe')
                end
            end
        end
    end
end

local DROP_COLUMNS = { { id = 'icon', head = 'Icon', align = 'center' }, { id = 'item', head = 'Item' },
    { id = 'quantity', head = 'Quantity', align = 'center' }, { id = 'chance', head = 'Chance' } }

-- A droptable: its rows, with each shared table's rows under its heading.
local function dropTable(frame, caption, drawn)
    -- Always cards, whatever the rows read like.
    local out = T.draw(frame, { name = 'drops', form = 'upgrade', class = 'wikitable mw-collapsible CenterColumn1Image',
        style = 'min-width:60%', caption = caption, rows = drawn, columns = DROP_COLUMNS })
    if onArticle() then out = out .. '\n[[Category:Droptables]]' end
    return out
end

--- The one monster the game gives this name, which a page with no EnemyData article (a
--- skilling node) is found by. Nil where none or more than one has it: each Spelunking
--- node shares its name with a second entry, so its page gives the id.
local function enemyByName(name)
    local found = mw.ext.cargo.query('EnemyData', ENEMY_FIELDS,
        { where = 'Name="' .. (name:gsub('"', '\\"')) .. '"', limit = 2 })
    return #found == 1 and decoded(found[1]) or nil
end

function p.drops(frame)
    local args = arguments(frame)
    -- A shared table's own page: its rows, as a monster rolling it once would see them.
    if given(args.table) then
        local drawn = {}
        rows(frame, dropsOf(args.table, 'Table'), 1, drawn, 0, args.table, false)
        return dropTable(frame, 'Droptable for ' .. args.table, drawn)
    end
    local title = given(args.enemy) or mw.title.getCurrentTitle().text
    local one = given(args.id) and enemyById(args.id) or (not given(args.id) and enemy(title))
    -- A page titled with the game's name for a monster that has no article of its own.
    local byName = not one and not given(args.id) and enemyByName(title)
    one = one or byName
    if not one then
        if given(args.id) then
            return '<strong class="error">No monster in the EnemyData table has the id "' .. args.id .. '".</strong>'
        end
        return '<strong class="error">No monster in the EnemyData table has the article or the name "' .. title ..
            '", or more than one has the name. Give the id: {{EnemyDropTable|id=Bug7|name=Bee Hive}}.</strong>'
    end
    local name = given(args.name) or one.Page or (byName and mw.title.getCurrentTitle().subpageText) or one.Name
    local rolled = tonumber(args.rolls)
    local caption = 'Droptable for ' .. name
    if rolled and rolled > 1 then caption = caption .. ' (rolled ' .. rolled .. ' times per kill)' end
    local drawn = {}
    rows(frame, dropsOf(one.Id, 'Enemy'), 1, drawn, 0, name, true)
    return dropTable(frame, caption, drawn)
end

--- Everything that rolls a shared table: each monster, at its chance and rolls,
--- and each shared table that rolls it, with the monsters that roll that one.
local function rollers(name)
    local found = {}
    for _, row in ipairs(mw.ext.cargo.query('EnemyDrops,EnemyData',
        'EnemyDrops.Source=Source,EnemyDrops.SourceKind=SourceKind,EnemyDrops.Chance=Chance,'
            .. 'EnemyDrops.Rolls=Rolls,EnemyData.Label=Label,EnemyData.Link=Link',
        { join = 'EnemyDrops.Source=EnemyData.Id',
          where = 'EnemyDrops.Kind="SubTable" AND EnemyDrops.SubTable="' .. name .. '"',
          orderBy = 'EnemyData.Label', limit = 500 })) do
        found[#found + 1] = decoded(row)
    end
    return found
end

local function sourceName(row)
    if row.SourceKind == 'Table' then return '[[' .. row.Source .. ']]' end
    if row.Link and row.Label then return '[[' .. row.Link .. '|' .. row.Label .. ']]' end
    return row.Label or row.Source
end

--- Template:DropTable/sources: the sources of a shared table, for its own page.
function p.sources(frame)
    local args = arguments(frame)
    local name = given(args.table) or mw.title.getCurrentTitle().text
    local drawn = {}
    for _, row in ipairs(rollers(name)) do
        drawn[#drawn + 1] = { key = row.Source, cells = { source = sourceName(row), rolls = '×' .. (row.Rolls or '1'),
            chance = chance(row.Chance) } }
        if row.SourceKind == 'Table' then
            for _, inner in ipairs(rollers(row.Source)) do
                if inner.SourceKind ~= 'Table' then
                    drawn[#drawn + 1] = { key = row.Source .. ' ' .. inner.Source, cells = {
                        source = '&nbsp;&nbsp;↳ ' .. sourceName(inner), rolls = '×' .. (inner.Rolls or '1'),
                        chance = chance(positional(tonumber(inner.Chance) * tonumber(row.Chance))) } }
                end
            end
        end
    end
    if #drawn == 0 then drawn[1] = { raw = '| colspan="3" | No sources.' } end
    return T.draw(frame, { name = 'sources', class = 'wikitable sortable mw-collapsible',
        style = 'float:right; margin-left:1em;', caption = 'Sources Using This Table', rows = drawn, columns = {
            { id = 'source', head = 'Source' }, { id = 'rolls', head = 'Rolls', align = 'center' },
            { id = 'chance', head = 'Chance' } } })
end

--- Template:DropTable/append, on the pages not drawn from the data yet: a shared
--- table's rows at the chance of reaching it, as DropTable/row drew them.
function p.appendRows(frame)
    local args = arguments(frame)
    local drawn = {}
    rows(frame, dropsOf(args.table or '', 'Table'), tonumber(args.rate) or 1, drawn, 1, args.table or '', false)
    -- Rows inside the editors' own table, as DropTable/row draws them.
    local out = {}
    for _, row in ipairs(drawn) do
        out[#out + 1] = row.html or string.format('<tr><td>%s</td><td>%s</td><td style="text-align:center;">%s</td>'
            .. '<td>%s</td></tr>', row.cells.icon, row.cells.item, row.cells.quantity, row.cells.chance)
    end
    return frame:preprocess(table.concat(out, '\n'))
end

return p
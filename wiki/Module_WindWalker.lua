-- Draws the Wind Walker's abominations and Compass upgrades from the data
-- IdleonWikiBot publishes.
--
-- The data lives at Module:WindWalker/data.json and is written by the bot from
-- the game's own lists and code. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation. The wiki's own facts
-- live on Data:Wind Walker Notes (see Template:TableNote).
--
-- p.abominations  each abomination: map, name, HP, weakness, its upgrade's bonus and dust
-- p.compass       one tab of Compass upgrades (group=Misc, Elemental, Fighter,
--                 Survival, Nomadic or Abomination): picture, name, description,
--                 dust, cost of the first level, growth, cost to max, most levels
-- p.drops         one world's fighting monsters and what each drops in Tempest
--                 Form (world=Blunder Hills ...), by coins as the game keys them;
--                 also= names monsters on no map (bosses) the page shows there,
--                 except= monsters the page leaves out
-- p.medallion     the medallion's chance on one world's maps

local data = mw.loadJsonData('Module:WindWalker/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Wind Walker Notes')
    return notes
end

-- A dust as the wiki shows it: its picture and name.
local function dust(name)
    return '[[File:' .. name .. '.png|27px|link=]] ' .. name
end

function p.abominations(frame)
    local rows = {}
    for _, one in ipairs(data.abominations) do
        rows[#rows + 1] = { key = one.name, cells = {
            area = T.area(one.area), name = one.name, hp = T.amount(one.hp),
            weakness = '[[File:Weakness ' .. one.weakness .. '.png|link=]] ' .. one.weakness,
            bonus = T.text(one.bonus or '', { ['{'] = string.format('%.10g', one.value or 0) }),
            dust = one.dust and dust(one.dust) or '',
        } }
    end
    return T.draw(frame, { name = 'abominations', notes = reader(), class = 'wikitable mw-collapsible',
        caption = frame.args.caption or 'Abominations',
        columns = { { id = 'area', head = 'Area' }, { id = 'name', head = 'Name' }, { id = 'hp', head = 'HP' },
            { id = 'weakness', head = 'Weakness' }, { id = 'bonus', head = 'Upgrade' },
            { id = 'dust', head = 'Upgrade cost' } }, rows = rows })
end

-- Each tab's caption, by the game's group. The upgrades in no group are Misc,
-- except each "<group> Path", which opens its group's tab.
local CAPTIONS = { Misc = 'Misc.', Elemental = 'Elemental Path', Fighter = 'Fighter Path',
    Survival = 'Survival Path', Nomadic = 'Nomadic Path', Abomination = 'Abominations' }

local function tabOf(one)
    if one.group ~= '' then return one.group end
    local path = one.name:match('^(%a+) Path$')
    if path and CAPTIONS[path] then return path end
    return 'Misc'
end

-- A compass upgrade's text with its marks filled: `{` the bonus as a curve of
-- the upgrade's level, `}` one plus it in hundredths, `$` where the game
-- computes it from the level. Lines and sentences that only report the
-- player's state ("Total Bonus: $", "Your current element is $", "is giving
-- you $ DMG") are dropped; a `$` the game reads from the player inside a
-- sentence that states the bonus stays, as X.
local function compassText(one)
    local text = T.withoutTotals(one.text)
    if one.dollarReadsSave then
        text = text:gsub('%s*Your current [^.!@]-is %$[.!]?', ''):gsub('[^@]-is giving you %$ DMG!', '')
    end
    local fill = {}
    if one.curve then
        fill['{'] = PerLevel.text(one.curve)
        fill['}'] = PerLevel.text(one.curve, 'multi')
    else
        fill['{'] = T.perLevel(one.value)
    end
    if one.dollarCurve then fill['$'] = PerLevel.text(one.dollarCurve) end
    return T.text(text, fill)
end

function p.compass(frame)
    local wanted = frame.args.group or 'Misc'
    local rows, opening = {}, {}
    for _, one in ipairs(data.compass) do
        if tabOf(one) == wanted then
            -- The upgrades' pictures are embargoed (IdleOn:Embargoes/Wind Walker):
            -- the wiki holds those editors have uploaded, and none for the
            -- abominations. Editors have uploaded every upgrade the game draws
            -- with its own picture (index below 106); one it draws with a
            -- shared picture (CompassIconz) is checked, within the page's
            -- budget of expensive calls.
            local shown = wanted ~= 'Abomination'
            if shown and one.index >= 106 then
                local file = mw.title.new('File:Compass ' .. one.name .. '.png')
                shown = file ~= nil and file.file.exists
            end
            local picture = shown and ('[[File:Compass ' .. one.name .. '.png|link=]]<br>') or ''
            local cost = dust(one.dust) .. "<br>'''Base Cost: '''" .. T.amount(one.cost) ..
                "<br>'''Increment: '''" .. string.format('%.10g', one.growth) .. '&times;' ..
                "<br>'''Total Cost: '''" .. T.amount(one.costToMax)
            -- Typed a level, its costs in dust from the bot's formula: at the least
            -- dust price, before the reductions a save gives. A one-level purchase
            -- keeps its price as it is.
            if one.costFormula and one.maxLevel ~= 1 then
                cost = dust(one.dust) .. T.costs({ formula = one.costFormula, max = one.costToMax and one.maxLevel,
                    today = "<br>'''Base Cost: '''" .. T.amount(one.cost) .. "<br>'''Increment: '''" ..
                        string.format('%.10g', one.growth) .. '&times;' .. "<br>'''Total Cost: '''" ..
                        T.amount(one.costToMax), note = 'At the least dust price, before reductions.' })
            end
            local row = { key = one.name, maxLevel = one.costToMax and one.maxLevel, cells = {
                name = picture .. one.name,
                text = compassText(one),
                cost = cost,
                max = one.costToMax and T.amount(one.maxLevel) or '&mdash;',
            } }
            -- A group's Path upgrade opens its tab.
            if one.group == '' and wanted ~= 'Misc' then table.insert(opening, row) else rows[#rows + 1] = row end
        end
    end
    for at = #opening, 1, -1 do table.insert(rows, 1, opening[at]) end
    return T.draw(frame, { name = 'compass' .. wanted, notes = reader(),
        class = 'wikitable sortable mw-collapsible mw-collapsed', caption = frame.args.caption or CAPTIONS[wanted],
        columns = { { id = 'name', head = 'Name' }, { id = 'text', head = 'Description' },
            { id = 'cost', head = 'Cost' }, { id = 'max', head = 'Max Lv.' } }, rows = rows })
end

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

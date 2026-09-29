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

local data = mw.loadJsonData('Module:WindWalker/data.json')
local T = require('Module:GameTable')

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
                "<br>'''Increment: '''" .. string.format('%.10g', one.growth) .. 'x' ..
                "<br>'''Total Cost: '''" .. T.amount(one.costToMax)
            local row = { key = one.name, cells = {
                name = picture .. one.name,
                text = T.text(one.text, { ['{'] = T.perLevel(one.value) }),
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

return p

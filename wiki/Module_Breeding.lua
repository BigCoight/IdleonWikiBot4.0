-- Draws Breeding's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Breeding/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Breeding Notes (see Template:TableNote); the territories' names are the
-- wiki's and live there.
--
-- p.genetics     every gene: picture and name, type, cooldown, effects
-- p.territories  every territory fight: territory, group, total health, enemies
-- p.spices       every territory's foraging: territory, forage amount, spice
-- p.arena        every Arena reward, in the game's order
-- p.mobs         every breedable mob, a tab per world
-- p.upgrades     every upgrade: level it opens at, costs, bonus per level
-- p.eggs         every egg rarity: EXP, power cap, next-mob chance and rank-up
--                chance for a new player; the eggs' names are the notes'
-- p.hearts       every breedability heart: the multiplier and breedability it needs
-- p.shinyLevels  the days each shiny level needs, five levels to a row
-- p.arenaWaves   the fifty arena waves: enemies and health in each of the first
--                four cycles

local data = mw.loadJsonData('Module:Breeding/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Breeding Notes')
    return notes
end

-- The game's gene types, as the wiki names them. The fourth type (Shiny's) has
-- no name anyone has settled on, and is a dash.
local TYPES = { Red = 'Fighter', Green = 'Forager', Special = 'Special', Unsure = '&mdash;' }

function p.genetics(frame)
    local rows = {}
    for _, one in ipairs(data.genes) do
        rows[#rows + 1] = { key = one.name, cells = {
            genetic = '{{Icons|' .. one.name .. ' Genetics|text=' .. one.name .. '}}',
            type = TYPES[one.type] or one.type,
            cooldown = T.amount(one.cooldown),
            effects = "'''Fighting/Primary: '''" .. T.text(one.fighting) .. "<br/>'''Secondary: '''" .. T.text(one.secondary),
        } }
    end
    return T.draw(frame, { name = 'genetics', notes = reader(), class = 'wikitable sortable mw-collapsible',
        columns = { { id = 'genetic', head = 'style="min-width:160px;"|Genetic' }, { id = 'type', head = 'Type' },
            { id = 'cooldown', head = 'Cooldown' }, { id = 'effects', head = 'Genetic Effects' } }, rows = rows })
end

function p.territories(frame)
    local rows = {}
    for _, one in ipairs(data.territories) do
        local names, total = {}, 0
        for _, enemy in ipairs(one.enemies) do
            names[#names + 1] = enemy.name
            total = total + enemy.health
        end
        rows[#rows + 1] = { key = one.group, cells = {
            territory = '', group = one.group, health = T.amount(total), enemies = table.concat(names, ', '),
        } }
    end
    return T.draw(frame, { name = 'territories', notes = reader(), class = 'wikitable mw-collapsible mw-collapsed',
        caption = 'Territory Fights',
        columns = { { id = 'territory', head = 'Territory Name' }, { id = 'group', head = 'Group Name' },
            { id = 'health', head = 'Total Health' }, { id = 'enemies', head = 'Enemies' } }, rows = rows })
end

-- Territory i forages spice i (the game sets it to CookingSpice<i>). The
-- territory's name is the wiki's, from the Territory Fights table's notes; the
-- spice and its file ("<territory> Spice.png") are named after it.
function p.spices(frame)
    local rows = {}
    for _, one in ipairs(data.territories) do
        local name = (reader().get('territories', one.group) or {}).territory or ''
        rows[#rows + 1] = { key = one.group, cells = {
            territory = name, forage = T.amount(one.forage),
            spice = name ~= '' and ('[[File:' .. name .. ' Spice.png|link=]] ' .. name .. ' Spice') or '',
        } }
    end
    return T.draw(frame, { name = 'spices', notes = reader(), class = 'wikitable mw-collapsible mw-collapsed',
        caption = 'Territory & Spices',
        columns = { { id = 'territory', head = 'Territory Name' }, { id = 'forage', head = 'Forage Amount' },
            { id = 'spice', head = 'Foraged Spice' } }, rows = rows })
end

function p.arena(frame)
    local rows = {}
    for _, one in ipairs(data.arena) do
        rows[#rows + 1] = { key = string.format('%.0f', one.rank + 1), cells = {
            rounds = one.round and T.amount(one.round) or '',
            -- The game writes these in capitals, a bar for a line break.
            reward = T.name((one.text:gsub('|', ' '))),
        } }
    end
    return T.draw(frame, { name = 'arena', notes = reader(),
        columns = { { id = 'rounds', head = 'Rounds Defeated' }, { id = 'reward', head = 'Reward Unlocked' } },
        rows = rows })
end

-- The Unlockable Mobs, one tab per world. A world's mobs unlock in order, each
-- bred once the one before it is found; what opens a world's first mob is the
-- editors' note: {{TableNote|mobs|<mob>|from=...}}. The shiny effect is the
-- bonus per shiny level, split as the page splits it: the amount, then what.
local function shiny(one)
    if one.shiny == nil then return '', '' end
    local amount, what = one.shiny:match('^(%S*[{}]%S*)%s+(.*)$')
    if amount == nil then return '', T.text(one.shiny) end
    return T.text(amount, { ['{'] = T.perLevel(one.shinyPerLevel) }), what
end

function p.mobs(frame)
    local notes = reader()
    local worlds, order, before = {}, {}, {}
    for _, one in ipairs(data.mobs) do
        if not worlds[one.world] then
            worlds[one.world] = {}
            order[#order + 1] = one.world
        end
        -- Read now, so no tab reports another tab's notes as matching no row; a
        -- note's name is the one the next mob says it is unlocked from.
        local note = notes.get('mobs', one.name) or {}
        local shown = (note.name and note.name ~= '') and note.name or one.name
        local amount, what = shiny(one)
        local list = worlds[one.world]
        list[#list + 1] = { key = one.name, cells = {
            name = one.name,
            normal = '[[File:' .. one.name .. ' Walking.gif|48px]]',
            shiny = '[[File:' .. one.name .. ' Shiny.gif|48px]]',
            gene = one.gene and ('{{Icons|' .. one.gene .. ' Genetics|text=' .. one.gene .. '}}') or '',
            amount = amount, what = what, from = before[one.world] or '',
        } }
        before[one.world] = shown
    end
    local tabs = {}
    for _, world in ipairs(order) do
        tabs[#tabs + 1] = 'World ' .. tostring(world) .. '=' .. T.draw(frame, { name = 'mobs', notes = notes,
            class = 'wikitable mw-collapsible',
            columns = { { id = 'name', head = 'Name' }, { id = 'normal', head = 'Normal' },
                { id = 'shiny', head = 'Shiny' }, { id = 'gene', head = 'Genetic' },
                { id = 'amount', head = 'colspan="2"|Shiny Effect' }, { id = 'what' },
                { id = 'from', head = 'Unlocked From' } },
            rows = worlds[world] })
    end
    return frame:extensionTag('tabber', table.concat(tabs, '\n|-|\n'))
end

-- Each upgrade's picture, by the game's sprite: the wiki's own files, found by
-- the sprite's SHA-1 (Grand Martial's is an editor's crop of PetUpg11).
local PICTURES = {
    PetUpg0 = 'Genetic Splicing Icon.png', PetUpg1 = 'Egg Capacity Icon.png',
    PetUpg2 = 'Breedability Pulse Icon.png', PetUpg3 = 'Fence Extension Icon.png',
    PetUpg4 = 'Rarity of the Egg Icon.png', PetUpg5 = 'Blooming Axe Icon.png',
    PetUpg6 = 'Pastpresent Brood Icon.png', PetUpg7 = 'Paint Bucket Icon.png',
    PetUpg8 = 'Overwhelmed Golden Egg Icon.png', PetUpg9 = 'Failsafe Restitution Cloud Icon.png',
    PetUpg10 = 'Shattershell Iteration Icon.png', PetUpg11 = 'Grand Martial of Shinytown Icon.png',
}

-- A meal as the Meals table draws it: its note on Data:Cooking Notes where the
-- game renamed it, its own name otherwise.
local mealNotes
local function meal(name)
    mealNotes = mealNotes or T.notes('Data:Cooking Notes')
    local note = mealNotes.get('meals', name)
    if note and note.name then return (note.name:gsub('}}$', '|32|Cooking#Meals}}')) end
    return '{{Icons|' .. name .. '|text=' .. name .. '|32|Cooking#Meals}}'
end

-- The Upgrade Tab: the Breeding level each upgrade opens at, what all its
-- levels cost, and its bonus per level from the game's formula, with the bonus
-- at its max level.
function p.upgrades(frame)
    local rows = {}
    for _, one in ipairs(data.upgrades) do
      -- Slot 0 is the game's "No Upgrade Selected", not an upgrade.
      if one.index ~= 0 then
        local picture = one.sprite and PICTURES[one.sprite]
        local costs = T.amount(one.dna) .. 'x [[File:PetDeadCell.png|32px|link=]] Dead DNA'
        if one.meal then costs = costs .. '<br/>' .. T.amount(one.mealCost) .. 'x ' .. meal(one.meal) end
        -- Typed a level, each currency's cost from it: the bot's formulas.
        if one.dnaCostFormula then
            local priced = T.costs({ formula = one.dnaCostFormula, max = one.max, unit = 'x Dead DNA', today = costs })
            if one.meal and one.mealCostFormula then
                priced = priced .. T.costs({ formula = one.mealCostFormula, max = one.max, unit = 'x ' .. one.meal })
            end
            costs = priced
        end
        -- The game's } filled from the bot's curve, so the row's level box computes
        -- it; a bonus with no curve keeps its notation and gains a line at the
        -- typed level, from its formula.
        local bonus = one.effect
        if one.curve and one.effectText then
            bonus = (one.effectText:gsub('}', function() return PerLevel.text(one.curve) end))
        end
        local effect = bonus ~= '' and ("'''(" .. bonus .. ") Max: " .. T.amount(one.atMax) .. "'''") or ''
        if one.bonusFormula then
            effect = effect .. T.costs({ formula = one.bonusFormula, lines = { { 'Bonus', 'next' } },
                unit = (one.effectText or ''):match('}(.*)$') })
        end
        if one.achievement then
            effect = effect .. "<br/>''" .. T.amount(one.achievement.times) .. 'x with the ' ..
                one.achievement.name .. ' achievement: Max ' .. T.amount(one.achievement.atMax) .. "''"
        end
        if one.mineheadMax then effect = effect .. "<br/>''Max level raised by a Minehead bonus.''" end
        rows[#rows + 1] = { key = one.name, maxLevel = one.max, cells = {
            level = T.amount(one.unlock),
            name = (picture and ('[[File:' .. picture .. '|48px|link=]] ') or '') .. one.name,
            max = T.amount(one.max), costs = costs,
            description = T.text(one.description) .. (effect ~= '' and ('<br/>' .. effect) or ''),
        } }
      end
    end
    return T.draw(frame, { name = 'upgrades', notes = reader(),
        columns = { { id = 'level', head = 'Level<br/>Unlocked' }, { id = 'name', head = 'Upgrade' },
            { id = 'max', head = 'Max Level' }, { id = 'costs', head = 'Total Upgrade Costs' },
            { id = 'description', head = 'Description' } }, rows = rows })
end

-- A multiplier: to two decimals below 100 (1.25x), whole and grouped from 100 (1,379x).
local function times(value)
    if value >= 100 then
        return mw.language.getContentLanguage():formatNum(math.floor(value + 0.5)) .. 'x'
    end
    return (string.format('%.2f', value):gsub('0+$', ''):gsub('%.$', '')) .. 'x'
end

function p.eggs(frame)
    local rows = {}
    for _, one in ipairs(data.eggs) do
        local named = (reader().get('eggs', one.rarity) or {}).egg or ('Rarity ' .. string.format('%d', one.rarity))
        rows[#rows + 1] = { key = one.rarity, cells = {
            rarity = '[[File:Egg_Rarity_' .. string.format('%d', one.rarity) .. '.png]] ' .. named,
            exp = string.format('%.2f', one.exp), power = times(one.power), nextPet = times(one.nextPet), rankUp = T.chance(one.rankUp),
        } }
    end
    return T.draw(frame, { name = 'eggs', notes = reader(), class = 'wikitable mw-collapsible', rows = rows,
        columns = { { id = 'rarity', head = 'Egg' }, { id = 'exp', head = 'Base Exp' }, { id = 'power', head = 'Mob Power Cap' },
            { id = 'nextPet', head = 'Next Mob Chance' }, { id = 'rankUp', head = 'Chance To Rank Up' } } })
end

function p.hearts(frame)
    local rows = {}
    for _, one in ipairs(data.hearts) do
        local heart = string.format('%d', one.heart)
        rows[#rows + 1] = { key = one.heart, cells = {
            image = '[[File:Breeding_Heart_' .. heart .. '.png|link=]]', heart = heart,
            multi = string.format('%.2f', one.multi), breedability = T.amount(one.breedability),
        } }
    end
    return T.draw(frame, { name = 'hearts', form = 'table', notes = reader(), class = 'wikitable mw-collapsible', rows = rows,
        columns = { { id = 'image', head = 'Image' }, { id = 'heart', head = 'Heart' },
            { id = 'multi', head = 'Multi Required' }, { id = 'breedability', head = 'Days to Obtain' } } })
end

function p.shinyLevels(frame)
    local rows = {}
    for _, one in ipairs(data.shinyLevels) do
        rows[#rows + 1] = { key = one.level, cells = { level = string.format('%d', one.level), days = T.amount(one.days) } }
    end
    return T.draw(frame, { name = 'shinyLevels', notes = reader(), perRow = 5, rows = rows,
        columns = { { id = 'level', head = 'Level' }, { id = 'days', head = 'Days to Obtain' } } })
end

function p.arenaWaves(frame)
    local rows = {
        { raw = "!rowspan='2'|Wave!!rowspan='2'|Enemies!!colspan='4'|Wave Adjusted HP Totals" },
        { raw = '!+0!!+50!!+100!!+150' },
    }
    for _, one in ipairs(data.arenaWaves) do
        -- Copied out first: table.concat sees no entries in a mw.loadJsonData list.
        local names = {}
        for _, name in ipairs(one.enemies) do names[#names + 1] = name end
        local cells = { wave = string.format('%d', one.wave), enemies = table.concat(names, ', ') }
        for cycle, health in ipairs(one.health) do cells['hp' .. cycle] = T.amount(health) end
        rows[#rows + 1] = { key = one.wave, cells = cells }
    end
    return T.draw(frame, { name = 'arenaWaves', notes = reader(), class = 'wikitable mw-collapsed mw-collapsible',
        caption = 'Pet Arena First 200 Waves', head = false, rows = rows,
        columns = { { id = 'wave' }, { id = 'enemies' }, { id = 'hp1' }, { id = 'hp2' }, { id = 'hp3' }, { id = 'hp4' } } })
end

return p

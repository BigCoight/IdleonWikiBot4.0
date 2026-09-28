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

local data = mw.loadJsonData('Module:Breeding/data.json')
local T = require('Module:GameTable')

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

-- Territory i forages spice i (the game sets it to CookingSpice<i>), drawn
-- as the game's picture of it. The territory's name is the wiki's, from the
-- Territory Fights table's notes; the spice is named after it.
function p.spices(frame)
    local rows = {}
    for at, one in ipairs(data.territories) do
        local name = (reader().get('territories', one.group) or {}).territory or ''
        rows[#rows + 1] = { key = one.group, cells = {
            territory = name, forage = T.amount(one.forage),
            spice = '[[File:Cooking Spice ' .. (at - 1) .. '.png|link=]]' .. (name ~= '' and (' ' .. name .. ' Spice') or ''),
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

return p

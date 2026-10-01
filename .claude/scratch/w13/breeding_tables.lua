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
        local picture = one.sprite and PICTURES[one.sprite]
        local costs = '[[File:PetDeadCell.png|32px|link=]] Dead DNA: ' .. T.amount(one.dna)
        if one.meal then costs = costs .. '<br/>' .. meal(one.meal) .. ': ' .. T.amount(one.mealCost) end
        local effect = one.effect ~= '' and ("'''(" .. one.effect .. ") Max: " .. T.amount(one.atMax) .. "'''") or ''
        if one.achievement then
            effect = effect .. "<br/>''" .. T.amount(one.achievement.times) .. 'x with the ' ..
                one.achievement.name .. ' achievement: Max ' .. T.amount(one.achievement.atMax) .. "''"
        end
        if one.mineheadMax then effect = effect .. "<br/>''Max level raised by a Minehead bonus.''" end
        rows[#rows + 1] = { key = one.name, cells = {
            level = T.amount(one.unlock),
            name = (picture and ('[[File:' .. picture .. '|48px|link=]] ') or '') .. one.name,
            max = T.amount(one.max), costs = costs,
            description = T.text(one.description) .. (effect ~= '' and ('<br/>' .. effect) or ''),
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = reader(),
        columns = { { id = 'level', head = 'Level<br/>Unlocked' }, { id = 'name', head = 'Upgrade' },
            { id = 'max', head = 'Max Level' }, { id = 'costs', head = 'Total Upgrade Costs' },
            { id = 'description', head = 'Description' } }, rows = rows })
end

return p

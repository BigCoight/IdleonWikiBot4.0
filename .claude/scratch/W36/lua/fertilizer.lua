-- The three Fertilizer upgrades as cards. Each has a level box: typed a level,
-- the effect at it and the cost of the next level, what reaching it spent and,
-- where the game caps the effect, what is left to the cap, from the bot's
-- formulas. The game's { is filled with the effect written out. Costs and a
-- value in bits are written as the game writes bits. A row's Notes are the
-- editors', from Data:Gaming Notes (table fertilizer, row the upgrade's name).
function p.fertilizer(frame)
    local rows = {}
    local server = data.fertilizerServer
    for _, one in ipairs(data.fertilizer or {}) do
        local bits = one.effectUnit == 'bits'
        local effect = said((one.text:gsub('{', (one.effectFill:gsub('%%', '%%%%'))))) ..
            T.costs({ formula = one.effectFormula, lines = { { 'At This Level', 'next' } },
                format = bits and 'bits' or 'full', unit = not bits and (' ' .. one.effectUnit) or nil })
        local costs = T.costs({ formula = one.costFormula, max = one.maxLevel, format = 'bits',
            today = "'''Level 0:''' " .. cost(one.firstCost) })
        -- Sprout Value's price reads a value the game's server holds.
        if one.index == 0 and server then
            costs = costs .. "<br><small>Priced with the game server's " .. server.name .. ' of ' ..
                string.format('%d', server.value) .. ', read ' ..
                mw.getContentLanguage():formatDate('j F Y', server.taken) ..
                '; the developer can change it without a patch.</small>'
        end
        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {
            picture = '[[File:Gaming Fertilizer ' .. string.format('%d', one.index + 1) .. '.png|link=]]',
            name = one.name, effect = effect, cost = costs, note = '',
        } }
    end
    return T.draw(frame, { name = 'fertilizer', notes = reader(), caption = 'Fertilizer Upgrades', rows = rows,
        columns = { { id = 'picture', head = 'Image', role = 'image' }, { id = 'name', head = 'Upgrade' },
            { id = 'effect', head = 'Effect' }, { id = 'cost', head = 'Cost' }, { id = 'note', head = 'Notes' } } })
end


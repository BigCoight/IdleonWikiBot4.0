-- Module:OreMunch: lays out the tables of Module:OreMunch/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- {{#invoke:OreMunch|foods|muncher=<n>}}  an Ore Muncher's foods (the first by default): the bonus a
--                                         level gives, the price of the next level at the level box's
--                                         level and the item it is paid in, and the rank the bonus needs.

local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local SUBJECT = 'OreMunch'

local p = T.subject(SUBJECT, {})

-- A food's effect, its marks filled from its curve: { the bonus, } the multiplier, $ the bonus alone.
local function effect(row)
    return T.text(row.effect, {
        ['{'] = PerLevel.text(row.bonusCurve, 'value'),
        ['}'] = PerLevel.text(row.bonusCurve, 'multi'),
        ['$'] = PerLevel.text(row.bonusCurve, 'value'),
    })
end

-- An Ore Muncher's foods, with a level box their prices read.
function p.foods(frame)
    local muncher = tonumber(frame.args.muncher) or 0
    local foods = T.values(SUBJECT, 'values').foods[muncher + 1] or {}
    local rows = {}
    for _, food in ipairs(foods) do
        rows[#rows + 1] = {
            key = food.name,
            cells = {
                name = T.name(food.name),
                effect = effect(food),
                cost = food.cost and T.formulaField({ id = 'oreMunch' .. muncher .. '_' .. food.food, formula = food.cost }) or '&mdash;',
                item = food.costItem and T.name(food.costItem) or '&mdash;',
                rank = T.amount(food.rank),
            },
        }
    end
    return T.pageInput({ name = 'L', label = 'Level', min = 0 }) .. T.draw(frame, {
        name = 'foods',
        columns = {
            { id = 'name', head = 'Food' },
            { id = 'effect', head = 'Bonus', role = 'long' },
            { id = 'cost', head = 'Next level', align = 'right' },
            { id = 'item', head = 'Paid in' },
            { id = 'rank', head = 'Rank needed', align = 'right' },
        },
        rows = rows,
    })
end

return p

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
-- {{#invoke:OreMunch|name|muncher=<n>}}   an Ore Muncher's name, as its screen's picture spells it.
-- {{#invoke:OreMunch|ranks}}              the EXP each rank takes to reach the next, the same for every muncher.
-- {{#invoke:OreMunch|expCalculator}}      a box for a rank, and the EXP it takes to reach the next.

local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local SUBJECT = 'OreMunch'

local p = T.subject(SUBJECT, {})

-- A muncher's name, by its number from 0; nil where the data gives none.
local function muncherName(muncher)
    for _, one in ipairs(T.rows(SUBJECT, 'munchers')) do
        if one.muncher == muncher then return one.name end
    end
    return nil
end

-- A food's effect, its marks filled from its curve: { the bonus, } the multiplier, $ the bonus alone.
local function effect(row)
    return T.text(row.effect, {
        ['{'] = PerLevel.text(row.bonusCurve, 'value'),
        ['}'] = PerLevel.text(row.bonusCurve, 'multi'),
        ['$'] = PerLevel.text(row.bonusCurve, 'value'),
    })
end

-- An Ore Muncher's name (the first by default), or "Ore Muncher <n>" where the data gives none.
function p.name(frame)
    local muncher = tonumber(frame.args.muncher) or 0
    return muncherName(muncher) or ('Ore Muncher ' .. (muncher + 1))
end

-- An Ore Muncher's foods; each row's level box drives its own cost lines.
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
                cost = food.cost and T.costs({ formula = food.cost, today = '&ndash;' }) or '&mdash;',
                item = food.costItem and T.name(food.costItem) or '&mdash;',
                rank = T.amount(food.rank),
            },
        }
    end
    return T.draw(frame, {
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

-- The EXP each rank takes to reach the next: the data's one sampled series (ranks, each step a rank).
function p.ranks(frame)
    local series = T.values(SUBJECT, 'values').ranks
    local one = series and (series[1] or series['0'])
    local rows = {}
    for _, step in ipairs(one and one.steps or {}) do
        rows[#rows + 1] = {
            key = tostring(step.at),
            cells = { rank = tostring(step.at), exp = T.amount(step.values[1]) },
        }
    end
    return T.draw(frame, {
        name = 'ranks',
        caption = 'Rank EXP',
        class = 'wikitable mw-collapsible',
        columns = {
            { id = 'rank', head = 'Rank', align = 'right' },
            { id = 'exp', head = 'EXP to the next rank', align = 'right' },
        },
        rows = rows,
    })
end

-- The rank EXP calculator: a box for the rank, and the EXP the next rank takes, the bot's formula
-- from the game's rule (the data page's expCalculator).
function p.expCalculator(frame)
    local one = T.values(SUBJECT, 'values').expCalculator[1]
    local inputs = {}
    for _, input in ipairs(one.inputs) do
        inputs[#inputs + 1] = { name = input.name, label = input.label, min = input.least }
    end
    return T.calculator({ name = 'ranks', inputs = inputs, outputs = one.outputs, frame = frame })
end

return p

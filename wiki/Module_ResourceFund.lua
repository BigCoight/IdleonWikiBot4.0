-- Module:ResourceFund: lays out the tables of Module:ResourceFund/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- {{#invoke:ResourceFund|investments|fund=<n>}}  a fund's investments (the first by default): the
--                                                resource and how many it takes, the bonus line it
--                                                adds to and what it adds.
-- {{#invoke:ResourceFund|bonuses|fund=<n>}}      a fund's bonus lines, each with the most its
--                                                investments add up to.
-- {{#invoke:ResourceFund|skill|fund=<n>}}        the skill a fund's bonus lines name, for the article's heading.
--
-- Only the funds the screen opens are on the data page.

local T = require('Module:GameTable')

local SUBJECT = 'ResourceFund'

local p = T.subject(SUBJECT, {})

-- The rows of `list` whose fund is `fund`.
local function ofFund(list, fund)
    local out = {}
    for _, one in ipairs(list) do
        if one.fund == fund then out[#out + 1] = one end
    end
    return out
end

-- The fund's investments and bonus lines, and the costs by tier.
local function fund(frame)
    local values = T.values(SUBJECT, 'values')
    local at = tonumber(frame.args.fund) or 0
    return ofFund(values.investments, at), ofFund(values.bonusLines, at), values.costs
end

-- A bonus line by its place in the fund, or nil where the fund has none there.
local function line(lines, place)
    for _, one in ipairs(lines) do
        if one.line == place then return one end
    end
    return nil
end

-- A bonus line's text with its amount: { the amount, } the multiplier 1 + amount/100.
local function filled(text, amount)
    return T.text(text, { ['{'] = T.amount(amount), ['}'] = T.amount(1 + amount / 100) })
end

-- A fund's investments.
function p.investments(frame)
    local investments, lines, costs = fund(frame)
    local rows = {}
    for _, one in ipairs(investments) do
        local cost = costs[one.costTier + 1]
        local bonus = line(lines, one.bonusLine)
        rows[#rows + 1] = {
            key = one.name,
            cells = {
                name = T.name(one.name),
                resource = T.name(one.resource),
                cost = cost and T.amount(cost.cost) or '&mdash;',
                bonus = bonus and filled(bonus.text, one.bonus) or '&mdash;',
            },
        }
    end
    return T.draw(frame, {
        name = 'investments',
        columns = {
            { id = 'name', head = 'Investment' },
            { id = 'resource', head = 'Resource' },
            { id = 'cost', head = 'Cost', align = 'right' },
            { id = 'bonus', head = 'Bonus', role = 'long' },
        },
        rows = rows,
    })
end

-- A fund's bonus lines, each with the most its investments add up to.
function p.bonuses(frame)
    local investments, lines = fund(frame)
    local rows = {}
    for _, one in ipairs(lines) do
        local most = 0
        for _, investment in ipairs(investments) do
            if investment.bonusLine == one.line then most = most + investment.bonus end
        end
        rows[#rows + 1] = { key = tostring(one.line), cells = { bonus = filled(one.text, most) } }
    end
    return T.draw(frame, { name = 'bonuses', columns = { { id = 'bonus', head = 'Bonus at most', role = 'long' } }, rows = rows })
end

-- The skill a fund's bonus lines name, or nothing where they name none.
function p.skill(frame)
    local _, lines = fund(frame)
    return lines[1] and lines[1].skill or ''
end

return p

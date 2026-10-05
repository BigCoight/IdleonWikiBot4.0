-- Draws the Royal Guardian's statues, Orblet Shop, Statue Flairs and outposts from
-- the data IdleonWikiBot publishes.
--
-- The data lives at Module:RoyalGuardian/data.json and is written by the bot from
-- the game's own code and files. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.statues   the Royal Statues the game has written: bonus, restore and enchant
-- p.orblets   the Orblet Shop's upgrades, with Glorification's own price and texts
-- p.flairs    each normal statue's Statue Flair: its marble and the cost of each tier
-- p.outposts  every map with an outpost, its world, and the kills that clear it
--
-- Each takes caption= over its default title.

local data = mw.loadJsonData('Module:RoyalGuardian/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}

-- An exact count the reader spends, written in full with separators.
local function exact(value)
    if value == nil then return '&mdash;' end
    return mw.getContentLanguage():formatNum(tonumber(value))
end

local function item(name, many)
    return T.amount(many or 1) .. 'x {{ItemDisplay|' .. name .. '}}'
end

-- A statue's multiplier: `}` is 1 + bonus / 100, the bonus growing from level 1;
-- the data gives it as a curve in the level.
function p.statues(frame)
    local rows = {}
    for _, one in ipairs(data.statues) do
        rows[#rows + 1] = { key = tostring(one.index + 1), cells = {
            name = one.name or ('Royal Statue ' .. tostring(one.index + 1)),
            bonus = T.text(one.text, { ['}'] = PerLevel.text(one.curve) }, 'Royal Statues'),
            restore = item(one.restoreItem, one.itemsPerTry),
            restoreChance = T.chance(one.restoreChance),
            enchant = item(one.enchantItem, one.itemsPerTry),
            enchantChance = T.chance(one.enchantChance) .. ' at level 1<br><small>At level L: ' ..
                one.enchantRule .. ', n = ' .. tostring(one.index) .. '</small>',
        } }
    end
    return T.draw(frame, { name = 'statues', caption = frame.args.caption or 'Royal Statues', rows = rows,
        columns = {
            { id = 'name', head = 'Statue' }, { id = 'bonus', head = 'Bonus' },
            { id = 'restore', head = 'Restore Item' }, { id = 'restoreChance', head = 'Restore Chance' },
            { id = 'enchant', head = 'Enchant Item' }, { id = 'enchantChance', head = 'Enchant Chance', chip = 'big' } } })
end

-- Glorification's row: what every purchase takes, and the three texts the shop
-- shows in place of its description.
local function glorification(one)
    local g = one.glorification
    return {
        bonus = g.offer .. '<br>Once glorified: ' .. g.glorified .. '<br>On a map with no outpost: ' .. g.noOutpost,
        cost = exact(g.price) .. 'x {{ItemDisplay|Orblet}} each purchase<br><small>The shop shows ' ..
            exact(g.shownPrice) .. ' before the first; every purchase takes ' .. exact(g.price) .. '.</small>',
        max = '&mdash;',
    }
end

function p.orblets(frame)
    local rows = {}
    for at, one in ipairs(data.orblets) do
        local most = one.maxLevel
        local cells = {
            name = T.name(one.name),
            bonus = T.text(one.text, {
                ['{'] = PerLevel.text({ kind = 'add', per = one.perLevel }),
                ['}'] = PerLevel.text({ kind = 'add', per = one.perLevel }, 'multi') }),
            max = T.amount(most),
            cost = one.costFormula and T.costs({ formula = one.costFormula, max = most,
                today = T.amount(one.costToMax), unit = ' Orblets' }) or '&mdash;',
        }
        if one.glorification then
            for key, value in pairs(glorification(one)) do cells[key] = value end
        end
        rows[#rows + 1] = { key = tostring(at), maxLevel = not one.glorification and most or nil, cells = cells }
    end
    return T.draw(frame, { name = 'orblets', caption = frame.args.caption or 'Orblet Shop', rows = rows,
        columns = {
            { id = 'name', head = 'Upgrade' }, { id = 'bonus', head = 'Bonus' },
            { id = 'max', head = 'Max Lv' }, { id = 'cost', head = 'Cost' } } })
end

function p.flairs(frame)
    local flairs = data.flairs
    local rows = {}
    for at, one in ipairs(flairs.rows) do
        local cells = { statue = '{{ItemDisplay|' .. one.statue .. '}}', marble = '{{ItemDisplay|' .. one.marble .. '}}' }
        for tier, cost in ipairs(one.costs) do cells['tier' .. tier] = exact(cost) end
        rows[#rows + 1] = { key = tostring(at), cells = cells }
    end
    local columns = { { id = 'statue', head = 'Statue' }, { id = 'marble', head = 'Marble' } }
    for tier, multi in ipairs(flairs.multis) do
        columns[#columns + 1] = { id = 'tier' .. tier,
            head = 'Tier ' .. tier .. ' (' .. T.amount(multi) .. 'x)' }
    end
    local intro = "Unlocked by the Royal Armory's '''" .. tostring(flairs.unlockedBy) .. "''' upgrade. " ..
        'Each tier is bought with the statue\'s marble, and multiplies the statue EXP of each statue of ' ..
        'its kind deposited by the figure in its heading.\n'
    -- A grid of costs compared down its columns: a table, not cards.
    return intro .. T.draw(frame, { name = 'flairs', form = 'table', class = 'wikitable sortable',
        caption = frame.args.caption or 'Statue Flairs', rows = rows, columns = columns })
end

function p.outposts(frame)
    local rows = {}
    for at, one in ipairs(data.outposts) do
        rows[#rows + 1] = { key = tostring(at), cells = {
            world = one.world or '&mdash;', map = '[[' .. one.map .. ']]', kills = T.amount(one.kills) } }
    end
    return T.draw(frame, { name = 'outposts', form = 'table', class = 'wikitable sortable mw-collapsible',
        caption = frame.args.caption or 'Outposts', rows = rows, columns = {
            { id = 'world', head = 'World' }, { id = 'map', head = 'Map' }, { id = 'kills', head = 'Kills to Clear' } } })
end

return p

-- Reads the Royal Armory data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives in the tables of Module:RoyalArmory/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- p.store  emits one RoyalArmoryStore per upgrade. Data:Royal Armory calls
--          this, and that is what fills the RoyalArmory Cargo table.
-- p.table  draws the Armory's shelves in the game's order. The upgrades on no
--          shelf are stored but not drawn.
-- p.count  how many upgrades the data holds.

local T = require('Module:GameTable')
local p = T.subject('RoyalArmory', {})

-- What the wiki calls each royal resource, by the game's index. The game names
-- none of them: its screens draw File:RGres<N>.png and an amount, ten to a world
-- page. A resource with no entry here is shown as World W Resource R. Editors
-- fill this in, one line per resource: [0] = 'Name',
local RESOURCES = {
}

local value = T.asText

function p.store(frame)
    -- `expandTemplate` passes each value as it is, and one call per row keeps
    -- the store out of the post-expand limit.
    local out = {}
    for _, one in ipairs(T.rows('RoyalArmory', 'upgrades')) do
        out[#out + 1] = frame:expandTemplate {
            title = 'RoyalArmoryStore',
            args = {
                shelf = value(one.shelf),
                row = value(one.row),
                name = value(one.name),
                nameKey = value(one.nameKey),
                description = value(one.description),
                resource = value(one.resource),
                requires = value(one.requires),
                baseCost = value(one.baseCost),
                costScaling = value(one.costScaling),
                bonusPerLevel = value(one.bonusPerLevel),
                maxLevel = value(one.maxLevel),
                firstCost = value(one.firstCost),
                costToMax = value(one.costToMax),
            },
        }
    end
    return table.concat(out, '\n')
end

function p.count()
    return #T.rows('RoyalArmory', 'upgrades')
end

-- The game's description as a page shows it. `@` is the game's line break: a
-- run of them is one break, and one at either end is dropped.
local function lines(text)
    local out = tostring(text or '')
    out = (out:gsub('%s*@[%s@]*', '@'))
    out = (out:gsub('^@', ''))
    out = (out:gsub('@$', ''))
    return T.glyphs((out:gsub('@', '<br>')), 'Royal Armory')
end

-- A description the bot did not fill: every mark stands for a number the game
-- fills from a save, and is shown as X.
local function said(text)
    return (lines(text):gsub('[{}%$%^~]', 'X'))
end

-- Every amount is drawn as {{Numdisplay}} draws it: the game's own notation,
-- the exact figure on hover. Called directly rather than through the template.
local Numbers = require('Module:NumberFormater')

local function amount(text)
    if text == nil or tostring(text) == '' then return '&mdash;' end
    return Numbers.formatnumberwithtootip(tostring(text))
end

local function resource(index)
    if index == nil or tostring(index) == '' then return '&mdash;' end
    local at = tonumber(index)
    local name = RESOURCES[at] or ('World ' .. tostring(math.floor(at / 10) + 1) ..
        ' Resource ' .. tostring(at % 10 + 1))
    return '[[File:RGres' .. tostring(at) .. '.png|24px|link=]] ' .. name
end

-- Kingdom Sovereignty's recruits, one row per level, collapsed until opened.
local function units(frame, list)
    local rows = {}
    for _, one in ipairs(list) do
        rows[#rows + 1] = { key = one.level, cells = {
            level = amount(one.level), unit = one.unit, world = 'World ' .. tostring(one.world) } }
    end
    -- A short list inside a card's text: it stays a table.
    return T.draw(frame, { name = 'units', form = 'table', class = 'wikitable mw-collapsible mw-collapsed',
        caption = 'Unit recruited at each level', rows = rows, columns = {
            { id = 'level', head = 'Level' }, { id = 'unit', head = 'Unit' }, { id = 'world', head = 'World' } } })
end

-- Royal Marble's marbles: each one the kingdom's maps drop, its world and its
-- base chance, closed until opened, then the early boost.
local function marbles(frame, list, note)
    local rows = {}
    for _, one in ipairs(list) do
        rows[#rows + 1] = { key = one.marble, cells = {
            marble = '{{ItemDisplay|' .. one.marble .. '}}', world = 'World ' .. tostring(one.world),
            chance = T.chance(one.chance) } }
    end
    -- A short list inside a card's text: it stays a table.
    return T.draw(frame, { name = 'marbles', form = 'table', class = 'wikitable mw-collapsible mw-collapsed',
        caption = 'Base drop chance of each marble', rows = rows, columns = {
            { id = 'marble', head = 'Marble' }, { id = 'world', head = 'World' }, { id = 'chance', head = 'Base Chance' } } }) ..
        (note and ('\n<small>' .. note .. '</small>') or '')
end

-- The Command Rank's units: the unit each rank adds over two turns of the
-- game's order, then a row saying the order repeats, and a glorified outpost's
-- extra unit under the table.
local function commandRanks(frame, ranks)
    local rows = {}
    for _, one in ipairs(ranks.ranks) do
        rows[#rows + 1] = { key = tostring(one.rank), cells = { rank = amount(one.rank), unit = one.adds } }
    end
    local order = {}
    for at = 1, ranks.cycle do order[#order + 1] = ranks.ranks[at].adds end
    local after = #ranks.ranks + 1
    rows[#rows + 1] = { key = tostring(after), cells = { rank = amount(after) .. '+',
        unit = 'The order repeats: ' .. table.concat(order, ', ') .. ', one per rank' } }
    -- A short list inside a card's text: it stays a table.
    return T.draw(frame, { name = 'commandRanks', form = 'table', class = 'wikitable mw-collapsible',
        caption = 'Unit added at each Command Rank', rows = rows, columns = {
            { id = 'rank', head = 'Rank' }, { id = 'unit', head = 'Unit Added' } } }) ..
        '\n<small>A glorified outpost has one ' .. ranks.glorifiedAdds .. ' more.</small>'
end

-- A fill the bot wrote as per-level notation ({4 per level}, {1 + 0.04 per level})
-- becomes Module:PerLevel's span, so the row's level box computes it. Only these
-- two forms are the bot's; any other text is left as it is.
local PerLevel = require('Module:PerLevel')
local NUMBER = '(%-?%d+%.?%d*)'

local function computed(text)
    text = text:gsub('{' .. NUMBER .. ' %+ ' .. NUMBER .. ' per level}', function(base, per)
        return PerLevel.text({ kind = 'add', per = tonumber(per), base = tonumber(base) })
    end)
    text = text:gsub('{' .. NUMBER .. ' per level}', function(per)
        return PerLevel.text({ kind = 'add', per = tonumber(per) })
    end)
    return text
end

-- The Bonus cell: the bot's filled text, what its values follow in small
-- type, and Kingdom Sovereignty's recruits. `{4 per level}` is the level times
-- 4; a line under it names another upgrade a value follows.
local function bonus(frame, row)
    if row.bonus == nil then return said(row.description) end
    local out = computed(lines(row.bonus))
    if row.explain then
        local small = {}
        for _, one in ipairs(row.explain) do small[#small + 1] = one end
        out = out .. (out ~= '' and '<br>' or '') ..
            '<small>' .. table.concat(small, '<br>') .. '</small>'
    end
    -- The bot's generated note where the code never applies the upgrade as its text says.
    if row.effectNote then out = out .. (out ~= '' and '<br>' or '') .. '<small>' .. row.effectNote .. '</small>' end
    if row.units then out = out .. '\n' .. units(frame, row.units) end
    if row.commandRanks then out = out .. '\n' .. commandRanks(frame, row.commandRanks) end
    if row.marbles then out = out .. '\n' .. marbles(frame, row.marbles, row.marbleNote) end
    return out
end

-- The shelves, in the game's order, read from the data page. An upgrade on no
-- shelf is left out, as the game leaves it out.
function p.table(frame)
    local rows = {}
    for _, row in ipairs(T.rows('RoyalArmory', 'upgrades')) do
        if row.shelf ~= nil then
            local shelf = tostring(row.shelf)
            -- The game writes 999999 for no highest level: such a box has no cap.
            local most = row.maxLevel and row.maxLevel < 99999 and row.maxLevel or nil
            rows[#rows + 1] = { key = tostring(row.name), maxLevel = most, cells = {
                shelf = shelf, image = '[[File:Royal Armory Upgrade ' .. shelf .. '.png|link=]]',
                name = "'''" .. tostring(row.name) .. "'''", bonus = bonus(frame, row), resource = resource(row.resource),
                requires = amount(row.requires), max = amount(row.maxLevel), first = amount(row.firstCost),
                scaling = amount(row.costScaling),
                -- Typed a level, the cost from it: the bot's formula, before discounts.
                toMax = row.costFormula and T.costs({ formula = row.costFormula, max = most,
                    today = amount(row.costToMax), note = 'Before discounts.' }) or amount(row.costToMax),
            } }
        end
    end
    -- A card: picture and name, chips for the numbers, the bonus, the resource,
    -- the cost to max at its foot.
    return T.draw(frame, { name = 'upgrades', caption = 'Royal Armory', rows = rows, columns = {
        { id = 'shelf', head = 'Shelf', card = 'chips' }, { id = 'image', head = 'Image', card = 'head' },
        { id = 'name', head = 'Name', card = 'head' }, { id = 'bonus', head = 'Bonus', card = 'body' },
        { id = 'resource', head = 'Resource', card = 'fields' },
        { id = 'requires', head = 'Unlocks at', card = 'chips', cardLabel = 'Unlocks at level' },
        { id = 'max', head = 'Max Lv', card = 'chips', cardLabel = 'Max level' },
        { id = 'first', head = 'First Cost', card = 'chips' }, { id = 'scaling', head = 'Cost Scaling', card = 'chips' },
        { id = 'toMax', head = 'Cost to Max', card = 'foot' } } })
end

return p
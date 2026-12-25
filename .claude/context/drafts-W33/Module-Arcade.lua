-- Reads the arcade data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives in the tables of Module:Arcade/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- p.store  emits one ArcadeShopStore per bonus. Data:Arcade calls this, and
--          that is what fills the ArcadeShop Cargo table.
-- p.shop   draws a named set of bonuses as a grid, for a shop rotation. `rotation=`
--          draws each bonus as that rotation showed it (a bonus's `history`).
-- p.count  how many bonuses the shop holds.
-- p.buckets every bucket's rewards, one tab each: amount, reward, chance. An
--          item reward is a row per item it can hand out, at its share of the
--          chance; the bucket's name and a non-item reward's name are the
--          wiki's, on Data:Arcade Notes (see Template:TableNote).
-- p.odds   each reward's chance per ball launched, from the ball's motion
-- p.beyond the levels past the gold balls, the same for every bonus: each level,
--          its price and currency, and what a bonus is multiplied by there.

local T = require('Module:GameTable')
local p = T.subject('Arcade', {})

local value = T.asText

function p.store(frame)
    local out = {}
    for _, one in ipairs(T.rows('Arcade', 'bonuses')) do
        out[#out + 1] = table.concat({
            '{{ArcadeShopStore',
            '|order=', value(one.order),
            '|bonus=', value(one.bonus),
            '|effect=', value(one.effect),
            '|maxBonus=', value(one.maxBonus),
            '|isPercent=', value(one.isPercent),
            '|maxLevel=', value(one.maxLevel),
            '|costToMax=', value(one.costToMax),
            '|func=', value(one.func),
            '|x1=', value(one.x1),
            '|x2=', value(one.x2),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.count()
    return #T.rows('Arcade', 'bonuses')
end

-- A whole number with thousands separators: 284977 -> 284,977.
--
-- Not {{Numdisplay}}, which writes 285 K above a hundred thousand. A price is
-- given exactly.
local commas = T.commas

-- A bonus as the given rotation showed it: the earliest `history` entry that ends
-- at or after the rotation replaces the fields it names, and a bonus no entry
-- covers (or a call with no rotation) is as it is now.
-- A reward's picture: the wiki numbers them from the id's stem, counted from 1 (`a7` is Arcade Reward 8).
local function rewardPicture(id)
    return '[[File:Arcade Reward ' .. (tonumber(tostring(id):sub(2)) + 1) .. '.png]]'
end

local function atRotation(row, rotation)
    if not rotation then return row end
    local best
    for _, entry in ipairs(row.history or {}) do
        -- An entry with no rotation (a build no rotation showed) matches none.
        if entry.through and entry.through >= rotation and (not best or entry.through < best.through) then best = entry end
    end
    if not best then return row end
    -- A row's fields the data publishes once are found through its metatable, so it is
    -- layered rather than copied.
    local shown = setmetatable({}, { __index = row })
    for key, value in pairs(best) do shown[key] = value end
    return shown
end

-- A bonus's value in its unit: an amount, a percentage, or a multiplier (the
-- game's `}x`, one plus the value in hundredths).
local function inUnit(row, value)
    value = tonumber(value) or 0
    if row.unit == 'multiplier' then return T.amount(1 + value / 100) .. 'x' end
    if row.unit == 'percent' then return T.amount(value) .. '%' end
    return T.amount(value)
end

-- The most a bonus reaches: its value at the last level with both pets owned
-- (the last step's `withBoth`), else with the one that doubles it (`topBonus`).
local function mostBonus(row)
    local most = row.topBonus or row.maxBonus
    for _, step in ipairs(row.steps or {}) do most = step.withBoth or most end
    return inUnit(row, most)
end

-- A pet the shop's bonuses read, linked to its group's tab on Pets, by its `input` in the data: `companion`
-- doubles every bonus, `omega_companion` raises the last level's multiplier.
local function pet(input)
    for _, one in ipairs(T.rows('Arcade', 'companions') or {}) do
        if one.input == input then
            return '[[Pets#' .. tostring(one.group or ''):gsub(' Pets$', '') .. '|' .. one.name .. ']]'
        end
    end
    return nil
end

-- The currency a level past the gold balls is bought with: a named counter or an item.
local function currencyName(step)
    local currency = step.currency or {}
    return currency.name or currency.item
end

-- A level past the gold balls as a heading: the level and the currency it is bought with.
local function stepHead(step)
    local name = currencyName(step)
    return ' Lv ' .. T.amount(step.level) .. (name and ('<br><small>' .. name .. '</small>') or '') .. ' '
end

-- How many cards a row holds. Nine bonuses are on offer at once, so a rotation
-- is three of these.
local ACROSS = 3

-- How big a bonus icon is drawn.
local ICON = '48px'

-- A rotation of the gold ball shop: the bonuses named by `ids`, as a grid.
--
-- Drawn here rather than by a Cargo query: a query returns rows in the table's
-- order and a rotation is given in the game's, and a query cannot wrap its rows
-- every third, which is what makes this a grid.
--
-- Everything shown is the bonus at full. A wiki page has no save behind it, so
-- the level a reader is on is not a fact this can state.
function p.shop(frame)
    local ids = {}
    for one in tostring(frame.args.ids or ''):gmatch('%d+') do
        ids[#ids + 1] = tonumber(one)
    end
    if #ids == 0 then
        return '<span class="error">{{ArcadeShop}} needs ids, e.g. ' ..
            '<code>ids=1,2,8</code>.</span>'
    end

    -- The bonuses as the data holds them: a bonus keeps the versions earlier
    -- builds showed, each with the last rotation that showed it.
    local rotation = tonumber(frame.args.rotation)
    local byId = {}
    for _, row in ipairs(T.rows('Arcade', 'bonuses')) do
        byId[row.order] = atRotation(row, rotation)
    end

    -- The rotations page shows the newest open and the rest collapsed, so the
    -- class is a parameter rather than a fixed string.
    local collapsed = frame.args.collapsed and frame.args.collapsed ~= ''
    local classes = 'wikitable'
    if collapsed then classes = classes .. ' mw-collapsible mw-collapsed' end

    -- A collapsed table needs a caption, so one is always supplied.
    -- `jquery.makeCollapsible` puts the toggle in the caption and folds every
    -- row away; with no caption the toggle goes in the first row, which stays
    -- showing.
    local caption = frame.args.caption
    if (caption == nil or caption == '') and collapsed then
        caption = 'Bonuses'
    end

    local rows = {}
    for _, id in ipairs(ids) do
        local row = byId[id]
        if row == nil then
            -- Named but not in the table. Drawn as a gap rather than skipped,
            -- so the grid is not silently short.
            rows[#rows + 1] = { key = tostring(id), cells = {
                bonus = '<span class="error">no bonus ' .. tostring(id) .. '</span>' } }
        else
            rows[#rows + 1] = { key = tostring(id), cells = {
                icon = '[[File:Gold Ball Shop ' .. tostring(row.order) .. '.png|' .. ICON .. '|link=]]',
                bonus = "'''" .. tostring(row.bonus or '') .. "'''",
                -- No max level on a card: it is the same for every bonus in
                -- the shop, and p.beyond states the levels past the gold balls.
                most = mostBonus(row),
                -- No ball beside the number: the wiki has no file for a plain
                -- gold ball, and a red link is worse than a bare figure.
                cost = commas(row.costToMax),
            } }
        end
    end
    -- A card per bonus, the bonus naming it.
    return T.draw(frame, { name = 'shop', form = 'upgrade', title = 'bonus', across = ACROSS, class = classes, caption = caption,
        rows = rows, columns = { { id = 'icon', head = 'Icon' }, { id = 'bonus', head = 'Bonus' },
            { id = 'most', head = 'Max Bonus' }, { id = 'cost', head = 'Cost to Max' } } })
end

-- Every bonus the shop sells, as one searchable table, with the ones on offer
-- now marked.
--
-- `wikitable-sortable` is the wiki's own gadget and it FILTERS rather than
-- sorts: `data-sortable-options` names the choices in its dropdown and
-- `data-sortable-default` picks one to start on, so the table opens showing the
-- current rotation and the reader clears the filter to see all of them.
--
-- Which nine are on offer is hand-set in `purchasable`: a rotation is an event
-- with no date in the game's files.
function p.all(frame)
    local ok, rows = pcall(mw.ext.cargo.query, 'ArcadeShop',
        'Ordering,Bonus,MaxBonus,IsPercent,CostToMax',
        { orderBy = 'Ordering', limit = '500' })
    if not ok or not rows or #rows == 0 then return '' end

    local buying = {}
    for one in tostring(frame.args.purchasable or ''):gmatch('%d+') do
        buying[tonumber(one)] = true
    end

    -- The bot's own row for each bonus, by its order: the curve its level box
    -- fills the bonus from, and the formula its costs are priced by.
    local byOrder = {}
    for _, one in ipairs(T.rows('Arcade', 'bonuses') or {}) do byOrder[one.order] = one end
    local PerLevel = require('Module:PerLevel')

    local drawn = {}
    -- The levels past the gold balls that the second pet raises a bonus at.
    local raised = {}
    for _, row in ipairs(rows) do
        -- A row with no Ordering is not a bonus. Saving `Module:Arcade` leaves
        -- one empty row behind in the table every time -- it clears on the next
        -- `Special:RecreateCargoData` -- and drawing it would put a blank line
        -- and a red picture link in the middle of the shop.
        -- Nor is a row the data no longer holds (a bonus the game dropped, or one it has not named).
        if row.Ordering ~= nil and tostring(row.Ordering) ~= '' and byOrder[tonumber(row.Ordering)] then
            local one = byOrder[tonumber(row.Ordering)]
            -- The game's sentence with its mark filled by the curve: +{1 per level} Base Damage,
            -- and for a multiplier ({1 + 0.15 per level}x Trapping Critters).
            local effect = ''
            if one.curve then
                effect = tostring(one.effect or ''):gsub('[{}]', function(mark)
                    return PerLevel.text(one.curve, mark == '}' and 'multi' or 'value')
                end, 1)
            end
            -- Typed a level, the costs show under the bonus, so a narrow screen reads
            -- the box, the bonus and its costs without scrolling the table sideways.
            if one.cost then
                effect = effect .. T.costs({ formula = one.cost, max = one.maxLevel, format = 'full',
                    note = 'Before the Gold Ball Stamp.' })
            end
            local cells = {}
            for _, step in ipairs(one.steps or {}) do
                cells['step' .. step.level] = inUnit(one, step.value)
                cells['step' .. step.level .. 'Owned'] = inUnit(one, step.withCompanion)
                if step.withBoth and step.withOmegaCompanion ~= step.value then
                    cells['step' .. step.level .. 'Omega'] = inUnit(one, step.withOmegaCompanion)
                    cells['step' .. step.level .. 'Both'] = inUnit(one, step.withBoth)
                    raised[step.level] = true
                end
            end
            drawn[#drawn + 1] = { key = tostring(row.Ordering), maxLevel = one.maxLevel, cells = {
                bonus = '{{Icons|Gold Ball Shop ' .. tostring(row.Ordering) .. '|text=' .. tostring(one.bonus or row.Bonus or '') .. '}}',
                effect = effect,
                cost = commas(row.CostToMax),
                gold = inUnit(one, one.maxBonus), goldOwned = inUnit(one, one.maxBonusOwned),
                buying = buying[tonumber(row.Ordering)] and 'Purchasable' or '',
            } }
            for id, cell in pairs(cells) do drawn[#drawn].cells[id] = cell end
        end
    end
    -- The bonus at the last gold ball level and at each level past it, each without and with the
    -- pet that doubles it, and at a level the second pet raises, with that pet and with both; the
    -- last is the most a bonus reaches.
    local doubler, omega = pet('companion') or '', pet('omega_companion') or ''
    local owned = ' w/ ' .. doubler .. ' '
    local first = byOrder[1] or {}
    local columns = { { id = 'bonus', head = ' Bonus ' }, { id = 'effect', head = ' Effect ' },
        { id = 'gold', head = ' Lv ' .. T.amount(first.maxLevel or 0) .. ' ' }, { id = 'goldOwned', head = owned } }
    for _, step in ipairs(T.rows('Arcade', 'beyond') or {}) do
        columns[#columns + 1] = { id = 'step' .. step.level, head = stepHead(step) }
        columns[#columns + 1] = { id = 'step' .. step.level .. 'Owned', head = owned }
        if raised[step.level] then
            columns[#columns + 1] = { id = 'step' .. step.level .. 'Omega', head = ' w/ ' .. omega .. ' ' }
            columns[#columns + 1] = { id = 'step' .. step.level .. 'Both', head = ' w/ ' .. doubler .. ' and ' .. omega .. ' ' }
        end
    end
    columns[#columns + 1] = { id = 'cost', head = ' Cost to Max ' }
    columns[#columns + 1] = { id = 'buying', head = ' ' }
    -- The sortable gadget filters this table on its last column: it stays a
    -- table. The last heading is left empty, as the hand-written table left
    -- it: the word itself is in the cells, which is what the filter matches on.
    return T.draw(frame, { name = 'all', form = 'table', class = 'wikitable wikitable-sortable',
        attrs = 'data-sortable-options="Purchasable" data-sortable-default="Purchasable"',
        caption = frame.args.caption, rows = drawn, columns = columns })
end

-- The levels past the gold balls: the price of reaching each, in its own
-- currency, and what a bonus is multiplied by there. The cards' Cost to Max
-- is the gold balls alone.
-- A curve's value at a level, for each kind the bonuses publish (Module:PerLevel's kinds).
local function curveAt(curve, level)
    if curve == nil then return nil end
    if curve.kind == 'add' then return (curve.per or 0) * level end
    if curve.kind == 'decay' then return (curve.x1 or 0) * level / ((curve.x2 or 0) + level) end
    if curve.kind == 'intervalAdd' then return (curve.x1 or 0) + math.floor(level / curve.x2) end
    return nil
end

function p.beyond(frame)
    local rows = {}
    local first
    -- The data gives the first bonus's value at each level: over its curve there, the step's multiplier.
    local bonus
    for _, one in ipairs(T.rows('Arcade', 'bonuses') or {}) do
        if one.order == 1 then bonus = one end
    end
    for _, one in ipairs(T.rows('Arcade', 'beyond')) do
        first = first or one.level
        rows[#rows + 1] = { key = tostring(one.level), cells = {
            level = T.amount(one.level),
            price = T.amount(one.price) .. 'x ' .. (currencyName(one) or ''),
            bonus = T.amount(one.value / (curveAt(bonus and bonus.curve, one.level) or one.value)) .. 'x',
        } }
    end
    if first == nil then return '' end
    local caption = frame.args.caption
    if caption == nil or caption == '' then caption = 'Beyond Level ' .. tostring(first - 1) end
    return T.draw(frame, { name = 'beyond', form = 'table', caption = caption, rows = rows,
        columns = { { id = 'level', head = 'Level' }, { id = 'price', head = 'Price' },
            { id = 'bonus', head = 'Bonus' } } })
end

-- A bucket's amount as the panel writes it: a number, or "50xLV" (that much
-- per level of the character), {50 per level} here.
local function amount(text)
    local per = tostring(text):match('^(%d+)xLV$')
    if per then return T.perLevel(tonumber(per)) end
    return tonumber(text) and T.amount(tonumber(text)) or tostring(text)
end

-- The note for a reward whose bucket panel shows another chance than its code draws, or none.
local function panelNote(reward)
    local draws = string.format('its code draws it at %g%%', reward.chance * 100)
    if reward.panelChance == nil then
        return "The game's bucket panel does not list this reward; " .. draws .. '.'
    end
    return string.format("The game's bucket panel shows %g%%; ", reward.panelChance) .. draws .. '.'
end

function p.buckets(frame)
    local notes = T.notes('Data:Arcade Notes')
    local tabs = {}
    for _, bucket in ipairs(T.rows('Arcade', 'buckets')) do
        local named = notes.get('buckets', bucket.tier) or {}
        local rows = {}
        for _, reward in ipairs(bucket.rewards) do
            local picture = rewardPicture(reward.reward)
            -- Where the bucket's panel says another chance than its code draws, or omits the reward.
            local said = reward.panelAgrees and '' or ('<br><small>' .. panelNote(reward) .. '</small>')
            if reward.items then
                for _, one in ipairs(reward.items) do
                    rows[#rows + 1] = { key = reward.reward .. ':' .. one.item, cells = {
                        amount = T.amount(one.count), reward = picture .. '{{ItemDisplay|' .. one.item .. '}}',
                        chance = T.chance(reward.chance * one.share) .. said,
                    } }
                end
            else
                local name = (notes.get('rewards', reward.reward) or {}).name or ''
                rows[#rows + 1] = { key = reward.reward, cells = {
                    amount = amount(reward.amount), reward = picture .. ' ' .. name, chance = T.chance(reward.chance) .. said,
                } }
            end
        end
        local drawn = T.draw(frame, { name = 'bucket' .. bucket.tier, notes = notes, class = 'wikitable',
            style = 'min-width:45%;', rows = rows, columns = {
                { id = 'amount', head = 'style="width:15%;"|Amount' }, { id = 'reward', head = 'Reward' },
                { id = 'chance', head = 'style="width:20%;"|Chance' } } })
        tabs[#tabs + 1] = { name = named.name or bucket.name or ('Bucket ' .. (bucket.tier + 1)),
            body = '[[File:Arcade Bucket ' .. (bucket.tier + 1) .. '.png]]\n' .. drawn }
    end
    -- Every bucket's and reward's note marked as read: each is read by one tab.
    for _, bucket in ipairs(T.rows('Arcade', 'buckets')) do
        notes.get('buckets', bucket.tier)
        for _, reward in ipairs(bucket.rewards) do notes.get('rewards', reward.reward) end
    end
    local stray = {}
    for _, table_name in ipairs({ 'buckets', 'rewards' }) do
        for _, line in ipairs(notes.problems(table_name)) do stray[#stray + 1] = line end
    end
    return T.tabs(frame, { tabs = tabs }) .. table.concat(stray, '\n')
end

--- caption=: each reward's chance per ball launched, the likeliest first: a
--- ball's expected count of it, the balls its portals and the jackpot drop
--- included. A reward that hands out one of several items lists each.
function p.odds(frame)
    local notes = T.notes('Data:Arcade Notes')
    local rows = {}
    for _, one in ipairs(T.rows('Arcade', 'odds')) do
        local picture = rewardPicture(one.id)
        local name
        if one.items then
            local items = {}
            for _, item in ipairs(one.items) do items[#items + 1] = '{{ItemDisplay|' .. item.item .. '}}' end
            name = table.concat(items, '<br>')
        else
            name = (notes.get('rewards', one.id) or {}).name or ''
        end
        rows[#rows + 1] = { key = one.id, cells = { reward = picture .. ' ' .. name, chance = T.chance(one.perLaunch) } }
    end
    return T.draw(frame, { name = 'odds', notes = notes, class = 'wikitable sortable', caption = frame.args.caption,
        rows = rows, columns = { { id = 'reward', head = 'Item' }, { id = 'chance', head = 'Chance per ball launched' } } })
end

-- The bonuses' costs to max, without and with the Gold Ball Stamp's most
-- reduction: bonuses sharing a cost are one row, the most shared one Standard
-- Cost, every other naming its bonuses.
function p.costs(frame)
    local T = require('Module:GameTable')
    local groups, order = {}, {}
    for _, one in ipairs(T.rows('Arcade', 'bonuses')) do
        local reduced = one.costToMaxReduced
        local key = string.format('%d|%d', one.costToMax, reduced or 0)
        if not groups[key] then
            groups[key] = { full = one.costToMax, reduced = reduced, names = {} }
            order[#order + 1] = key
        end
        table.insert(groups[key].names, one.bonus)
    end
    local most
    for _, key in ipairs(order) do
        if not most or #groups[key].names > #groups[most].names then most = key end
    end
    local lang = mw.getContentLanguage()
    local rows = {}
    for _, key in ipairs(order) do
        local one = groups[key]
        rows[#rows + 1] = { key = key, cells = {
            name = key == most and 'Standard Cost' or table.concat(one.names, ', '),
            full = lang:formatNum(one.full), reduced = one.reduced and lang:formatNum(one.reduced) or '&mdash;',
        } }
    end
    return T.draw(frame, { name = 'costs', form = 'table', style = 'max-width:40%;', rows = rows, columns = {
        { id = 'name', head = 'Bonus Name' }, { id = 'full', head = 'Full Cost' }, { id = 'reduced', head = 'w/ Max Reduction' } } })
end

return p
-- Reads the arcade data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:Arcade/data.json and is written by the bot from the
-- game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store  emits one ArcadeShopStore per bonus. Data:Arcade calls this, and
--          that is what fills the ArcadeShop Cargo table.
-- p.shop   draws a named set of bonuses as a grid, for a shop rotation.
-- p.count  how many bonuses the shop holds.
-- p.buckets every bucket's rewards, one tab each: amount, reward, chance. An
--          item reward is a row per item it can hand out, at its share of the
--          chance; the bucket's name and a non-item reward's name are the
--          wiki's, on Data:Arcade Notes (see Template:TableNote).
-- p.odds   each reward's chance per ball launched, from the ball's motion

local T = require('Module:GameTable')
local data = mw.loadJsonData('Module:Arcade/data.json')
local T = require('Module:GameTable')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, one in ipairs(data.bonuses) do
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

-- `#data.bonuses` is 0 here, not 72. mw.loadJsonData hands back a read-only
-- proxy table and the length operator is not implemented on it -- `ipairs`
-- walks it correctly, so the two disagree and only the count is wrong.
function p.count()
    local found = 0
    for _ in ipairs(data.bonuses) do found = found + 1 end
    return found
end

-- A whole number with thousands separators: 284977 -> 284,977.
--
-- Not {{Numdisplay}}, which writes 285 K above a hundred thousand. A price is
-- given exactly.
local function commas(number)
    local digits = tostring(number or ''):gsub('[^%d]', '')
    if digits == '' then return '' end
    local said = digits
    local more
    repeat
        said, more = said:gsub('^(%d+)(%d%d%d)', '%1,%2')
    until more == 0
    return said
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

    local wanted = {}
    for _, one in ipairs(ids) do wanted[#wanted + 1] = tostring(one) end
    local ok, rows = pcall(mw.ext.cargo.query, 'ArcadeShop',
        'Ordering,Bonus,MaxBonus,IsPercent,MaxLevel,CostToMax',
        {
            where = 'Ordering IN (' .. table.concat(wanted, ',') .. ')',
            limit = tostring(#ids),
        })
    if not ok or not rows or #rows == 0 then return '' end

    local byId = {}
    for _, row in ipairs(rows) do
        if row.Ordering ~= nil then byId[tonumber(row.Ordering)] = row end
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
            local most = tostring(row.MaxBonus or '')
            if tostring(row.IsPercent) == '1' then most = most .. '%' end
            rows[#rows + 1] = { key = tostring(id), cells = {
                icon = '[[File:Gold Ball Shop ' .. tostring(row.Ordering) .. '.png|' .. ICON .. '|link=]]',
                bonus = "'''" .. tostring(row.Bonus or '') .. "'''",
                -- No max level on a card: it is 100 for every bonus in the
                -- shop. `MaxLevel` is in Cargo for a page that wants to state
                -- it once.
                most = most,
                -- No ball beside the number: the wiki has no file for a plain
                -- gold ball, and a red link is worse than a bare figure.
                cost = commas(row.CostToMax),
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
    for _, one in ipairs(data.bonuses or {}) do byOrder[one.order] = one end
    local PerLevel = require('Module:PerLevel')

    local drawn = {}
    for _, row in ipairs(rows) do
        -- A row with no Ordering is not a bonus. Saving `Module:Arcade` leaves
        -- one empty row behind in the table every time -- it clears on the next
        -- `Special:RecreateCargoData` -- and drawing it would put a blank line
        -- and a red picture link in the middle of the shop.
        if row.Ordering ~= nil and tostring(row.Ordering) ~= '' then
            local most = tostring(row.MaxBonus or '')
            if tostring(row.IsPercent) == '1' then most = most .. '%' end
            local one = byOrder[tonumber(row.Ordering)] or {}
            -- The game's sentence with its mark filled by the curve: +{1 per level} Base Damage.
            local effect = one.curve and tostring(one.effect or ''):gsub('{', function()
                return PerLevel.text(one.curve)
            end, 1) or ''
            -- Typed a level, the costs show under the bonus, so a narrow screen reads
            -- the box, the bonus and its costs without scrolling the table sideways.
            if one.costFormula then
                effect = effect .. T.costs({ formula = one.costFormula, max = one.maxLevel, format = 'full',
                    note = 'Before the Gold Ball Stamp.' })
            end
            drawn[#drawn + 1] = { key = tostring(row.Ordering), maxLevel = one.maxLevel, cells = {
                bonus = '{{Icons|Gold Ball Shop ' .. tostring(row.Ordering) .. '|text=' .. tostring(row.Bonus or '') .. '}}',
                effect = effect,
                most = most, cost = commas(row.CostToMax),
                buying = buying[tonumber(row.Ordering)] and 'Purchasable' or '',
            } }
        end
    end
    -- The sortable gadget filters this table on its last column: it stays a
    -- table. The last heading is left empty, as the hand-written table left
    -- it: the word itself is in the cells, which is what the filter matches on.
    return T.draw(frame, { name = 'all', form = 'table', class = 'wikitable wikitable-sortable',
        attrs = 'data-sortable-options="Purchasable" data-sortable-default="Purchasable"',
        caption = frame.args.caption, rows = drawn, columns = {
            { id = 'bonus', head = ' Bonus ' }, { id = 'effect', head = ' Effect ' }, { id = 'most', head = ' Max Bonus ' },
            { id = 'cost', head = ' Cost to Max ' }, { id = 'buying', head = ' ' } } })
end

-- A bucket's amount as the panel writes it: a number, or "50xLV" (that much
-- per level of the character), {50 per level} here.
local function amount(text)
    local per = tostring(text):match('^(%d+)xLV$')
    if per then return T.perLevel(tonumber(per)) end
    return tonumber(text) and T.amount(tonumber(text)) or tostring(text)
end

function p.buckets(frame)
    local notes = T.notes('Data:Arcade Notes')
    local tabs = {}
    for _, bucket in ipairs(data.buckets) do
        local named = notes.get('buckets', bucket.tier) or {}
        local rows = {}
        for _, reward in ipairs(bucket.rewards) do
            local picture = '[[File:Arcade Reward ' .. reward.picture .. '.png]]'
            if reward.items then
                for _, one in ipairs(reward.items) do
                    rows[#rows + 1] = { key = reward.id .. ':' .. one.item, cells = {
                        amount = T.amount(one.count), reward = picture .. '{{ItemDisplay|' .. one.item .. '}}',
                        chance = T.chance(reward.chance * one.share),
                    } }
                end
            else
                local name = (notes.get('rewards', reward.id) or {}).name or ''
                rows[#rows + 1] = { key = reward.id, cells = {
                    amount = amount(reward.amount), reward = picture .. ' ' .. name, chance = T.chance(reward.chance),
                } }
            end
        end
        local drawn = T.draw(frame, { name = 'bucket' .. bucket.tier, notes = notes, class = 'wikitable',
            style = 'min-width:45%;', rows = rows, columns = {
                { id = 'amount', head = 'style="width:15%;"|Amount' }, { id = 'reward', head = 'Reward' },
                { id = 'chance', head = 'style="width:20%;"|Chance' } } })
        tabs[#tabs + 1] = (named.name or ('Bucket ' .. (bucket.tier + 1))) .. '=\n[[File:Arcade Bucket ' ..
            (bucket.tier + 1) .. '.png]]\n' .. drawn
    end
    -- Every bucket's and reward's note marked as read: each is read by one tab.
    for _, bucket in ipairs(data.buckets) do
        notes.get('buckets', bucket.tier)
        for _, reward in ipairs(bucket.rewards) do notes.get('rewards', reward.id) end
    end
    local stray = {}
    for _, table_name in ipairs({ 'buckets', 'rewards' }) do
        for _, line in ipairs(notes.problems(table_name)) do stray[#stray + 1] = line end
    end
    return frame:extensionTag('tabber', table.concat(tabs, '\n|-|')) .. table.concat(stray, '\n')
end

--- caption=: each reward's chance per ball launched, the likeliest first: a
--- ball's expected count of it, the balls its portals and the jackpot drop
--- included. A reward that hands out one of several items lists each.
function p.odds(frame)
    local notes = T.notes('Data:Arcade Notes')
    local rows = {}
    for _, one in ipairs(data.odds) do
        local picture = '[[File:Arcade Reward ' .. one.picture .. '.png]]'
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
    for at, one in ipairs(data.bonuses) do
        local reduced = data.reducedCosts[at]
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

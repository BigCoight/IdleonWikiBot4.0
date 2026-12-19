-- Draws an event edition's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Events/data.json and is written by the bot from the
-- game's own code, each edition read from the build that ran it. Do not edit
-- that page: the next run replaces it. This module is safe to edit -- it is
-- presentation.
--
-- Every function takes edition=<Event> <Year>, as the data names it
-- (edition=Cropfall 2026):
--
-- p.prizes  the minigame's prize tiers, best first, with the chance the game
--           shows for each
-- p.shop    the shop lineup in the game's order, four upgrades to a page, at
--           the edition's prices; |dividers=no leaves out the rows between pages
-- p.box     one box's loot for an ordinary box (box=<item name or id>, the
--           first box when omitted), with any milestone prize above it
-- p.uses    what an item's own use hands out (item=<item name or id>)

local data = mw.loadJsonData('Module:Events/data.json')
local T = require('Module:GameTable')

local p = {}

--- The account prizes by slot. A list in the data: a JSON object keyed by
--- numbers reaches Lua with its keys turned into numbers.
local CURRENCIES = {}
for _, one in ipairs(data.currencies) do CURRENCIES[tostring(one.slot)] = one end

--- The wiki's colours for the six prize tiers, best first.
local TIER_COLOURS = {
    'rgba(27, 255, 252, 0.5)', 'rgba(222, 76, 220, 0.5)', 'rgba(255, 74, 70, 0.5)',
    'rgba(242, 156, 29, 0.5)', 'rgba(160, 224, 38, 0.5)', 'rgba(238, 189, 189, 0.5)',
}

--- The rows written between shop pages: what buying out a page unlocks. The
--- page names are the wiki's.
local SHOP_DIVIDERS = {
    [2] = 'Obtaining all bonuses from regular shop unlocks Blackmarket',
    [3] = 'Obtaining all bonuses from Blackmarket unlocks Forbidden Aisle',
}

local function edition(frame)
    local wanted = mw.text.trim(frame.args.edition or '')
    for _, one in ipairs(data.editions) do
        if one.key == wanted then return one end
    end
    error('Module:Events: no edition "' .. wanted .. '" in Module:Events/data.json')
end

--- An exact figure in full, with separators: a price the reader pays.
local function exact(value)
    return mw.getContentLanguage():formatNum(value)
end

local function item(name) return '{{ItemDisplay|' .. name .. '}}' end

--- How many entries a list from the data holds. The data is a read-only proxy,
--- on which # is 0.
local function size(list)
    local n = 0
    for _ in ipairs(list) do n = n + 1 end
    return n
end

--- An account prize (Event Points, Cosmic Balls) by its slot.
local function currency(slot, quantity)
    local shown = CURRENCIES[tostring(slot)]
    local label
    if shown.item then
        label = item(shown.item) .. 's'
    else
        label = '{{Icons|' .. shown.icon .. '|link=' .. (shown.link or '') .. '|text=' .. shown.name .. '}}'
    end
    return T.amount(quantity) .. 'x ' .. label
end

--- `12`, or `12-15` for a range, as amounts.
local function amount(entry)
    if entry.computed then return 'Varies' end
    if entry.low then return T.amount(entry.low) .. '&ndash;' .. T.amount(entry.high) end
    return T.amount(entry.quantity)
end

local function ordinal(n)
    local last, lastTwo = n % 10, n % 100
    if lastTwo >= 11 and lastTwo <= 13 then return n .. 'th' end
    return n .. (({ 'st', 'nd', 'rd' })[last] or 'th')
end

--- A band of box counts: "Boxes 1&ndash;150", "Box 500", "After the 400th".
local function counts(band)
    local parts = {}
    for _, span in ipairs(band.counts) do
        if span.after then
            parts[#parts + 1] = 'after the ' .. ordinal(span.after)
        elseif span.to == nil then
            parts[#parts + 1] = ordinal(span.from) .. ' on'
        elseif span.to == span.from then
            parts[#parts + 1] = ordinal(span.from)
        else
            parts[#parts + 1] = ordinal(span.from) .. '&ndash;' .. ordinal(span.to)
        end
    end
    local text = table.concat(parts, ', ')
    return text:sub(1, 1):upper() .. text:sub(2)
end

--- `floor(add + mul x level^power)` as a page writes it, the level being the
--- character's.
local function formula(stat)
    local text = 'level<sup>' .. stat.power .. '</sup>'
    if stat.mul and stat.mul ~= 1 then text = stat.mul .. ' &times; ' .. text end
    if stat.add and stat.add ~= 0 then text = T.amount(stat.add) .. ' + ' .. text end
    return 'floor(' .. text .. ')'
end

--- The lines a box states beside its table: where it cannot be opened, a
--- once-per-account bonus, an override roll, and a replacing prize.
local function box_lines(frame, box)
    local out = {}
    if box.notOpened then
        out[#out + 1] = "Can't be opened " .. mw.text.listToText(box.notOpened, ', ', ' or ') .. '.'
    end
    for _, once in ipairs(box.oncePerAccount or {}) do
        local given = {}
        for _, entry in ipairs(once.items) do given[#given + 1] = item(entry.name) end
        out[#out + 1] = 'The first ' .. item(box.box) .. ' opened'
            .. (box.onceWhileEvent and ' while the event runs' or '') .. ' gives '
            .. amount(once) .. ' of ' .. (#given > 1 and ('one of ' .. table.concat(given, ', ')) or given[1])
            .. ' instead, once per account.'
    end
    if box.override then
        out[#out + 1] = '1 in ' .. exact(box.override.oneIn) .. ' opened becomes a '
            .. item(box.override.name) .. ' instead.'
    end
    local rare = box.rare
    if rare then
        out[#out + 1] = item(rare.name) .. ' replaces the roll on every ' .. ordinal(rare.every) .. ' '
            .. item(box.box) .. ' opened while fewer than ' .. exact(rare.below)
            .. ' have been, and on 1 in ' .. exact(rare.oneIn) .. ' of the others, with the chance below. '
            .. 'Winning it adds ' .. exact(rare.adds) .. ' to the count, after which it comes with a chance of '
            .. T.chance(rare.afterWon) .. ' per box.'
        local rows = {}
        for _, at in ipairs(rare.at) do
            local opened = ordinal(at.count) .. ((rare.certainFrom and at.count == rare.certainFrom) and ' on' or '')
            rows[#rows + 1] = { key = at.count, cells = {
                opened = opened, chance = at.chance >= 1 and 'Certain' or T.chance(at.chance),
            } }
        end
        out[#out + 1] = T.draw(frame, { caption = 'Rare Drop Chance by Box Opened',
            columns = { { id = 'opened', head = 'Opened' }, { id = 'chance', head = 'Chance on that one' } },
            rows = rows,
        })
    end
    return out
end

function p.prizes(frame)
    local one = edition(frame)
    local rows = {}
    for _, tier in ipairs(one.minigame.tiers) do
        local prizes = {}
        for _, rank in ipairs(tier.ribbons) do
            prizes[#prizes + 1] = '1x {{Icons|Ribbon Rank ' .. rank .. '|text=Ribbon Rank ' .. rank .. '}}'
        end
        for _, paid in ipairs(tier.currencies) do
            prizes[#prizes + 1] = currency(paid.slot, paid.quantity)
        end
        for _, given in ipairs(tier.items) do
            prizes[#prizes + 1] = T.amount(given.quantity) .. 'x ' .. item(given.name)
        end
        for _ in ipairs(tier.gifts or {}) do
            prizes[#prizes + 1] = '1x {{Icons|Daily Gift|link=Daily Gifts|text=Daily Gift}}'
        end
        rows[#rows + 1] = {
            key = tier.tier,
            line = " style='background-color: " .. (TIER_COLOURS[tier.tier] or 'transparent') .. "'",
            cells = { prize = table.concat(prizes, ', '), chance = T.chance(tier.chance) },
        }
    end
    return T.draw(frame, {
        caption = (frame.args.caption or '') ~= '' and frame.args.caption or one.minigame.name or 'Prizes',
        columns = { { id = 'prize', head = 'Prize' }, { id = 'chance', head = 'Chance' } },
        rows = rows,
    })
end

function p.shop(frame)
    local one = edition(frame)
    local dividers = frame.args.dividers ~= 'no'
    local rows, page = {}, 1
    for _, upgrade in ipairs(one.shop) do
        if upgrade.page ~= page then
            page = upgrade.page
            if dividers and SHOP_DIVIDERS[page] then
                rows[#rows + 1] = { raw = "|colspan='3' style='text-align: center'|'''" .. SHOP_DIVIDERS[page] .. "'''" }
            end
        end
        rows[#rows + 1] = { key = upgrade.name, cells = {
            name = '[[File:' .. upgrade.name .. '.png|40px|link=]] ' .. upgrade.name,
            price = exact(upgrade.price),
            description = T.text(upgrade.description),
        } }
    end
    -- Cards by default: the name on top, the description, then the price at
    -- the card's foot.
    return T.draw(frame, {
        caption = (frame.args.caption or '') ~= '' and frame.args.caption or 'Shop', view = 'cards',
        columns = { { id = 'name', head = 'Upgrade', card = 'head' },
            { id = 'price', head = '{{Icons|Event Point|18}} Price', card = 'foot' },
            { id = 'description', head = 'Description', card = 'body' } },
        rows = rows,
    })
end

local function chosen(list, wanted, name, id)
    wanted = mw.text.trim(wanted or '')
    for _, entry in ipairs(list) do
        if wanted == '' or entry[name] == wanted or entry[id] == wanted then return entry end
    end
    return nil
end

--- A spawning box's tables: which monster, then (where the code draws it) how
--- many, each rolled afresh.
local function spawn_tables(frame, box, part)
    local out = {}
    if box.spawns and (part == '' or part == 'spawns') then
        local spawned = {}
        for _, one in ipairs(box.spawns) do
            spawned[#spawned + 1] = { key = one.name, cells = {
                monster = '{{Enemy|' .. one.name .. '}}', chance = T.chance(one.chance),
            } }
        end
        out[#out + 1] = T.draw(frame, {
            class = frame.args.class or 'wikitable',
            caption = frame.args.caption or 'Spawned Monsters',
            columns = { { id = 'monster', head = 'Spawns' }, { id = 'chance', head = 'Chance' } },
            rows = spawned,
        })
        if box.spawned and box.spawned.hp then
            out[#out + 1] = frame:preprocess('The monster has ' .. formula(box.spawned.hp) .. ' HP and gives '
                .. formula(box.spawned.exp) .. " EXP, the level being the opening character's.")
        end
    end
    if box.spawnCounts and (part == '' or part == 'number') then
        local counted = {}
        for _, one in ipairs(box.spawnCounts) do
            counted[#counted + 1] = { key = one.count, cells = {
                count = exact(one.count), chance = T.chance(one.chance),
            } }
        end
        out[#out + 1] = T.draw(frame, {
            class = frame.args.class or 'wikitable',
            caption = frame.args.caption or 'Monsters Spawned',
            columns = { { id = 'count', head = 'Monsters' }, { id = 'chance', head = 'Chance' } },
            rows = counted,
        })
    end
    return out
end

--- `part=drops`, `spawns` or `number` draws one of a box's tables; none draws all.
function p.box(frame)
    local one = edition(frame)
    local box = chosen(one.boxes, frame.args.box, 'box', 'boxId')
    if not box then error('Module:Events: no box "' .. (frame.args.box or '') .. '" in ' .. one.key) end
    local part = mw.text.trim(frame.args.part or '')
    if part ~= '' and part ~= 'drops' then
        local drawn = spawn_tables(frame, box, part)
        if #drawn == 0 then error('Module:Events: ' .. one.key .. ' ' .. box.box .. ' has no part "' .. part .. '"') end
        return table.concat(drawn, '\n\n')
    end
    local out = {}
    for _, milestone in ipairs(box.milestones) do
        local given = {}
        for _, entry in ipairs(milestone.items) do given[#given + 1] = item(entry.name) end
        local at = milestone.to == milestone.from and ordinal(milestone.from)
            or (ordinal(milestone.from) .. (milestone.once and '' or ('&ndash;' .. ordinal(milestone.to))))
        out[#out + 1] = frame:preprocess('The ' .. at .. ' ' .. item(box.box) .. ' opened gives ' ..
            table.concat(given, ', ') .. ' in place of the roll' .. (milestone.once and ', once.' or '.'))
    end
    for _, line in ipairs(box_lines(frame, box)) do out[#out + 1] = frame:preprocess(line) end
    local rows = {}
    for _, row in ipairs(box.rows) do
        -- A family (one of several cards) is one row per member, each its share.
        local share = row.chance and row.chance / size(row.items) or nil
        local cell = amount(row)
        if row.byCount then
            local lines = {}
            for _, band in ipairs(row.byCount) do lines[#lines + 1] = counts(band) .. ': ' .. amount(band) end
            cell = table.concat(lines, '<br>')
        end
        for _, entry in ipairs(row.items) do
            local shown = item(entry.name)
            if entry.note then shown = shown .. '{{Tooltip|' .. entry.note .. '|*}}' end
            rows[#rows + 1] = { key = entry.name, cells = {
                item = shown, chance = T.chance(share), amount = cell,
            } }
        end
    end
    if #rows > 0 then
        out[#out + 1] = T.draw(frame, {
            class = frame.args.class or 'wikitable',
            caption = frame.args.caption or 'Box Drops',
            columns = { { id = 'item', head = 'Item' }, { id = 'chance', head = 'Chance' },
                { id = 'amount', head = 'Amount' } },
            rows = rows,
        })
    end
    if part == '' then
        for _, drawn in ipairs(spawn_tables(frame, box, part)) do out[#out + 1] = drawn end
    end
    return table.concat(out, '\n\n')
end

function p.uses(frame)
    local one = edition(frame)
    local use = chosen(one.uses, frame.args.item, 'item', 'itemId')
    if not use then error('Module:Events: no item use "' .. (frame.args.item or '') .. '" in ' .. one.key) end
    local rows = {}
    for at, row in ipairs(use.rows) do
        local what
        if row.slot then
            local shown = CURRENCIES[tostring(row.slot)]
            what = shown.item and item(shown.item)
                or ('{{Icons|' .. shown.icon .. '|link=' .. (shown.link or '') .. '|text=' .. shown.name .. '}}')
        else
            what = item(row.name)
        end
        local given = amount(row)
        if row.times then
            given = exact(row.times) .. ' &times; ' .. given
        elseif row.timesLow then
            given = T.amount(row.timesLow) .. '&ndash;' .. T.amount(row.timesHigh) .. ' &times; ' .. given
        end
        rows[#rows + 1] = { key = at, cells = {
            item = what, chance = T.chance(row.chance), amount = given,
        } }
    end
    return T.draw(frame, {
        caption = frame.args.caption or 'Outcomes',
        columns = { { id = 'item', head = 'Outcome' }, { id = 'chance', head = 'Chance' },
            { id = 'amount', head = 'Amount' } },
        rows = rows,
    })
end

--- An NPC's quests as the edition's build offers them.
function p.quests(frame)
    local one = edition(frame)
    local wanted = mw.text.trim(frame.args.npc or '')
    local rows = {}
    for _, quest in ipairs(one.quests) do
        if quest.npc == wanted then
            rows[#rows + 1] = { key = quest.order, cells = {
                name = quest.name,
                text = T.text(quest.text),
                requirements = T.text(quest.requirements),
                rewards = quest.rewards,
            } }
        end
    end
    if #rows > 0 then
        return T.draw(frame, {
            caption = (frame.args.caption or '') ~= '' and frame.args.caption or (wanted .. ' quests'),
            columns = { { id = 'name', head = 'Quest' }, { id = 'text', head = 'Description' },
                { id = 'requirements', head = 'Requirements' }, { id = 'rewards', head = 'Rewards' } },
            rows = rows,
        })
    end
    error('Module:Events: no quests for "' .. wanted .. '" in ' .. one.key)
end

return p

-- Module:Killroy: draws the tables of Module:Killroy/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it draws each table
-- itself, over the bot's rows (T.rows) and values (T.values), and IdleonWikiBot
-- never rewrites it. Help:Bot Data/Modules shows how; Module:GameTable/doc lists the
-- helpers. The wiki's own words (the tier headings, the upgrades' names, links
-- and remarks) are TableNote calls on Data:Killroy Notes.
--
-- p.shop    the Skull Shop: one board of cards per row of offers, top row first,
--           as the shop draws them (Module:GameTable's p.cards)
-- p.rooms   the room upgrades offered at the end of a run
-- p.prime   Killroy Prime's damage bonus by total kills

local T = require('Module:GameTable')

local p = T.subject('Killroy', {})

-- How many entries a list of the bot's data holds: `#` counts none on data
-- read with mw.loadJsonData, so they are walked.
local function size(list)
    local found = 0
    for _ in ipairs(list or {}) do found = found + 1 end
    return found
end

local NOTES = 'Data:Killroy Notes'

-- The shop draws five offers to a row.
local PER_ROW = 5

-- A whole number as {{Numdisplay}} draws it: prices, purchases, runs, kills.
local function count(value)
    return '{{Numdisplay|' .. string.format('%d', value) .. '}}'
end

-- A multiplier the game prints, as it prints it: two decimals ("1.44x").
-- Decimal bonuses stay out of {{Numdisplay}}, which would write 1.10x as 1.1x.
local function printed(value)
    return string.format('%.2f', value)
end

-- A multiplier a reader applies, to four decimals: ×1.0143 against a printed
-- 1.44x is the point, and three significant figures would make it ×1.01.
local function factor(value)
    return (string.format('%.4f', value):gsub('0+$', ''):gsub('%.$', ''))
end

-- What a reader of the bonus is called on the page: the notes' name, else the
-- game's function.
local function readerName(notes, place)
    local note = notes.get('Readers', place)
    return (note and note.name and note.name ~= '') and note.name or place
end

-- The figure a reader takes from the bonus, as it takes it.
local function taken(reader, value)
    if reader.sum == 'percent' then return '+' .. printed(value * 100) .. '%' end
    if reader.sum == 'plain' then return '+' .. T.amount(value) end
    return '×' .. factor(value)
end

-- The game's text with its mark filled by the range it is printed over.
local function shopText(text, bonus)
    if not bonus then return text end
    local unit = bonus.unit
    local range = printed(bonus.from) .. unit .. ' → ' .. printed(bonus.to) .. unit
    local mark = bonus.mark:gsub('%p', '%%%0') .. unit:gsub('%p', '%%%0')
    return (text:gsub(mark, function() return range end))
end

-- The lines under a bonus: its curve, a swapped text, and every reader that
-- does not take what the shop prints.
local function bonusLines(notes, bonus)
    local lines = { "'''Bonus:''' " .. bonus.curve .. ', L = purchases' }
    if bonus.text then
        lines[#lines + 1] = "'''After " .. count(bonus.textFrom) .. " purchases:''' ''" ..
            (bonus.firstLine and (bonus.firstLine .. ' ') or '') .. shopText(bonus.text, bonus) .. "''"
    end
    if bonus.purchaseChance < 1 and bonus.rollWhileBelow then
        lines[#lines + 1] = 'The first ' .. count(bonus.rollWhileBelow) .. ' purchases count with ' ..
            T.chance(bonus.purchaseChance) .. ' each.'
    end
    for _, reader in ipairs(bonus.readers) do
        if reader.reading == 'Disagrees' then
            lines[#lines + 1] = "'''Applied to " .. readerName(notes, reader.place) .. ":''' " ..
                reader.term .. ', up to ' .. taken(reader, reader.capApplied) .. '. The game reads ' ..
                'this bonus as a percentage: ' .. count(bonus.examplePurchases) .. ' purchases show ' ..
                printed(bonus.exampleShown) .. bonus.unit .. ' and apply ' .. taken(reader, reader.applied) .. '.'
        elseif reader.reading == 'Unstated' then
            lines[#lines + 1] = "'''Also " .. readerName(notes, reader.place) .. ":''' " .. reader.term ..
                ', up to ' .. taken(reader, reader.capApplied) .. '.'
        else
            -- A reader that applies the bonus as shown draws no line; its name
            -- in the notes stays for the build where it does not.
            notes.mark('Readers', reader.place)
        end
    end
    return lines
end

-- What a purchase drops, each item with its share.
local function rewardLine(offer)
    local rewards = size(offer.rewards)
    if rewards == 0 then return nil end
    local parts = {}
    for _, reward in ipairs(offer.rewards) do
        local share = rewards > 1 and (' ' .. T.chance(reward.share)) or ''
        parts[#parts + 1] = '{{ItemDisplay|' .. reward.item .. '}}' .. share
    end
    local count = offer.quantity and offer.quantity > 1 and (' ×' .. T.amount(offer.quantity)) or ''
    return "'''Drops:''' " .. table.concat(parts, ', ') .. count
end

local function card(notes, offer, row)
    local note = notes.get('Shop', offer.offer) or {}
    local link = note.link or ''
    local body = {
        '[[File:Killroy Skull Shop ' .. tostring(offer.offer + 1) .. '.png|link=' .. link .. ']]',
        "'''" .. count(offer.price) .. "''' {{Icons|Killroy Skull}}",
        "''" .. shopText(offer.text, offer.bonus) .. "''",
    }
    local small = {}
    if offer.bonus then
        for _, line in ipairs(bonusLines(notes, offer.bonus)) do small[#small + 1] = line end
    end
    local drops = rewardLine(offer)
    if drops then small[#small + 1] = drops end
    if offer.weeklyLimit then small[#small + 1] = 'Sold ' .. T.amount(offer.weeklyLimit) .. ' times a week' end
    if note.note and note.note ~= '' then small[#small + 1] = note.note end
    if #small > 0 then body[#body + 1] = '<small>' .. table.concat(small, '<br>') .. '</small>' end
    return { row = row, column = offer.offer % PER_ROW, body = table.concat(body, '<br>') }
end

-- What each tier's opening rule reads, in words: RiftStuff's KillroyXtra reads
-- the Rift level, KillroyXtra2 the Billroy errand's step, with the row below open.
local OPENED_BY = {
    KillroyXtra = 'Opens at Rift level %s',
    KillroyXtra2 = 'Opens at step %s of the Billroy errand, once the row below is open',
}

-- A tier's heading: the notes' words, else what the data says opens it.
local function heading(notes, tier, first)
    local note = notes.get('Shop', 'tier ' .. tostring(tier))
    if note and note.header and note.header ~= '' then return note.header end
    if not first.unlockedBy then return 'Open from the start' end
    local words = OPENED_BY[first.unlockedBy] or (first.unlockedBy .. ' at %s')
    return (words:gsub('%%s', count(first.unlockedAt)))
end

function p.shop(frame)
    local notes = T.notes(NOTES)
    local tiers, order = {}, {}
    for _, offer in ipairs(T.rows('Killroy', 'shop')) do
        if not tiers[offer.tier] then
            tiers[offer.tier] = {}
            order[#order + 1] = offer.tier
        end
        table.insert(tiers[offer.tier], offer)
    end
    -- The shop draws its last row of offers at the top.
    table.sort(order, function(a, b) return a > b end)
    local out = {}
    for _, tier in ipairs(order) do
        local offers = tiers[tier]
        local cards, base = {}, offers[1].offer
        for _, offer in ipairs(offers) do
            cards[#cards + 1] = card(notes, offer, math.floor((offer.offer - base) / PER_ROW))
        end
        out[#out + 1] = "'''" .. heading(notes, tier, offers[1]) .. "'''"
        out[#out + 1] = T.cards(frame, { id = 'skull-shop-' .. tostring(tier), columns = PER_ROW, cards = cards })
    end
    for _, line in ipairs(notes.problems('Shop')) do out[#out + 1] = line end
    for _, line in ipairs(notes.problems('Readers')) do out[#out + 1] = line end
    return frame:preprocess(table.concat(out, '\n'))
end

-- An upgrade's effect, from its kind and numbers.
local function effect(room)
    local lines = {}
    if room.kind == 'value' then
        lines[#lines + 1] = 'The run lasts ' .. T.perLevel(room.perLevel):gsub('^{', '{' ..
            T.amount(room.atLevelOne - room.perLevel) .. ' + ') .. ' seconds.'
    elseif room.kind == 'count' then
        lines[#lines + 1] = 'Each of the timed spawns brings ' .. T.perLevel(room.perLevel) ..
            ' more mobs: the whole part for certain, the rest as a chance.'
    else
        local level = room.needsLevel and 'From level 1, a' or 'A'
        lines[#lines + 1] = level .. ' kill drops with ' .. T.chance(room.atLevelOne) .. ' at level 1' ..
            (room.perLevel and (', each level adding ' .. T.chance(room.perLevel)) or '') .. '.'
    end
    local worked = {}
    for _, term in ipairs(room.terms) do
        if room.formula:find(term.symbol, 1, true) then
            worked[#worked + 1] = term.symbol .. ' = ' .. T.amount(term.runAt)
        end
    end
    if #worked > 0 then
        lines[#lines + 1] = '<small>Worked with ' .. table.concat(worked, ', ') .. '.</small>'
    end
    if room.capLevel then
        lines[#lines + 1] = 'Levels past ' .. count(room.capLevel) .. ' change nothing.'
    end
    local drops = size(room.drops)
    if drops > 0 then
        local parts = {}
        for _, drop in ipairs(room.drops) do
            parts[#parts + 1] = '{{ItemDisplay|' .. drop.item .. '}}' ..
                (drops > 1 and (' ' .. T.chance(drop.share)) or '')
        end
        lines[#lines + 1] = "'''Drops:''' " .. table.concat(parts, ', ')
    end
    if size(room.cycle) > 0 then
        -- The items share the start of their names ("Talent Point "): written once.
        local common = room.cycle[1]
        for _, item in ipairs(room.cycle) do
            while common ~= '' and item:sub(1, #common) ~= common do common = common:sub(1, -2) end
        end
        common = common:match('^(.*%s)') or ''
        local short = {}
        for _, item in ipairs(room.cycle) do short[#short + 1] = item:sub(#common + 1) end
        lines[#lines + 1] = "'''Drops, in turn:''' " .. common .. table.concat(short, ', ') ..
            ', then again from the first.'
    end
    return table.concat(lines, '<br>')
end

local function formula(room)
    local key = {}
    for _, term in ipairs(room.terms) do
        if room.formula:find(term.symbol, 1, true) then key[#key + 1] = term.symbol .. ' = ' .. term.means end
    end
    return '<code>' .. room.formula .. '</code><br><small>L = level' ..
        (#key > 0 and ('; ' .. table.concat(key, '; ')) or '') .. '</small>'
end

function p.rooms(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    local found = T.rows('Killroy', 'rooms')
    for _, room in ipairs(found) do
        local note = notes.get('Rooms', room.slot) or {}
        local name = (note.name and note.name ~= '') and note.name or room.name
        rows[#rows + 1] = { key = room.slot, cells = {
            upgrade = '[[File:' .. room.picture .. '|link=]] ' .. name,
            runs = count(room.runs),
            effect = effect(room) .. ((note.note and note.note ~= '') and ('<br><small>' .. note.note .. '</small>') or ''),
            formula = formula(room),
        } }
    end
    local first = found[1]
    local offered = first.offered
    local key = {}
    for _, term in ipairs(first.terms) do
        if offered:find(term.symbol, 1, true) then key[#key + 1] = term.symbol .. ' = ' .. term.means end
    end
    local intro = 'At the end of a run, <code>' .. offered .. '</code> of the unlocked upgrades are offered' ..
        (#key > 0 and (' (' .. table.concat(key, '; ') .. ')') or '') .. '.\n'
    return intro .. T.draw(frame, {
        class = 'wikitable',
        columns = {
            { id = 'upgrade', head = 'Upgrade' },
            { id = 'runs', head = 'Runs to unlock', align = 'center' },
            { id = 'effect', head = 'Effect' },
            { id = 'formula', head = 'Formula' },
        },
        rows = rows,
        notes = notes,
        name = 'Rooms',
    })
end

function p.prime(frame)
    local notes = T.notes(NOTES)
    local head = notes.get('Prime', 'head')
    local caption = notes.get('Prime', 'caption')
    local per = 5
    local rows = {}
    if head and head.text and head.text ~= '' then
        rows[1] = { raw = "!colspan='" .. tostring(per * 2) .. "'|" .. head.text }
    end
    local capped
    for _, step in ipairs(T.rows('Killroy', 'prime')) do
        -- The Rift prints the multiplier to two decimals, as written here.
        local shown = printed(1 + step.percent / 100) .. 'x'
        if step.damage < step.percent then
            capped = capped or step
            shown = '{{Tooltip|' .. shown .. '|Damage takes ' .. printed(1 + step.damage / 100) .. 'x}}'
        end
        rows[#rows + 1] = { key = step.kills, cells = { kills = count(step.kills), multiplier = shown } }
    end
    -- Any total of kills, past the listed steps too, from the bot's formulas: the
    -- multiplier the Rift prints and the one damage takes.
    local formula = T.values('Killroy', 'prime')
    local box = (formula.percent and formula.damage) and T.atLevel({ name = 'prime',
        label = 'Total Kills', min = 0, outputs = {
            { label = 'Multiplier', formula = '1 + (' .. formula.percent .. ') / 100' },
            { label = 'Damage takes', formula = '1 + ' .. formula.damage } } }) or ''
    -- Five steps to a row, each its kills and multiplier: it stays a table.
    local out = { box .. T.draw(frame, { class = 'wikitable mw-collapsible', head = false, perRow = per,
        caption = (caption and caption.text) or 'Damage Multiplier For Total Kills',
        columns = { { id = 'kills' }, { id = 'multiplier' } }, rows = rows }) }
    if capped then
        out[#out + 1] = "''Damage takes at most " .. printed(1 + capped.damage / 100) .. 'x: from ' ..
            count(capped.kills) .. ' kills on, the Rift shows a higher multiplier than damage uses.' .. "''"
    end
    for _, line in ipairs(notes.problems('Prime')) do out[#out + 1] = line end
    return frame:preprocess(table.concat(out, '\n'))
end

return p
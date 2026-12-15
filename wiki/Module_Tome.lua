-- Module:Tome: puts the tome's lines into Cargo and draws its bonuses, from the
-- tables of Module:Tome/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it draws each table
-- itself, over the bot's rows (T.rows), and IdleonWikiBot never rewrites it.
-- Help:Bot Data/Modules shows how; Module:GameTable/doc lists the helpers.
--
-- p.store   emits one TomeStore per line. Data:Tome calls this, and that
--           is what fills the Cargo table.
-- p.count   how many lines the data holds, for a page that wants to say.
-- p.bonuses the Tome's bonuses, its pages, bubbles and epilogue: each
--           effect is the game's rule written out in Tome points. The
--           bonuses' names and how to get them are the wiki's, on
--           Data:Tome Bonus Notes (see Template:TableNote).
-- p.wishes  the Glimmerwick Candle's chance to come true at each Tome tier,
--           the best chance first.

local T = require('Module:GameTable')
local p = T.subject('Tome', {})

-- The tome's lines, each its name, key, place, unlock level and points.
local function lines() return T.rows('Tome', 'lines') end

local value = T.asText

function p.store(frame)
    local out = {}
    for _, one in ipairs(lines()) do
        out[#out + 1] = table.concat({
            '{{TomeStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|position=', value(one.position),
            '|level=', value(one.unlockLevel),
            '|quantity=', value(one.keyQuantity),
            '|total=', value(one.totalValue),
            '|scaling=', value(one.scaling),
            '|scalingId=', value(one.scalingId),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- A line's points at a quantity, for Template:TomeTable/row: a box for how much
-- of the line's metric the player has, and the points the Tome gives for it,
-- from the bot's formula (the game's TomePTS).
function p.points(frame)
    local key = frame.args[1]
    for _, one in ipairs(lines()) do
        if one.nameKey == key and one.pointsFormula then
            return T.levelGroup({ name = 'tome' .. tostring(one.position), minLevel = 0, digits = 8,
                placeholder = 'Qty', body = T.costs({ formula = one.pointsFormula, format = 'full',
                    lines = { { 'Points', 'next' } } }) })
        end
    end
    return ''
end

-- The screen's own explanation of a line (the text it shows when the line is
-- tapped), its glyphs drawn, with `then` (the line's note) on a line under it.
-- Template:TomeTable/row calls it with the row's NameKey.
function p.explanation(frame)
    local key, after = frame.args[1], mw.text.trim(frame.args['then'] or '')
    local said = ''
    for _, one in ipairs(lines()) do
        if one.nameKey == key then
            said = T.glyphs(one.explanation or '', 'Tome')
            break
        end
    end
    if said ~= '' and after ~= '' then return said .. '<br>' .. after end
    return said .. after
end

function p.count()
    -- Counted by walking: `#` counts nothing on data read with mw.loadJsonData.
    local found = 0
    for _ in ipairs(lines()) do found = found + 1 end
    return found
end

local figure = T.figure

-- floor(points ÷ step)^power, or floor((points − from) ÷ step)^power.
local function points(from, step, power)
    local counted = (from and from > 0) and ('(points − ' .. figure(from) .. ')') or 'points'
    return 'floor(' .. counted .. ' ÷ ' .. figure(step) .. ')^' .. figure(power)
end

-- A bubble's own curve: x1 × level ÷ (x2 + level), or x1 per level.
local function curve(one)
    if one.curve == 'decay' then
        return '{' .. figure(one.x1) .. ' × level ÷ (' .. figure(one.x2) .. ' + level)}'
    end
    return T.perLevel(one.x1 or 0)
end

local COLOURS = { ['Power Cauldron'] = 'Orange', ['Quicc Cauldron'] = 'Green', ['High-IQ Cauldron'] = 'Purple',
    ['Kazam Cauldron'] = 'Yellow' }

--- The Tome's bonuses in its three groups: the pages (the screen's formula
--- bonuses, a multiplier written as the screen does, 1 + the bonus ÷ 100),
--- the Tome bubbles, and the epilogue.
function p.bonuses(frame)
    local notes = T.notes('Data:Tome Bonus Notes')
    local bonuses = { pages = T.rows('Tome', 'bonusPages'), bubbles = T.rows('Tome', 'bonusBubbles'),
        epilogue = T.rows('Tome', 'bonusEpilogue') }
    local rows = {}
    for _, one in ipairs(bonuses.pages or {}) do
        local formula = figure(one.coefficient) .. ' × ' .. points(one.from, one.step, one.power)
        local text = one.text
        if one.beside then
            -- The screen drops the + and writes the % as x: a multiplier.
            text = text:gsub('%+', ''):gsub('%%', 'x')
            formula = '1 + ' .. formula .. ' ÷ 100'
        end
        rows[#rows + 1] = { key = 'page ' .. one.bonus, cells = {
            bonus = one.upgrade or T.text((text:gsub('[{}%%+]', ''))), effect = T.text(text, { ['{'] = '{' .. formula .. '}' }),
            source = '' } }
    end
    rows[#rows + 1] = { raw = "| colspan=\"3\" align=\"center\" |'''Tome Bubbles'''" }
    for _, one in ipairs(bonuses.bubbles or {}) do
        local name = T.name(one.name)
        rows[#rows + 1] = { key = name, cells = {
            bonus = '[[File:' .. (COLOURS[one.cauldron] or 'Orange') .. 'Bubble' .. one.number .. '.png|30px|link=]] ' .. name,
            effect = T.text(one.text, { ['{'] = curve(one) }), source = '' } }
    end
    rows[#rows + 1] = { raw = "| colspan=\"3\" align=\"center\" |'''Tome Epilogue'''" }
    for _, one in ipairs(bonuses.epilogue or {}) do
        local amount = figure(one.most) .. ' × x ÷ (' .. figure(one.half) .. ' + x)'
        local text = T.text(one.text, { ['{'] = '{' .. amount .. '}', ['}'] = '{1 + ' .. amount .. ' ÷ 100}' })
        rows[#rows + 1] = { key = 'epilogue ' .. (one.index + 1), cells = {
            bonus = T.text((one.text:gsub('[{}%%+]', ''))),
            effect = text .. ', where x = ' .. points(one.from, one.step, one.power), source = '' } }
    end
    return T.draw(frame, { name = 'bonuses', notes = notes, class = 'wikitable', caption = frame.args.caption,
        rows = rows, columns = { { id = 'bonus', head = 'Bonus' }, { id = 'effect', head = 'Effect' },
            { id = 'source', head = 'Source' } } })
end

-- The Tome's nametag claim resets: the interval the page is drawn in and the
-- next 12, each from the moment it starts (interval x the game's length, UTC).
function p.nametagResets(frame)
    local row = T.rows('Tome', 'nametagReset')[1]
    if row == nil then return '' end
    local current = math.floor(os.time() / row.seconds)
    local rows = {}
    for interval = current, current + 12 do
        rows[#rows + 1] = { key = interval, cells = { interval = tostring(interval),
            starts = os.date('!%Y-%m-%d', interval * row.seconds) } }
    end
    return T.draw(frame, { name = 'nametagReset', form = 'table', rows = rows,
        caption = frame.args.caption or 'Tome Nametag Claim Resets',
        columns = { { id = 'interval', head = 'Interval' }, { id = 'starts', head = 'Starts (UTC)' } } })
end

-- The Glimmerwick Candle's chance to come true at each Tome tier, the best chance first, then the
-- higher tier; an account in no tier last.
function p.wishes(frame)
    local tiers = {}
    for _, one in ipairs(T.rows('Tome', 'wishes')) do tiers[#tiers + 1] = one end
    local function share(one) return one.name and tonumber((one.name:gsub('%%', ''))) or math.huge end
    table.sort(tiers, function(a, b)
        if a.chance ~= b.chance then return a.chance > b.chance end
        return share(a) < share(b)
    end)
    local rows = {}
    for _, one in ipairs(tiers) do
        rows[#rows + 1] = { key = tostring(one.tier), cells = {
            tier = one.name and ('Top ' .. one.name) or 'No tier', chance = T.chance(one.chance) } }
    end
    return T.draw(frame, { name = 'wishes', form = 'table', rows = rows,
        caption = frame.args.caption or 'Wish Chance by Tome Tier',
        columns = { { id = 'tier', head = 'Tome Tier' }, { id = 'chance', head = 'Chance', align = 'right' } } })
end

return p
-- Module:DailyGifts: lays out the tables of Module:DailyGifts/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- {{#invoke:DailyGifts|calendar}}         each day's gift for twelve weeks from the day the page was drawn; the reader's browser ticks today and shows it and the 13 days after.
-- {{#invoke:DailyGifts|rewards}}          every open set's rewards with their chances in a gift box, a table each.
-- {{#invoke:DailyGifts|rewards|set=<n>}}  one set's rewards. Each table gives the chances once the set's hat, cape or
--                                         pickaxe, or nametags are owned.
-- {{#invoke:DailyGifts|boxes}}            how many rewards each kind of box gives.
-- {{#invoke:DailyGifts|plushies}}         every plushie, with each level's bonus and the copies it needs.
-- {{#invoke:DailyGifts|bonuses}}          each set's four bonuses and how each is applied.
-- {{#invoke:DailyGifts|misc}}             what the Misc reward gives: each item, its chance, the fewest and most.
-- {{#invoke:DailyGifts|codes}}            every code the code screen holds, with its text.
--
-- The calendar runs the game's own day and draw on the numbers the data page
-- holds: the day is floor((now - dayStart) / dayLength), the week starts on
-- weekLength * floor((day + weekShift) / weekLength) - weekShift, and a day's
-- draw is the fraction of scale * sin(frequency * day). Each row carries the
-- times its day starts and ends (data-gt-from, data-gt-to, in seconds); the
-- GameTableDates gadget ticks the row the reader's clock falls in and hides the
-- days before it and after the days shown, so the calendar turns with the game's
-- day without a purge. With no such row, or no JavaScript, every row shows and
-- none is ticked.

local T = require('Module:GameTable')

local SUBJECT = 'DailyGifts'

-- The days the calendar draws, from the day the page is drawn on, and the days
-- the reader sees of them, from today.
local WEEKS_DRAWN = 12
local DAYS_SHOWN = 14

local p = T.subject(SUBJECT, {})

local loaded = nil

-- The page's values, read once per page.
local function data()
    if not loaded then
        local values = T.values(SUBJECT, 'values')
        loaded = {
            calendar = values.calendar[1],
            setsOpen = values.setsOpen[1].value,
            sets = values.sets,
            rewards = values.rewards,
            boxes = values.boxes,
            levels = values.plushieLevels,
            codes = values.codes or T.rows(SUBJECT, 'codes'),
            plushies = T.rows(SUBJECT, 'plushies'),
        }
    end
    return loaded
end

-- The game's DayRNG: the fraction of scale * sin(frequency * day).
local function dayDraw(day)
    local c = data().calendar
    local x = c.scale * math.sin(c.frequency * day)
    return x - math.floor(x)
end

-- Math.round as the game's code calls it: halves round up.
local function rounded(x)
    return math.floor(x + 0.5)
end

-- A type drawn for a day, as Calendar_GiftBoxType and Calendar_GiftSkillType draw it, from 0.
local function drawn(day)
    local d = data()
    return math.min(math.floor(dayDraw(rounded(day)) * d.setsOpen), d.calendar.mostType)
end

-- The game's day number on the day the page is drawn.
local function today()
    local c = data().calendar
    local now = tonumber(mw.getContentLanguage():formatDate('U'))
    return math.floor((now - c.dayStart) / c.dayLength)
end

-- A set's name as the page names it: its first bonus's stat.
local function setName(set)
    local row = data().sets[set + 1]
    return row and row.bonus0.stat or tostring(set)
end

-- The calendar: each day drawn, its box and its set, dated for the gadget.
function p.calendar(frame)
    local d = data()
    local c = d.calendar
    local now = today()
    local lang = mw.getContentLanguage()
    local rows = {}
    for day = now, now + c.weekLength * WEEKS_DRAWN - 1 do
        local box = d.boxes[drawn(day) + 1]
        local starts = c.dayStart + day * c.dayLength
        rows[#rows + 1] = {
            key = tostring(day),
            line = T.dated(starts, starts + c.dayLength),
            cells = {
                date = lang:formatDate('D j M', '@' .. starts),
                today = T.today(DAYS_SHOWN),
                set = setName(drawn(day + c.skillShift)),
                rewards = box and T.amount(box.quantity) or '&mdash;',
            },
        }
    end
    return T.draw(frame, {
        name = 'calendar',
        columns = {
            { id = 'date', head = 'Day' },
            { id = 'today', head = 'Today', align = 'center' },
            { id = 'set', head = 'Set' },
            { id = 'rewards', head = 'Rewards', align = 'right' },
        },
        rows = rows,
    })
end

-- A reward's name: a plushie by its number, an item by its name, else as the game writes it.
local function rewardName(name)
    local number = tostring(name):match('^Plushie(%d+)$')
    if number then
        local plushie = data().plushies[tonumber(number) + 1]
        return plushie and T.name(plushie.name) or name
    end
    return T.name(name)
end

-- The set's reward columns, in the order of its chances.
local REWARD_FIELDS = { 'topPlushie', 'nametag', 'cape', 'hat', 'plushie3', 'plushie2', 'plushie1', 'plushie0', 'misc' }

-- A chance with an item owned; none where the game gives no figure.
local function owned(chance)
    return chance and T.chance(chance) or '&mdash;'
end

-- One set's rewards with their chances in a gift box, and with the set's hat, its cape or pickaxe, or
-- its nametag's copies owned (each owned item's share goes to another reward); captioned with the
-- set's name where asked.
local function setRewards(frame, set, caption)
    local d = data()
    local row = d.sets[set + 1]
    local rows = {}
    for _, one in ipairs(d.rewards[set + 1] or {}) do
        rows[#rows + 1] = {
            key = tostring(one.slot),
            cells = {
                reward = rewardName(row[REWARD_FIELDS[one.slot + 1]]),
                chance = T.chance(one.chance),
                hat = owned(one.chanceHatOwned),
                cape = owned(one.chanceCapeOwned),
                nametag = owned(one.chanceNametagOwned),
            },
        }
    end
    return T.draw(frame, {
        name = 'rewards' .. set,
        caption = caption and setName(set) or nil,
        columns = {
            { id = 'reward', head = 'Reward' },
            { id = 'chance', head = 'Chance', align = 'right' },
            { id = 'hat', head = row.hat .. ' owned', align = 'right' },
            { id = 'cape', head = row.cape .. ' owned', align = 'right' },
            { id = 'nametag', head = row.nametag .. ' copies owned', align = 'right' },
        },
        rows = rows,
    })
end

-- A set's rewards with their chances in a gift box (set=); without set=, every set the calendar
-- draws from, each its own table under its name.
function p.rewards(frame)
    local set = tonumber(frame.args.set)
    if set then return setRewards(frame, set, false) end
    local out = {}
    for each = 0, data().setsOpen - 1 do out[#out + 1] = setRewards(frame, each, true) end
    return table.concat(out, '\n')
end

-- How many rewards each kind of box gives.
function p.boxes(frame)
    local rows = {}
    for _, one in ipairs(data().boxes) do
        rows[#rows + 1] = { key = tostring(#rows), cells = { box = T.amount(#rows + 1), rewards = T.amount(one.quantity) } }
    end
    return T.draw(frame, {
        name = 'boxes',
        columns = { { id = 'box', head = 'Box' }, { id = 'rewards', head = 'Rewards', align = 'right' } },
        rows = rows,
    })
end

-- A plushie level's bonus: the amount for {, and its set's bonus stat for $.
local function levelText(plushie, level)
    local set = data().sets[plushie.set + 1]
    local stat = level.bonus.bonus and set and set['bonus' .. level.bonus.bonus].stat
    return T.text(level.bonus.text, {
        ['{'] = level.bonus.amount and T.amount(level.bonus.amount) or nil,
        ['$'] = stat,
    })
end

-- Every plushie, with each level's bonus and the copies it needs: its picture over its name, in one
-- cell beside all its levels.
function p.plushies(frame)
    local d = data()
    local rows = {}
    for at, plushie in ipairs(d.plushies) do
        local levels = 0
        for _ in ipairs(d.levels[at] or {}) do levels = levels + 1 end
        local named = T.drawPart({ kind = 'picture', field = 'picture_file', size = 80,
            under = { { kind = 'name', field = 'name' } } }, plushie)
        for n, level in ipairs(d.levels[at] or {}) do
            rows[#rows + 1] = {
                key = plushie.plushie .. ':' .. level.level,
                cells = {
                    plushie = n == 1 and named,
                    level = T.amount(level.level + 1),
                    copies = T.amount(level.copies),
                    bonus = levelText(plushie, level),
                },
                attrs = n == 1 and { plushie = 'rowspan="' .. levels .. '" align="center"' } or nil,
            }
        end
    end
    return T.draw(frame, {
        name = 'plushies',
        form = 'table',
        view = 'table only',
        columns = {
            { id = 'plushie', head = 'Plushie' },
            { id = 'level', head = 'Level', align = 'right' },
            { id = 'copies', head = 'Copies', align = 'right' },
            { id = 'bonus', head = 'Bonus', role = 'long' },
        },
        rows = rows,
    })
end

-- Each set's four bonuses: the stat, how its total applies, and the totals its colour steps at.
function p.bonuses(frame)
    local rows = {}
    for at, set in ipairs(data().sets) do
        for n = 0, 3 do
            local bonus = set['bonus' .. n]
            rows[#rows + 1] = {
                key = (at - 1) .. ':' .. n,
                cells = { stat = T.name(bonus.stat), kind = bonus.kind, step = T.amount(set['colourStep' .. n]) },
            }
        end
    end
    return T.draw(frame, {
        name = 'bonuses',
        columns = {
            { id = 'stat', head = 'Bonus' },
            { id = 'kind', head = 'Applied as' },
            { id = 'step', head = 'Colour step', align = 'right' },
        },
        rows = rows,
    })
end

-- What the Misc reward gives: one item at its chance, else the other, each with the fewest and most it gives.
function p.misc(frame)
    local misc = T.values(SUBJECT, 'values').misc[1]
    local rows = {}
    for _, one in ipairs({ { 'first', misc.chance }, { 'second', 1 - misc.chance } }) do
        local item = one[1]
        rows[#rows + 1] = {
            key = item,
            cells = {
                item = T.name(misc[item]),
                chance = T.chance(one[2]),
                least = T.amount(misc[item .. 'Least']),
                most = T.amount(misc[item .. 'Most']),
            },
        }
    end
    return T.draw(frame, {
        name = 'misc',
        columns = {
            { id = 'item', head = 'Gives' },
            { id = 'chance', head = 'Chance', align = 'right' },
            { id = 'least', head = 'Fewest', align = 'right' },
            { id = 'most', head = 'Most', align = 'right' },
        },
        rows = rows,
    })
end

-- Every code, with its text and the days it was accepted.
function p.codes(frame)
    local rows = {}
    for _, one in ipairs(data().codes) do
        rows[#rows + 1] = { key = one.code, cells = { code = one.code, reward = T.text(one.reward), availability = one.availability } }
    end
    return T.draw(frame, {
        name = 'codes',
        columns = {
            { id = 'code', head = 'Code' },
            { id = 'reward', head = 'Text', role = 'long' },
            { id = 'availability', head = 'Availability' },
        },
        rows = rows,
    })
end

return p

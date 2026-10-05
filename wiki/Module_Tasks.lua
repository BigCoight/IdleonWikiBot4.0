-- Draws the task board's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Tasks/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- The wiki's own facts live on Data:Tasks Notes, one TasksNote call per note,
-- read through Module:Notes:
--   TasksNote|<world>|<task>|<tier>        note= fills the tier's Notes cell
--   TasksNote|<world>|<daily task>|1       note= fills the daily task's Notes cell
--   TasksNote|<world>|Merit Shop|<n>       note= for the shop's nth purchase
-- where <world> is the Tasks page's name (Blunder Hills, Yum Yum Desert, ...).
--
-- p.task      one task's tiers: world=<0-6>, position=<0-7>, caption=
-- p.dailies   a world's daily tasks: world=<0-6>, caption=
-- p.shop      a world's merit shop: world=<0-6>, caption=
-- p.unlocks   one anvil tab's unlocks: set=<0-6>, caption=
-- p.trophies  the task trophies each unlock needs
-- p.tabs      the unlocks each anvil tab needs

local T = require('Module:GameTable')
local data = mw.loadJsonData('Module:Tasks/data.json')
local Numbers = require('Module:NumberFormater')
local Notes = require('Module:Notes')
local Autolink = require('Module:Autolink')

local NOTES_PAGE = 'Data:Tasks Notes'
local NOTE_TEMPLATE = 'TasksNote'

local p = {}

-- The Tasks page of each world, by the game's world number. Its merit picture
-- is "<name> Merit.png".
local WORLDS = {
    [0] = 'Blunder Hills', [1] = 'Yum Yum Desert', [2] = 'Frostbite Tundra',
    [3] = 'Hyperion Nebula', [4] = "Smolderin' Plateau", [5] = 'Spirited Valley',
    [6] = 'Shimmerfin Deep',
}

-- The wiki's file of each picture the merit shop draws, by the game's picture
-- id (TaskShopDesc column 10). An item's own picture is its name's.
local SHOP_FILES = {
    TaskSa1 = 'Blunder Hills Merit Shop 1', TaskSa2 = 'Blunder Hills Merit Shop 2',
    TaskSa3 = 'Desert Merit Shop 3', TaskSa4 = 'Desert Merit Shop 5',
    TaskSb1 = 'Desert Merit Shop 4', TaskSb2 = 'Desert Merit Shop 2', TaskSb3 = 'Desert Merit Shop 1',
    TaskSb4 = 'Blunder Hills Merit Shop 5', TaskSb5 = 'Blunder Hills Merit Shop 3',
    TaskSbb1 = 'Blunder Hills Merit Shop 4', TaskSbb2 = 'Desert Merit Shop 8',
    TaskSbd1 = 'Hyperion Merit Shop 2', TaskSbd2 = 'Hyperion Merit Shop 1', TaskSbd3 = 'Hyperion Merit Shop 5',
    TaskSbd4 = 'Hyperion Merit Shop 3', TaskSbd5 = 'Hyperion Merit Shop 4', TaskSbd6 = 'Hyperion Merit Shop 6',
    TaskSc1 = 'Frostbite Merit Shop 1', TaskSc2 = 'Frostbite Merit Shop 2', TaskSc3 = 'Frostbite Merit Shop 3',
    TaskSc4 = 'Frostbite Merit Shop 5', TaskSc5 = 'Frostbite Merit Shop 4', TaskSc6 = 'Frostbite Merit Shop 6',
    TaskSe1 = 'Smoulderin Merit Shop 2', TaskSe2 = 'Smoulderin Merit Shop 3', TaskSe3 = 'Smoulderin Merit Shop 5',
    TaskSe4 = 'Smoulderin Merit Shop 4', TaskSe5 = 'Smoulderin Merit Shop 7',
    TaskSz1 = 'Spirited Merit Shop 2', TaskSz2 = 'Spirited Merit Shop 3', TaskSz3 = 'Spirited Merit Shop 4',
    TaskSz4 = 'Spirited Merit Shop 5',
    Tasksy1 = 'Shimmerfin Merit Shop 1', Tasksy2 = 'Shimmerfin Merit Shop 2', Tasksy3 = 'Shimmerfin Merit Shop 3',
    Tasksy4 = 'Shimmerfin Merit Shop 4', Tasksy5 = 'Shimmerfin Merit Shop 5',
}

-- Every amount is drawn as {{Numdisplay}} draws it.
local function amount(value)
    if value == nil then return '&mdash;' end
    return Numbers.formatnumberwithtootip(string.format('%.0f', value))
end

local notes_cache
local function notes()
    if notes_cache then return notes_cache end
    local read = Notes.read(NOTES_PAGE, NOTE_TEMPLATE)
    local by = {}
    for _, one in ipairs(read.notes) do
        local key = table.concat({ one.args[1] or '', one.args[2] or '', one.args[3] or '' }, '|')
        by[key] = one.args
    end
    notes_cache = { by = by, problems = read.problems, used = {} }
    return notes_cache
end

local function note_for(world, name, row)
    local key = WORLDS[world] .. '|' .. name .. '|' .. tostring(row)
    notes().used[key] = true
    return notes().by[key]
end

local function given(note, field)
    return note and note[field] and note[field] ~= '' and note[field] or ''
end

-- Under a table: the notes page's unreadable calls, and every note naming this
-- table's world and row set that matches no row drawn.
local function problems_after(out, world, name)
    for _, problem in ipairs(notes().problems) do
        out[#out + 1] = '<span class="error">' .. NOTES_PAGE .. ', ' .. problem .. '</span>'
    end
    local prefix = WORLDS[world] .. '|' .. name .. '|'
    local stray = {}
    for key, _ in pairs(notes().by) do
        if key:sub(1, #prefix) == prefix and not notes().used[key] then stray[#stray + 1] = key end
    end
    table.sort(stray)
    for _, key in ipairs(stray) do
        out[#out + 1] = '<span class="error">' .. NOTES_PAGE .. ': ' .. NOTE_TEMPLATE .. ' ' ..
            mw.text.nowiki(key) .. ' matches no row</span>'
    end
end

local function world_of(frame)
    local world = tonumber(frame.args.world or '')
    for _, one in ipairs(data.worlds) do
        if one.world == world then return one end
    end
    return nil
end

-- A task table's caption: an anchor other tables link to (#Task name).
local function anchored(caption)
    return '<span id="' .. caption .. '">' .. caption .. '</span>'
end

-- The game's text as drawn: `{` is the amount, `}` the tier's word. Words the
-- wiki links (Data:Autolink) are linked in the game's sentence before the
-- amount goes in.
local function filled(text, value, word)
    text = Autolink.text({ args = { text } })
    text = text:gsub('{', function() return amount(value) end)
    text = text:gsub('}', function() return word or 'X' end)
    return (text:gsub('%s+', ' '))
end

local function rewards(world, points, merits)
    local cell = '[[File:Unlockpoint.png|20px|link=]] ' .. amount(points)
    if merits then
        cell = cell .. '<br>[[File:' .. WORLDS[world] .. ' Merit.png|20px|link=]] ' .. amount(merits)
    end
    return cell
end

function p.task(frame)
    local world = world_of(frame)
    local position = tonumber(frame.args.position or '')
    local task
    for _, one in ipairs(world and world.tasks or {}) do
        if one.position == position then task = one end
    end
    if not task then
        return '<span class="error">Tasks has no task at position ' .. mw.text.nowiki(frame.args.position or '') ..
            ' in world ' .. mw.text.nowiki(frame.args.world or '') .. '</span>'
    end
    local caption = (frame.args.caption and frame.args.caption ~= '') and frame.args.caption or task.name
    local rows = {}
    for _, tier in ipairs(task.tiers) do
        local note = note_for(world.world, task.name, tier.tier)
        rows[#rows + 1] = { key = tier.tier, cells = {
            tier = tostring(tier.tier), text = filled(task.text, tier.threshold, tier.word),
            rewards = rewards(world.world, tier.points, tier.merits), note = given(note, 'note') } }
    end
    -- No column names a tier: its number is a field like the rest.
    local out = { T.draw(frame, { name = task.name, title = false, class = 'wikitable sortable mw-collapsible',
        style = 'width:100%', caption = anchored(caption), rows = rows, columns = {
            { id = 'tier', head = 'style="width:10%;"|#', align = 'center' },
            { id = 'text', head = 'style="width:40%;"|Description', align = 'center' },
            { id = 'rewards', head = 'style="width:10%;"|Rewards', align = 'center' },
            { id = 'note', head = 'style="width:40%;"|Notes', align = 'center' } } }) }
    problems_after(out, world.world, task.name)
    return frame:preprocess(table.concat(out, '\n'))
end

function p.dailies(frame)
    local world = world_of(frame)
    if not world then return '<span class="error">Tasks needs world=0 to 6</span>' end
    local caption = (frame.args.caption and frame.args.caption ~= '') and frame.args.caption or 'Daily Tasks'
    local rows = {}
    for _, daily in ipairs(world.dailies) do
        local note = note_for(world.world, daily.name, 1)
        rows[#rows + 1] = { key = daily.name, cells = {
            name = daily.name, text = filled(daily.text, daily.threshold),
            rewards = rewards(world.world, daily.points), note = given(note, 'note') } }
    end
    local out = { T.draw(frame, { name = 'dailies', title = 'name', class = 'wikitable sortable mw-collapsible',
        style = 'width:100%', caption = anchored(caption), rows = rows, columns = {
            { id = 'name', head = 'style="width:10%;"|Name', align = 'center' },
            { id = 'text', head = 'style="width:40%;"|Description', align = 'center' },
            { id = 'rewards', head = 'style="width:10%;"|Rewards', align = 'center' },
            { id = 'note', head = 'style="width:40%;"|Notes', align = 'center' } } }) }
    for _, daily in ipairs(world.dailies) do problems_after(out, world.world, daily.name) end
    return frame:preprocess(table.concat(out, '\n'))
end

-- A purchase's text: `{` is the bonus per purchase, `}` the word for the
-- purchase being made (Shoes, then Pants, ...), all of them listed. Words the
-- wiki links (Data:Autolink) are linked.
local function purchase_text(one)
    local per = (string.format('%.10g', one.bonusPerPurchase))
    local text = one.text:gsub('}', function() return table.concat(one.fills or {}, ' / ') end)
    -- Module:PerLevel's fill: the row's level box (purchases made) computes it.
    text = text:gsub('{', function()
        return require('Module:PerLevel').text({ kind = 'add', per = one.bonusPerPurchase })
    end)
    text = text:gsub('%s+', ' ')
    return Autolink.text({ args = { text } })
end

function p.shop(frame)
    local world = world_of(frame)
    if not world then return '<span class="error">Tasks needs world=0 to 6</span>' end
    local caption = (frame.args.caption and frame.args.caption ~= '') and frame.args.caption or 'Merit Shop'
    local rows = {}
    for _, one in ipairs(world.shop) do
        local note = note_for(world.world, 'Merit Shop', one.position + 1)
        -- The shop draws the reward's picture: an item's own, or the game's
        -- picture of the reward's id, under the wiki's name for it.
        local image = one.rewardName or (one.reward and SHOP_FILES[one.reward]) or ''
        -- The game draws the task a purchase needs in place of the text's
        -- second line, in its own font; here it is its own small line.
        local needs = ''
        if one.requiredTask then
            needs = "<br><small>''Requires [[#" .. one.requiredTask .. '|' .. one.requiredTask .. ']] tier ' ..
                amount(one.requiredTier) .. ", one more for each purchase''</small>"
        end
        rows[#rows + 1] = { key = one.position + 1, maxLevel = one.maxPurchases, cells = {
            image = image ~= '' and ('[[File:' .. image .. '.png|50px|link=]]') or '',
            text = purchase_text(one) .. needs,
            cost = '[[File:' .. WORLDS[world.world] .. ' Merit.png|20px|link=]] ' .. amount(one.cost),
            tiers = amount(one.maxPurchases), note = given(note, 'note') } }
    end
    -- No column names a purchase: its picture and text say what it is.
    local out = { T.draw(frame, { name = 'Merit Shop', title = false, class = 'wikitable sortable mw-collapsible',
        caption = anchored(caption), rows = rows, columns = {
            { id = 'image', head = 'style="width:15%"|Img', align = 'center' },
            { id = 'text', head = 'Description', align = 'center' }, { id = 'cost', head = 'Cost', align = 'center' },
            { id = 'tiers', head = 'Tiers', align = 'center' }, { id = 'note', head = 'Notes' } } }) }
    problems_after(out, world.world, 'Merit Shop')
    return frame:preprocess(table.concat(out, '\n'))
end

function p.unlocks(frame)
    local set = tonumber(frame.args.set or '')
    local chosen
    for _, one in ipairs(data.unlocks) do
        if one.world == set then chosen = one end
    end
    if not chosen then return '<span class="error">Tasks needs set=0 to 6</span>' end
    local rows = {}
    for _, tier in ipairs(chosen.tiers) do
        local cells = {}
        for _, opened in ipairs(tier.opens) do
            if opened.gems then
                cells[#cells + 1] = '[[File:Gem.png|50px|link=]] ' .. amount(opened.gems)
            else
                cells[#cells + 1] = '[[File:' .. opened.item .. '.png|50px|link=]] [[' .. opened.item .. ']]'
            end
        end
        rows[#rows + 1] = { key = tier.tier, cells = { number = tostring(tier.tier), first = cells[1] or '',
            second = cells[2] or '' } }
    end
    local caption = frame.args.caption
    return T.draw(frame, { name = 'unlocks', class = 'wikitable sortable mw-collapsible',
        caption = (caption and caption ~= '') and anchored(caption) or nil, rows = rows, columns = {
            { id = 'number', head = 'style="width:15%"|Number', align = 'center' },
            { id = 'first', head = 'Unlock 1' }, { id = 'second', head = 'Unlock 2' } } })
end

function p.trophies(frame)
    local rows, previous = {}, 0
    for _, row in ipairs(data.trophies) do
        rows[#rows + 1] = { key = row.unlock, cells = { unlock = row.unlock, trophies = amount(row.trophies),
            step = amount(row.trophies - previous) } }
        previous = row.trophies
    end
    return T.draw(frame, { name = 'trophies', rows = rows, columns = {
        { id = 'unlock', head = 'Unlock' }, { id = 'trophies', head = 'Task Trophies Required' },
        { id = 'step', head = 'From Previous' } } })
end

function p.tabs(frame)
    local rows = {}
    for _, row in ipairs(data.tabs) do
        rows[#rows + 1] = { key = row.tab, cells = { tab = row.tab, unlocks = amount(row.unlocks) } }
    end
    return T.draw(frame, { name = 'tabs', rows = rows, columns = {
        { id = 'tab', head = 'Tab' }, { id = 'unlocks', head = 'Unlocks Required' } } })
end

return p

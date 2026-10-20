-- Draws the Rift's mastery tables from the data IdleonWikiBot publishes.
--
-- The data lives in the tables of Module:SkillMastery/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- The wiki's own facts (a remark, a link in a bonus, a skill the game's list
-- does not hold) live on Data:Skill Mastery Notes, one TableNote call
-- per note, read through Module:Notes.
--
-- p.draw  one table, chosen by the first argument:
--           a skill's name (Mining, Chopping, Spelunking, ...)  its seven lines
--           Construct                                          Construct Mastery
--           Sneak                                              Sneak Mastery
--           all                                                every skill, as The Rift shows them
--         caption=   replaces the table's caption
--         collapsed= anything non-empty starts the table collapsed

local T = require('Module:GameTable')
local Numbers = require('Module:NumberFormater')
local Notes = require('Module:Notes')

local NOTES_PAGE = 'Data:Skill Mastery Notes'
local NOTE_TEMPLATE = 'TableNote'

local p = T.subject('SkillMastery', {})

-- Words kept in capitals when the game's capitals are drawn in sentence case.
local CAPITALS = { EXP = true, LV = true, DMG = true, AFK = true, XP = true }

-- Where a skill's page is, where it is not "<Name>". A skill's icon is its row's
-- `icon`, the wiki file of the game's sprite; "<Name> Skill Icon.png" where the wiki
-- holds none yet.
local PAGE = { Chopping = 'Choppin' }

local ROMAN = { 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X' }

-- Every level is an amount: drawn as {{Numdisplay}} draws it.
local function amount(value)
    return Numbers.formatnumberwithtootip(string.format('%.0f', value))
end

local skill_names = {}
local skill_icons = {}
for _, skill in ipairs(T.rows('SkillMastery', 'skills')) do
    skill_names[skill.name:upper()] = skill.name
    skill_icons[skill.name] = (skill.icon and skill.icon ~= '') and skill.icon or nil
end

-- The game's capitals in sentence case: the first word's first letter capital,
-- the rest lower, except the words in CAPITALS and the skills' names. A letter
-- joined to a number (the x of 1.50x) does not start a word. Text that is not
-- all capitals is the game's own mixed case and is left as it is.
local function sentence(text)
    if text:find('%l') then return text end
    local out = text:lower():gsub('%f[%w](%a+)', function(word)
        local upper = word:upper()
        if CAPITALS[upper] then return upper end
        if skill_names[upper] then return skill_names[upper] end
        return word
    end)
    local at = out:find('%f[%w]%a')
    if not at then return out end
    return out:sub(1, at - 1) .. out:sub(at, at):upper() .. out:sub(at + 1)
end

-- The notes, by list and key: notes[list][key] = the call's arguments.
local notes_cache
local function notes()
    if notes_cache then return notes_cache end
    local read = Notes.read(NOTES_PAGE, NOTE_TEMPLATE)
    local by = {}
    for _, one in ipairs(read.notes) do
        local list = (one.args[1] or ''):lower()
        local key = one.args[2] or ''
        by[list] = by[list] or {}
        by[list][key] = one.args
    end
    notes_cache = { by = by, problems = read.problems }
    return notes_cache
end

local function note_for(list, key)
    local by = notes().by[list:lower()]
    return by and by[tostring(key)] or nil
end

-- A line's bonus as drawn: the note's display if it has one, the game's text
-- otherwise, and the note's remark after it.
local function bonus_text(list, key, game_text)
    local note = note_for(list, key)
    local text = (note and note.display and note.display ~= '') and note.display or sentence(game_text)
    if note and note.note and note.note ~= '' then text = text .. ' ' .. note.note end
    return text
end

-- A table's class: folding, and folded when the article asks.
local function folding(collapsed)
    local class = 'mw-collapsible wikitable'
    if collapsed and collapsed ~= '' then class = class .. ' mw-collapsed' end
    return class
end

local find_skill, kept_lines

-- The keys a list's notes may use: its lines' levels, or its ranks for Sneak.
-- A skill the game's list does not hold accepts any level carrying a display.
local function valid_keys(list)
    local lower, keys = list:lower(), {}
    if lower == 'sneak' then
        for _, rank in ipairs(T.rows('SkillMastery', 'sneak')) do keys[tostring(rank.rank)] = true end
    elseif lower == 'construct' then
        for _, line in ipairs(T.rows('SkillMastery', 'construct')) do keys[tostring(line.level)] = true end
    else
        local skill = find_skill(list)
        if skill then
            for _, line in ipairs(skill.lines) do keys[tostring(line.level)] = true end
        else
            for key, args in pairs(notes().by[lower] or {}) do
                if tonumber(key) and args.display and args.display ~= '' then keys[key] = true end
            end
        end
    end
    return keys
end

-- Under a table: the notes page's unreadable calls, and every note on one of
-- the table's lists whose key matches no line.
local function problems_after(out, lists)
    for _, problem in ipairs(notes().problems) do
        out[#out + 1] = '<span class="error">' .. NOTES_PAGE .. ', ' .. problem .. '</span>'
    end
    for _, list in ipairs(lists) do
        local keys, stray = valid_keys(list), {}
        for key, _ in pairs(notes().by[list:lower()] or {}) do
            if not keys[key] then stray[#stray + 1] = key end
        end
        table.sort(stray)
        for _, key in ipairs(stray) do
            out[#out + 1] = '<span class="error">' .. NOTES_PAGE .. ': ' .. NOTE_TEMPLATE .. ' ' ..
                mw.text.nowiki(list) .. ' ' .. mw.text.nowiki(key) .. ' matches no line</span>'
        end
    end
end

-- The editors' lines for a skill the game's list does not hold, in level order.
function kept_lines(list)
    local by = notes().by[list:lower()]
    if not by then return nil end
    local lines = {}
    for key, args in pairs(by) do
        local level = tonumber(key)
        if level and args.display then lines[#lines + 1] = { level = level, bonus = args.display } end
    end
    table.sort(lines, function(a, b) return a.level < b.level end)
    return #lines > 0 and lines or nil
end

-- Said under a skill the editors keep, which the game's Rift screen does not list.
local function kept_label(name)
    local skill = name:gsub('^%l', string.upper)
    return "''Kept by the wiki's editors: the game's Rift screen does not list " ..
        skill .. " (build " .. mw.loadJsonData('Module:SkillMastery/data.json')._generated.from .. ").''"
end

function find_skill(name)
    for _, skill in ipairs(T.rows('SkillMastery', 'skills')) do
        if skill.name:lower() == name:lower() or (PAGE[skill.name] or ''):lower() == name:lower() then
            return skill
        end
    end
    return nil
end

local function level_table(frame, list, lines, caption, collapsed, drawn)
    local rows = {}
    for _, line in ipairs(lines) do
        rows[#rows + 1] = { key = line.level, cells = { level = amount(line.level), bonus = drawn(line) } }
    end
    local out = { T.draw(frame, { name = list, class = folding(collapsed), caption = caption, rows = rows, columns = {
        { id = 'level', head = 'Total Level Req' }, { id = 'bonus', head = 'Bonus' } } }) }
    problems_after(out, { list })
    return table.concat(out, '\n')
end

local function skill_table(frame, name, caption, collapsed)
    local skill = find_skill(name)
    if skill then
        return level_table(frame, skill.name, skill.lines, caption, collapsed, function(line)
            return bonus_text(skill.name, line.level, line.bonus)
        end)
    end
    local kept = kept_lines(name)
    if kept then
        return level_table(frame, name, kept, caption, collapsed, function(line)
            local note = note_for(name, line.level)
            local text = line.bonus
            if note.note and note.note ~= '' then text = text .. ' ' .. note.note end
            return text
        end) .. '\n' .. kept_label(name)
    end
    return "''The game's Rift screen lists no Skill Mastery for " .. mw.text.nowiki(name) ..
        ' (build ' .. mw.loadJsonData('Module:SkillMastery/data.json')._generated.from .. ").''"
end

local function construct_table(frame, caption, collapsed)
    return level_table(frame, 'Construct', T.rows('SkillMastery', 'construct'), caption, collapsed, function(line)
        return bonus_text('Construct', line.level, line.bonus)
    end)
end

-- The game writes a Sneak Mastery line as "<skill bonus> { <account bonus>".
-- It writes the multiplier in one account bonus as `#` (1.10# DMG MULTI); the
-- table draws `x`.
local function sneak_table(frame, caption, collapsed)
    local rows = {}
    for _, rank in ipairs(T.rows('SkillMastery', 'sneak')) do
        local left, right = rank.text:match('^(.-)%s*{%s*(.*)$')
        if not left then left, right = rank.text, '' end
        right = sentence(right):gsub('(%d)#', '%1x')
        local note = note_for('Sneak', rank.rank)
        if note and note.skill and note.skill ~= '' then left = note.skill end
        if note and note.display and note.display ~= '' then right = note.display end
        if note and note.note and note.note ~= '' then right = right .. ' ' .. note.note end
        rows[#rows + 1] = { key = rank.rank, cells = { rank = ROMAN[rank.rank] or tostring(rank.rank),
            skill = left, account = right } }
    end
    local out = { T.draw(frame, { name = 'Sneak', title = 'rank', class = folding(collapsed), caption = caption,
        rows = rows, columns = { { id = 'rank', head = 'Rank' }, { id = 'skill', head = 'Sneaking Skill Bonus' },
            { id = 'account', head = 'Account Bonus' } } }) }
    problems_after(out, { 'Sneak' })
    return table.concat(out, '\n')
end

local function icon(name, size)
    local file = skill_icons[name] or (name .. ' Skill Icon.png')
    return '[[File:' .. file .. '|link=' .. (PAGE[name] or name) .. (size or '') .. ']]'
end

local function bullets(list, lines, kept)
    local out = {}
    for _, line in ipairs(lines) do
        local text
        if kept then
            local note = note_for(list, line.level)
            text = line.bonus .. ((note.note and note.note ~= '') and (' ' .. note.note) or '')
        else
            text = bonus_text(list, line.level, line.bonus)
        end
        out[#out + 1] = "*'''Lv " .. amount(line.level) .. ":''' " .. text
    end
    return table.concat(out, '\n')
end

-- Every skill three to a row, the skills the editors keep after the game's,
-- and Construct Mastery beneath.
local function overview(frame, caption, collapsed)
    local rows = {}
    for _, skill in ipairs(T.rows('SkillMastery', 'skills')) do
        -- A list opens its own line in its cell, or it is not read as a list.
        rows[#rows + 1] = { key = skill.name, cells = { skill = icon(skill.name), bonus = '\n' .. bullets(skill.name, skill.lines) } }
    end
    local extra = {}
    for list, _ in pairs(notes().by) do
        if list ~= 'construct' and list ~= 'sneak' and not find_skill(list) and kept_lines(list) then
            extra[#extra + 1] = list
        end
    end
    table.sort(extra)
    for _, list in ipairs(extra) do
        local name = list:gsub('^%l', string.upper)
        rows[#rows + 1] = { key = list, cells = { skill = icon(name),
            bonus = '\n' .. bullets(list, kept_lines(list), true) .. '\n\n' .. kept_label(name) } }
    end
    rows[#rows + 1] = { raw = "!colspan='6'|Construct Mastery" }
    rows[#rows + 1] = { raw = "|[[File:Rift Bonus 8.png|link=The Rift#Rift Bonuses|38px]]\n|colspan='5'|\n" ..
        bullets('Construct', T.rows('SkillMastery', 'construct')) }
    -- Three skills to a row, each its picture and its list: a table.
    local out = { T.draw(frame, { name = 'all', form = 'table', perRow = 3, class = folding(collapsed),
        caption = caption, rows = rows, columns = { { id = 'skill', head = 'Skill' },
            { id = 'bonus', head = "Bonus For Account's Skill Lv" } } }) }
    local lists = { 'Construct' }
    for _, skill in ipairs(T.rows('SkillMastery', 'skills')) do lists[#lists + 1] = skill.name end
    for _, list in ipairs(extra) do lists[#lists + 1] = list end
    problems_after(out, lists)
    return table.concat(out, '\n')
end

function p.draw(frame)
    local args = frame.args
    local which = mw.text.trim(args[1] or '')
    local caption = args.caption
    local collapsed = args.collapsed
    local lower = which:lower()
    local out
    if lower == 'construct' then
        out = construct_table(frame, (caption and caption ~= '') and caption or 'List of Bonuses', collapsed)
    elseif lower == 'sneak' then
        out = sneak_table(frame, (caption and caption ~= '') and caption or 'Bonus Per Mastery', collapsed)
    elseif lower == 'all' then
        out = overview(frame, (caption and caption ~= '') and caption or 'List of Bonuses', collapsed)
    elseif which ~= '' then
        out = skill_table(frame, which, (caption and caption ~= '') and caption or 'List of Bonuses', collapsed)
    else
        return '<span class="error">SkillMastery needs a skill, Construct, Sneak or all</span>'
    end
    return frame:preprocess(out)
end

return p
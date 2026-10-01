-- Reads the dialogue IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:NPCDialogue/data.json and is written by the bot
-- from the game's own files. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one DialogueStore per line. Data:NPCDialogue calls this,
--           and that is what fills the NPCDialogue table.
-- p.count   how many lines the data holds, for a page that wants to say.
-- p.rows    one NPC's lines as table rows, for Template:NPCDialogueTable: the
--           heading row, then a row per line in the game's order. The page's
--           own conditionN= (the Nth line of the table, from 1) adds a
--           Conditions column: when the line is said, which the game's files
--           do not state.
--
-- 1,550 lines is the largest of these pages. If a run of Data:NPCDialogue hits
-- the wiki's template limits, split it here: give p.store an optional world or
-- first-letter argument and call it once per group from separate data pages.

local data = mw.loadJsonData('Module:NPCDialogue/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, one in ipairs(data.lines) do
        out[#out + 1] = table.concat({
            '{{DialogueStore',
            '|npc=', value(one.npc),
            '|npcKey=', value(one.npcKey),
            '|position=', value(one.position),
            '|text=', value(one.text),
            '|quest=', value(one.quest),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.count()
    return #data.lines
end

--- The key a line is filed under: the NPC's name without apostrophes, as the
--- template's own Cargo lookup strips them.
local function key(name)
    return (tostring(name or ''):gsub('&#0?39;', ''):gsub("'", ''))
end

function p.rows(frame)
    local wanted = key(frame.args.npc)
    local page = frame:getParent() and frame:getParent().args or {}
    local lines = {}
    for _, one in ipairs(data.lines) do
        if key(one.npcKey) == wanted and value(one.text) ~= '' then lines[#lines + 1] = one end
    end
    table.sort(lines, function(a, b) return a.position < b.position end)
    local conditions = false
    for at = 1, #lines do
        if (page['condition' .. at] or '') ~= '' then conditions = true end
    end
    local out = { '<tr><th>Dialogue Text</th><th>Quest</th>' ..
        (conditions and '<th>Conditions</th>' or '') .. '</tr>' }
    for at, one in ipairs(lines) do
        out[#out + 1] = '<tr><td>' .. value(one.text) .. '</td><td>' .. value(one.quest) .. '</td>' ..
            (conditions and ('<td>' .. (page['condition' .. at] or '') .. '</td>') or '') .. '</tr>'
    end
    return frame:preprocess(table.concat(out, '\n'))
end

return p
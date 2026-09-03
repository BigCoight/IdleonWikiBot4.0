-- Reads the dialogue IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:NPCDialogue/data.json and is written by the bot
-- from the game's own files. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one {{DialogueStore}} per line. Data:NPCDialogue calls this,
--           and that is what fills the NPCDialogue table.
-- p.count   how many lines the data holds, for a page that wants to say.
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

return p

-- Reads the quest data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:Quest/data.json and is written by the bot from the
-- game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one QuestStore per quest. Data:Quests calls this, and
--           that is what fills the QuestData table.
-- p.count   how many quests the data holds, for a page that wants to say.

local data = mw.loadJsonData('Module:Quest/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    -- `expandTemplate` passes each value as it is: a reward's `{{ItemDisplay}}`
    -- is stored as wikitext and expanded when the quest table draws it, not
    -- here for every quest at once.
    local out = {}
    for _, one in ipairs(data.quests) do
        out[#out + 1] = frame:expandTemplate {
            title = 'QuestStore',
            args = {
                npc = value(one.npc),
                npcKey = value(one.npcKey),
                name = value(one.name),
                nameKey = value(one.nameKey),
                internal = value(one.internalName),
                number = value(one.order),
                text = value(one.text),
                difficulty = value(one.difficulty),
                requirements = value(one.requirements),
                consumed = value(one.consumed),
                rewards = value(one.rewards),
                accountWide = value(one.accountWide),
                reclaimable = value(one.reclaimable),
            },
        }
    end
    return table.concat(out, '\n')
end

function p.count()
    return #data.quests
end

return p

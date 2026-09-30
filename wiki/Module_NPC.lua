-- Reads the NPC data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:NPC/data.json and is written by the bot from the
-- game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one NPCStore per NPC. Data:NPCs calls this, and that is
--           what fills the NPCData table.
-- p.count   how many NPCs the data holds, for a page that wants to say.
-- p.card    the cards an NPC hands over at the first meeting, for
--           Template:NPCInfobox/Box; empty for every other NPC.

local data = mw.loadJsonData('Module:NPC/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, one in ipairs(data.npcs) do
        out[#out + 1] = table.concat({
            '{{NPCStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|internal=', value(one.internalName),
            '|world=', value(one.world),
            '|location=', value(one.location),
            '|kind=', value(one.kind),
            '|questCount=', value(one.questCount),
            '|dialogueLines=', value(one.dialogueLines),
            '|birthWeight=', value(one.birthWeight),
            '|starSign=', value(one.starSign),
            '|mothersMaidenName=', value(one.mothersMaidenName),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.count()
    return #data.npcs
end

local CONDITIONS = {
    first_meeting = 'At the first meeting, standing on the first platform',
}

function p.card(frame)
    local name = mw.text.trim(frame.args[1] or '')
    for _, one in ipairs(data.npcs) do
        if one.name == name and one.cardGrant then
            local grant = one.cardGrant
            return frame:preprocess(string.format('{{ItemDisplay|%s}} ×%d<br><small>%s</small>',
                grant.card, grant.quantity, CONDITIONS[grant.condition] or grant.condition))
        end
    end
    return ''
end

return p

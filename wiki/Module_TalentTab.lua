-- Stores the TalentTabs Cargo table from Module:TalentTab/data.json.
--
-- The data page is written by IdleonWikiBot from the game's files and must not
-- be edited. This module is presentation and glue, and is safe to edit.
--
--   p.store  one {{TalentTabStore}} per tab slot: 28 class tabs of 15 and 5
--            special tabs of 13, 485 in all. Called by Data:Talent tabs.
--   p.slots  how many slots the data holds.
--
-- The talents themselves are Module:Talent and Data:Talents. A talent appears
-- on up to four tabs, which is why the two are separate.

local data = mw.loadJsonData('Module:TalentTab/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    if one == true then return '1' end
    if one == false then return '0' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, s in ipairs(data.tabs) do
        out[#out + 1] = table.concat({
            '{{TalentTabStore',
            '|tab=', value(s.tab),
            '|tabName=', value(s.tabName),
            '|special=', value(s.special),
            '|position=', value(s.position),
            '|talentId=', value(s.talentId),
            '|talentName=', value(s.talentName),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.slots()
    return #data.tabs
end

return p

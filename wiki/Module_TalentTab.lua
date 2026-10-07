-- The data lives in the tables of Module:TalentTab/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- Stores the TalentTabs Cargo table from Module:TalentTab/data.json.
--
-- The data page is written by IdleonWikiBot from the game's files and must not
-- be edited. This module is presentation and glue, and is safe to edit.
--
--   p.store  one TalentTabStore per tab slot: 28 class tabs of 15 and 5
--            special tabs of 13, 485 in all. Called by Data:Talent tabs.
--   p.slots  how many slots the data holds.
--
-- The talents themselves are Module:Talent and Data:Talents. A talent appears
-- on up to four tabs, which is why the two are separate.

local T = require('Module:GameTable')
local p = T.subject('TalentTab', {})

local function value(one)
    if one == nil then return '' end
    if one == true then return '1' end
    if one == false then return '0' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, s in ipairs(T.rows('TalentTab', 'tabs')) do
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
    return #T.rows('TalentTab', 'tabs')
end

return p

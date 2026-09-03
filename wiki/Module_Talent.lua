-- Stores the Talents Cargo table from Module:Talent/data.json.
--
-- The data page is written by IdleonWikiBot from the game's files and must not
-- be edited. This module is presentation and glue, and is safe to edit.
--
--   p.store    one {{TalentStore}} per talent. Called by Data:Talents.
--   p.talents  how many talents the data holds.
--
-- Tab membership is Module:TalentTab and Data:Talent tabs.

local data = mw.loadJsonData('Module:Talent/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    if one == true then return '1' end
    if one == false then return '0' end
    return tostring(one)
end

-- The game marks a talent's two value slots with `{` and `}`; Template:Talent
-- and the script behind it expect `(Table 1)` and `(Table 2)`. Translated here
-- rather than in the data, which holds what the game holds.
local function slots(text)
    if text == nil then return '' end
    local out = tostring(text):gsub('{', '(Table 1)'):gsub('}', '(Table 2)')
    return out
end

function p.store(frame)
    local out = {}
    for _, t in ipairs(data.talents) do
        out[#out + 1] = table.concat({
            '{{TalentStore',
            '|id=', value(t.id),
            '|name=', value(t.name),
            '|nameKey=', value(t.nameKey),
            '|description=', slots(t.description),
            '|bonus=', slots(t.bonus),
            '|form1=', value(t.form1),
            '|x1=', value(t.x1),
            '|x2=', value(t.x2),
            '|form2=', value(t.form2),
            '|y1=', value(t.y1),
            '|y2=', value(t.y2),
            '|cooldown=', value(t.cooldown),
            '|actionTime=', value(t.actionTime),
            '|manaCost=', value(t.manaCost),
            '|enhancement=', slots(t.enhancement),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.talents()
    return #data.talents
end

return p

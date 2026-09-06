-- Reads the companion data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:Companion/data.json and is written by the
-- bot from the game's own files. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one {{CompanionStore}} per companion. Data:Companions calls
--           this, and that is what fills the Cargo table.
-- p.count   how many companions the data holds, for a page that wants to say.

local data = mw.loadJsonData('Module:Companion/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, c in ipairs(data.companions) do
        local ch = c.chances or {}
        out[#out + 1] = table.concat({
            '{{CompanionStore',
            '|name=', value(c.name),
            '|nameKey=', value(c.nameKey),
            '|internal=', value(c.internalName),
            '|order=', value(c.order),
            '|effect=', value(c.effect),
            '|bonus=', value(c.bonus),
            '|effectUpgraded=', value(c.effectUpgraded),
            '|bonusUpgraded=', value(c.bonusUpgraded),
            '|recycle=', value(c.recycleCrystals),
            '|power=', value(c.tournamentPower),
            '|powerPlus=', value(c.tournamentPowerPlus),
            '|upgradeCost=', value(c.upgradeCost),
            '|group=', value(c.group),
            '|band=', value(c.band),
            '|chance1=', value(ch[1]),
            '|chance2=', value(ch[2]),
            '|chance3=', value(ch[3]),
            '|chance4=', value(ch[4]),
            '|chance5=', value(ch[5]),
            '|bundle=', value(c.bundle),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.count()
    -- `#data.companions` is 0, not the count. mw.loadJsonData hands back a
    -- read-only proxy whose length operator is not implemented; `ipairs`
    -- walks it correctly, so counting by walking is the one that works.
    local found = 0
    for _ in ipairs(data.companions) do found = found + 1 end
    return found
end

return p

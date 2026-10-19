-- Reads the companion data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives in the tables of Module:Companion/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- p.store   emits one CompanionStore per companion. Data:Companions calls
--           this, and that is what fills the Cargo table.
-- p.count   how many companions the data holds, for a page that wants to say.

local T = require('Module:GameTable')
local p = T.subject('Companion', {})

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

-- The upgraded copy's effect as stored: where the game's text for it is the
-- companion's own, it says so, so the row shows both and the table's own test (an
-- upgraded effect equal to the effect is hidden) does not hide it.
local function upgradedEffect(c)
    if c.effectUpgraded ~= nil and c.effectUpgraded == c.effect then
        return c.effectUpgraded .. ' (no change in bonus)'
    end
    return c.effectUpgraded
end

function p.store(frame)
    local out = {}
    for _, c in ipairs(T.rows('Companion', 'companions')) do
        local ch = c.chances or {}
        out[#out + 1] = table.concat({
            '{{CompanionStore',
            '|name=', value(c.name),
            '|nameKey=', value(c.nameKey),
            '|internal=', value(c.internalName),
            '|order=', value(c.order),
            '|effect=', value(c.effect),
            '|bonus=', value(c.bonus),
            '|effectUpgraded=', value(upgradedEffect(c)),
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
    return #T.rows('Companion', 'companions')
end

return p

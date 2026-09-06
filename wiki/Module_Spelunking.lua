-- Reads the spelunking data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:Spelunking/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one {{SpelunkingStore}} per rock and one
--           {{SpelunkingTunnelStore}} per tunnel. Data:Spelunking calls this,
--           and that is what fills the two Cargo tables. A rock is one thing
--           and a tunnel is another, so each has its own table.
-- p.count   how many rocks the data holds.
-- p.bosses  how many of them are a tunnel's lore boss.
-- p.tunnels how many tunnels the game has named.
-- p.upgrades how many upgrades the shop sells.

local data = mw.loadJsonData('Module:Spelunking/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, one in ipairs(data.rocks) do
        out[#out + 1] = table.concat({
            '{{SpelunkingStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|tunnel=', value(one.tunnel),
            '|order=', value(one.order),
            '|pow=', value(one.powRequirement),
            '|powMulti=', value(one.powMulti),
            '|infinite=', value(one.infinitePowScaling),
            '|health=', value(one.health),
            '|amber=', value(one.amberMultiplier),
            '|depth=', value(one.minimumDepth),
            '|boss=', value(one.isBoss),
            '}}',
        })
    end
    for _, one in ipairs(data.upgrades) do
        out[#out + 1] = table.concat({
            '{{SpelunkingShopStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|order=', value(one.order),
            '|column=', value(one.column),
            '|description=', value(one.description),
            '|totalBonus=', value(one.totalBonus),
            '|bonusPerLevel=', value(one.bonusPerLevel),
            '|costBase=', value(one.costBase),
            '|costIncrement=', value(one.costIncrement),
            '|maxLevel=', value(one.maxLevel),
            '|requiredUpgrades=', value(one.requiredUpgrades),
            '}}',
        })
    end
    for _, one in ipairs(data.tunnels) do
        out[#out + 1] = table.concat({
            '{{SpelunkingTunnelStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|position=', value(one.position),
            '|bossDepth=', value(one.bossDepth),
            '|lore=', value(one.loreBonus),
            '|rocks=', value(one.rocks),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- `#data.rocks` is 0 here, not 115. mw.loadJsonData hands back a read-only
-- proxy table, and the length operator is not implemented on it -- `ipairs`
-- walks it correctly, so the two disagree and only the count is wrong. Counted
-- by walking for that reason.
function p.count()
    local found = 0
    for _ in ipairs(data.rocks) do found = found + 1 end
    return found
end

function p.bosses()
    local found = 0
    for _, one in ipairs(data.rocks) do
        if one.isBoss == 1 then found = found + 1 end
    end
    return found
end

function p.upgrades()
    local found = 0
    for _ in ipairs(data.upgrades) do found = found + 1 end
    return found
end

function p.tunnels()
    local found = 0
    for _ in ipairs(data.tunnels) do found = found + 1 end
    return found
end

return p

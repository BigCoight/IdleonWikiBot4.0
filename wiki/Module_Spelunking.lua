-- Reads the spelunking data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:Spelunking/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one {{SpelunkingStore}} per rock. Data:Spelunking calls this,
--           and that is what fills the Cargo table.
-- p.count   how many rocks the data holds.
-- p.bosses  how many of them are a tunnel's lore boss.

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
            '|tunnelName=', value(one.tunnelName),
            '|order=', value(one.order),
            '|pow=', value(one.powRequirement),
            '|powMulti=', value(one.powMulti),
            '|infinite=', value(one.infinitePowScaling),
            '|health=', value(one.health),
            '|amber=', value(one.amberMultiplier),
            '|depth=', value(one.minimumDepth),
            '|boss=', value(one.isBoss),
            '|lore=', value(one.loreBonus),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.count()
    return #data.rocks
end

function p.bosses()
    local found = 0
    for _, one in ipairs(data.rocks) do
        if one.isBoss == 1 then found = found + 1 end
    end
    return found
end

return p

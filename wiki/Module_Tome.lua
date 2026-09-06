-- Reads the tome data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:Tome/data.json and is written by the bot from the
-- game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one {{TomeStore}} per line. Data:Tome calls this, and that
--           is what fills the Cargo table.
-- p.count   how many lines the data holds, for a page that wants to say.

local data = mw.loadJsonData('Module:Tome/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, one in ipairs(data.lines) do
        out[#out + 1] = table.concat({
            '{{TomeStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|position=', value(one.position),
            '|level=', value(one.unlockLevel),
            '|quantity=', value(one.keyQuantity),
            '|total=', value(one.totalValue),
            '|scaling=', value(one.scaling),
            '|scalingId=', value(one.scalingId),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.count()
    -- `#data.lines` is 0, not the count. mw.loadJsonData hands back a
    -- read-only proxy whose length operator is not implemented; `ipairs`
    -- walks it correctly, so counting by walking is the one that works.
    local found = 0
    for _ in ipairs(data.lines) do found = found + 1 end
    return found
end

return p

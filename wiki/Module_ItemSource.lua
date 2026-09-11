-- Reads the item-source data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:ItemSource/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store  emits one {{ItemSourceStore}} per source row, for the slice asked
--          for. The Data:ItemSource pages call this, and that is what fills
--          the ItemSourceData Cargo table.
-- p.count  how many source rows the data holds. For checking a run landed.

local data = mw.loadJsonData('Module:ItemSource/data.json')
local p = {}

-- An absent field and an empty one mean the same thing to Cargo, so a field a
-- row does not carry is written as nothing rather than guessed at.
local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

-- The parameters {{ItemSourceStore}} takes, in the order it declares them.
-- Named once so the call below cannot drift from the template by a typo in one
-- arm.
local FIELDS = {
    'item', 'ordering', 'kind', 'reference', 'name', 'page',
    'quantity', 'chance', 'namedBy', 'origin', 'runtime',
}

-- One slice of the rows, as {{ItemSourceStore}} calls.
--
-- `from` and `to` count from 1 and are inclusive. **The storing is split across
-- several Data: pages and the data page is not** -- one JSON page stays the
-- truth, and only the calling is divided.
--
-- It has to be. MediaWiki's preprocessor builds the whole expansion in PHP
-- memory and dies outright when it runs out -- a fatal error, not a slow page.
-- The slice size is measured against this template rather than guessed: see
-- Data:ItemSource 1 for what it came to.
function p.store(frame)
    local from = tonumber(frame.args.from) or 1
    local to = tonumber(frame.args.to) or math.huge
    local out = {}
    local at = 0
    for _, one in ipairs(data.sources) do
        at = at + 1
        if at >= from and at <= to then
            local call = { '{{ItemSourceStore' }
            for _, field in ipairs(FIELDS) do
                call[#call + 1] = '|' .. field .. '='
                call[#call + 1] = value(one[field])
            end
            call[#call + 1] = '}}'
            out[#out + 1] = table.concat(call)
        end
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- `#data.sources` is 0 here, not 6,284. mw.loadJsonData hands back a read-only
-- proxy table and the length operator is not implemented on it -- `ipairs`
-- walks it correctly, so the two disagree and only the count is wrong.
function p.count()
    local found = 0
    for _ in ipairs(data.sources) do found = found + 1 end
    return found
end

return p

-- Reads the item-uses data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:ItemUses/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store  emits one {{ItemUsesStore}} per row. Data:ItemUses calls this.
-- p.count  how many use rows the data holds. For checking a run landed.

local data = mw.loadJsonData('Module:ItemUses/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

local FIELDS = { 'item', 'ordering', 'kind', 'key', 'repository', 'quantity' }

-- 1,813 rows at six fields fits one page comfortably: the preprocessor's limit
-- is about 3,000 rows at eleven fields and it scales with the field count, so
-- this is not close. No slicing, and no `from`/`to` to go stale.
function p.store(frame)
    local out = {}
    for _, one in ipairs(data.uses) do
        local call = { '{{ItemUsesStore' }
        for _, field in ipairs(FIELDS) do
            call[#call + 1] = '|' .. field .. '='
            call[#call + 1] = value(one[field])
        end
        call[#call + 1] = '}}'
        out[#out + 1] = table.concat(call)
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- `#data.uses` is 0, not 1,813. mw.loadJsonData hands back a read-only proxy
-- table and the length operator is not implemented on it -- `ipairs` walks it
-- correctly, so the two disagree and only the count is wrong.
function p.count()
    local found = 0
    for _ in ipairs(data.uses) do found = found + 1 end
    return found
end

return p

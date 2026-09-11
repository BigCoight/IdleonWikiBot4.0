-- Reads the item data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:Item/data.json and is written by the bot from the
-- game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store  emits one {{ItemDataStore}} per item. Data:Item calls this, and that
--          is what fills the ItemData Cargo table.
-- p.count  how many items the data holds. For checking a run landed.

local data = mw.loadJsonData('Module:Item/data.json')
local p = {}

-- An absent field and an empty one mean the same thing to Cargo, so a field a
-- kind does not have is written as nothing rather than guessed at. A zero is
-- NOT absent: a helmet with 0 weapon power has 0 weapon power, and only a card
-- has no such field at all.
local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

-- The parameters {{ItemDataStore}} takes, in the order it declares them. Named
-- once so the call below cannot drift from the template by a typo in one arm.
local FIELDS = {
    'internalName', 'name', 'nameKey', 'slabOrder',
    'Type', 'typeGen', 'kind', 'craftCategory', 'description', 'sellPrice',
    'itemClass', 'level', 'levelReqToCraft', 'levelReqToEquip',
    'weaponPower', 'defence', 'strength', 'agility', 'wisdom', 'luck',
    'speed', 'reach', 'upgradeSlotsLeft', 'maxCharge',
    'skill', 'skillPower', 'family', 'rarity', 'tier', 'order',
    'misc1', 'misc2',
}

-- `Type` is capitalised in the data because the game's own column is, and the
-- template takes it lowercase like every other parameter.
local PARAMETER = { Type = 'type' }

-- One slice of the items, as {{ItemDataStore}} calls.
--
-- `from` and `to` count from 1 and are inclusive. **The storing is split across
-- several Data: pages and the data page is not** -- one JSON page stays the
-- truth, and only the calling is divided.
--
-- It has to be. MediaWiki's preprocessor builds the whole expansion in PHP
-- memory, and 2,461 calls of 32 parameters exhausts the 128 MB limit outright:
-- a fatal error, not a slow page. Measured on this wiki -- 1,000 rows expand in
-- 1.9 seconds, 1,500 rows die. 800 leaves room for the game to grow without
-- anybody having to notice.
function p.store(frame)
    local from = tonumber(frame.args.from) or 1
    local to = tonumber(frame.args.to) or math.huge
    local out = {}
    local at = 0
    for _, one in ipairs(data.items) do
        at = at + 1
        if at >= from and at <= to then
            local call = { '{{ItemDataStore' }
            for _, field in ipairs(FIELDS) do
                call[#call + 1] = '|' .. (PARAMETER[field] or field) .. '='
                call[#call + 1] = value(one[field])
            end
            call[#call + 1] = '}}'
            out[#out + 1] = table.concat(call)
        end
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- `#data.items` is 0 here, not 2,461. mw.loadJsonData hands back a read-only
-- proxy table and the length operator is not implemented on it -- `ipairs`
-- walks it correctly, so the two disagree and only the count is wrong.
function p.count()
    local found = 0
    for _ in ipairs(data.items) do found = found + 1 end
    return found
end

return p

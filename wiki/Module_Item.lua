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

function p.store(frame)
    local out = {}
    for _, one in ipairs(data.items) do
        local call = { '{{ItemDataStore' }
        for _, field in ipairs(FIELDS) do
            call[#call + 1] = '|' .. (PARAMETER[field] or field) .. '='
            call[#call + 1] = value(one[field])
        end
        call[#call + 1] = '}}'
        out[#out + 1] = table.concat(call)
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

function p.count()
    return #data.items
end

return p

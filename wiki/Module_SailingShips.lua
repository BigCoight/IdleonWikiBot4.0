-- Draws Sailing's ship upgrade tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:SailingShips/data.json and is written by the bot
-- from the game's own rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.table  one upgrade kind's table: upgrade=loot or upgrade=speed, and an
--          optional caption. A row per upgrade, a column per ship slot, and
--          the value the upgrade gives. One call draws the whole table, which
--          keeps the page far under the include limit.

local data = mw.loadJsonData('Module:SailingShips/data.json')
local Numbers = require('Module:NumberFormater')
local p = {}

-- Every amount is drawn as {{Numdisplay}} draws it: the game's own notation,
-- the exact figure on hover. '%.0f' writes the whole number out in full, which
-- NumberFormater needs: it refuses exponent notation.
local function amount(value)
    if value == nil then return '&mdash;' end
    return Numbers.formatnumberwithtootip(string.format('%.0f', value))
end

local function treasure(kind)
    return '[[File:Sailing Treasure ' .. tostring(kind) .. '.png|36px|link=]]'
end

function p.table(frame)
    local kind = frame.args.upgrade
    local table_ = kind and data[kind]
    if not table_ then
        return '<span class="error">SailingShips needs upgrade=loot or upgrade=speed</span>'
    end
    local out = { '{| class="wikitable alterrows mw-collapsible mw-collapsed"' }
    local caption = frame.args.caption
    if caption and caption ~= '' then out[#out + 1] = '|+ ' .. caption end

    local ships, icons = {}, {}
    for slot, paid_in in ipairs(table_.costTypes) do
        ships[#ships + 1] = tostring(slot)
        icons[#icons + 1] = treasure(paid_in)
    end
    out[#out + 1] = '! Ship !!' .. table.concat(ships, '!!') ..
        '!!rowspan=2|Resulting<br/>Value'
    out[#out + 1] = '|-'
    out[#out + 1] = '!Upg#'
    out[#out + 1] = '!' .. table.concat(icons, '!!')

    for _, row in ipairs(table_.rows) do
        local cells = {}
        if row.costs then
            for _, cost in ipairs(row.costs) do cells[#cells + 1] = amount(cost) end
        else
            for _ = 1, #ships do cells[#cells + 1] = '&mdash;' end
        end
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. tostring(row.upgrade)
        out[#out + 1] = '|' .. table.concat(cells, '||')
        out[#out + 1] = '|' .. amount(row.value)
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

return p

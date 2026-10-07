-- Reads the gem shop data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives in the tables of Module:Gemshop/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- p.store     emits one GemShopStore per purchase. Data:Gem shop calls
--             this, and that is what fills the Cargo table.
-- p.count     how many purchases the data holds, for a page that wants to say.
--
-- This replaced a module that formatted the shop's tables itself. The shape of
-- the data changed with it: purchases are under a `purchasables` key rather
-- than at the top level, `name` is the purchase's name rather than the item's
-- id, and the shop's empty slots are gone. Paste this and the data page
-- together.

local T = require('Module:GameTable')
local p = T.subject('Gemshop', {})

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, one in ipairs(T.rows('Gemshop', 'purchasables')) do
        out[#out + 1] = table.concat({
            '{{GemShopStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|internal=', value(one.internalName),
            '|item=', value(one.itemDisplayName),
            '|tab=', value(one.tab),
            '|section=', value(one.section),
            '|sectionKey=', value(one.sectionKey),
            '|slot=', value(one.slot),
            '|order=', value(one.order),
            '|desc=', value(one.description),
            '|cost=', value(one.cost),
            '|max=', value(one.maxPurchases),
            '|qty=', value(one.quantity),
            '|increment=', value(one.costIncrement),
            '|no=', value(one.no),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- A purchase's cost lines, for Template:GemShopTable/row: typed how many are
-- bought, the next one's price, the gems spent and the gems to buy the rest,
-- from the bot's formula. The row passes its NameKey and Cost (Insta Operation
-- is sold twice under one name, at two prices). Nothing for a fixed price.
function p.costs(frame)
    local key, cost = frame.args[1], tonumber(frame.args[2])
    for _, one in ipairs(T.rows('Gemshop', 'purchasables')) do
        if one.nameKey == key and one.cost == cost and one.costFormula then
            local T = require('Module:GameTable')
            return T.levelGroup({ name = 'gem' .. tostring(one.order), minLevel = 0, maxLevel = one.maxPurchases,
                body = T.costs({ formula = one.costFormula, max = one.maxPurchases, format = 'full',
                    unit = ' gems' }) })
        end
    end
    return ''
end

function p.count()
    return #T.rows('Gemshop', 'purchasables')
end

return p

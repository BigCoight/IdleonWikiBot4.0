-- Draws the event shop's upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:EventShop/data.json and is written by the bot from
-- the game's own lists and every archived build. Do not edit that page: the
-- next run replaces it. This module is safe to edit -- it is presentation. The
-- wiki's own words live on Data:Event Shop Notes (see Template:TableNote): a
-- line under a description, a description of the wiki's own, and a picture the
-- wiki names otherwise.
--
-- p.shop  caption=: every upgrade in the game's order; its price is this
--         build's, an earlier edition's other price on hover; the Source column
--         is every edition that sold it

local data = mw.loadJsonData('Module:EventShop/data.json')
local T = require('Module:GameTable')

local p = {}

--- An edition as a link to its page: `Events/Summer Break/2025`.
local function edition(one)
    return '[[Events/' .. one.event .. '/' .. one.year .. '|' .. one.edition .. ']]'
end

--- Every edition that sold the upgrade, oldest first; one sold under another
--- name says so.
local function sources(upgrade)
    local out, seen = {}, {}
    for _, one in ipairs(upgrade.editions) do
        local said = edition(one)
        if one.name and one.name ~= upgrade.name then said = said .. ' (as ' .. one.name .. ')' end
        if not seen[said] then
            seen[said] = true
            out[#out + 1] = said
        end
    end
    return table.concat(out, ', ')
end

--- The editions that sold the upgrade at another price, by price.
local function earlier(upgrade)
    local order, by_price = {}, {}
    for _, one in ipairs(upgrade.editions) do
        if one.price and one.price ~= upgrade.price then
            local key = tostring(one.price)
            if not by_price[key] then
                by_price[key] = {}
                order[#order + 1] = one.price
            end
            local list = by_price[key]
            if list[#list] ~= one.edition then list[#list + 1] = one.edition end
        end
    end
    local lines = {}
    for _, price in ipairs(order) do
        lines[#lines + 1] = T.amount(price) .. ' in ' .. mw.text.listToText(by_price[tostring(price)], ', ', ' and ')
    end
    return lines
end

function p.shop(frame)
    local notes = T.notes('Data:Event Shop Notes')
    local rows = {}
    for _, one in ipairs(data.upgrades) do
        -- Read here as well as by T.draw: `image` and `also` are not columns.
        local note = notes.get('shop', one.name) or {}
        local image = (note.image and note.image ~= '') and note.image or (one.name .. '.png')
        local price = T.amount(one.price)
        local past = earlier(one)
        if #past > 0 then
            price = price .. ' {{Tooltip|Sold for ' .. table.concat(past, '; ') .. '|*}}'
        end
        local description = T.text(one.description)
        if note.also and note.also ~= '' then description = description .. "<br>''" .. note.also .. "''" end
        rows[#rows + 1] = { key = one.name, cells = {
            upgrade = '[[File:' .. image .. '|40px|link=]] ' .. one.name,
            price = price,
            description = description,
            source = sources(one),
        } }
    end
    return T.draw(frame, { name = 'shop', notes = notes, class = 'wikitable',
        caption = frame.args.caption, rows = rows, columns = {
            { id = 'upgrade', head = 'Upgrade' },
            { id = 'price', head = '{{Icons|Event Point|18}} Price' },
            { id = 'description', head = 'Description' },
            { id = 'source', head = 'Source' },
        } })
end

return p

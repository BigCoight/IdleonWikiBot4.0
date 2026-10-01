-- Draws the event shop's upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:EventShop/data.json and is written by the bot from
-- the game's own lists and every archived build. Do not edit that page: the
-- next run replaces it. This module is safe to edit -- it is presentation. The
-- wiki's own words live on Data:Event Shop Notes (see Template:TableNote):
-- which events sold each upgrade, a line under a description, and a picture
-- the wiki names otherwise.
--
-- p.shop  caption=: every upgrade in the game's order; its price is this
--         build's, an earlier build's other price on hover

local data = mw.loadJsonData('Module:EventShop/data.json')
local T = require('Module:GameTable')

local p = {}

--- Each earlier build that sold the upgrade at another price or name.
local function earlier(one)
    local lines = {}
    for _, sold in ipairs(one.earlier) do
        local line = T.amount(sold.price) .. ' in ' .. sold.build
        if sold.event and sold.event ~= '' then line = line .. ' (' .. sold.event .. ')' end
        if sold.name and sold.name ~= '' and sold.name ~= one.name then line = line .. ', as ' .. sold.name end
        lines[#lines + 1] = line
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
            source = '',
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

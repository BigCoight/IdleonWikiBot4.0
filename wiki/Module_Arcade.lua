-- Reads the arcade data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:Arcade/data.json and is written by the bot from the
-- game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store  emits one {{ArcadeShopStore}} per bonus. Data:Arcade calls this, and
--          that is what fills the ArcadeShop Cargo table.
-- p.shop   draws a named set of bonuses as a grid, for a shop rotation.
-- p.count  how many bonuses the shop holds.

local data = mw.loadJsonData('Module:Arcade/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, one in ipairs(data.bonuses) do
        out[#out + 1] = table.concat({
            '{{ArcadeShopStore',
            '|order=', value(one.order),
            '|bonus=', value(one.bonus),
            '|effect=', value(one.effect),
            '|maxBonus=', value(one.maxBonus),
            '|isPercent=', value(one.isPercent),
            '|maxLevel=', value(one.maxLevel),
            '|costToMax=', value(one.costToMax),
            '|func=', value(one.func),
            '|x1=', value(one.x1),
            '|x2=', value(one.x2),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- `#data.bonuses` is 0 here, not 72. mw.loadJsonData hands back a read-only
-- proxy table and the length operator is not implemented on it -- `ipairs`
-- walks it correctly, so the two disagree and only the count is wrong.
function p.count()
    local found = 0
    for _ in ipairs(data.bonuses) do found = found + 1 end
    return found
end

-- A whole number with thousands separators: 284977 -> 284,977.
--
-- Not {{Numdisplay}}, which writes 285 K above a hundred thousand. That is the
-- right thing for a bonus you are reading past and the wrong thing for a price
-- you are saving up for, and the hand-written table gave the exact figure.
local function commas(number)
    local digits = tostring(number or ''):gsub('[^%d]', '')
    if digits == '' then return '' end
    local said = digits
    local more
    repeat
        said, more = said:gsub('^(%d+)(%d%d%d)', '%1,%2')
    until more == 0
    return said
end

-- How many cards a row holds. Nine bonuses are on offer at once, so a rotation
-- is three of these.
local ACROSS = 3

-- How big a bonus icon is drawn.
local ICON = '48px'

-- A rotation of the gold ball shop: the bonuses named by `ids`, as a grid.
--
-- Drawn here rather than by a Cargo query for two reasons, and either alone
-- would be enough. A query returns rows in the TABLE's order, and a rotation is
-- given in the game's own order -- so the ids have to be put back the way they
-- were asked for. And a query fills a table's rows one after another and cannot
-- wrap them every third, which is what makes this a grid rather than a list.
--
-- Everything shown is the bonus at full: there is no save behind a wiki page,
-- so the level you are on and what your next level costs are not facts this can
-- state. What it can state is where the bonus tops out and what getting there
-- costs.
function p.shop(frame)
    local ids = {}
    for one in tostring(frame.args.ids or ''):gmatch('%d+') do
        ids[#ids + 1] = tonumber(one)
    end
    if #ids == 0 then
        return '<span class="error">{{ArcadeShop}} needs ids, e.g. ' ..
            '<code>ids=1,2,8</code>.</span>'
    end

    local wanted = {}
    for _, one in ipairs(ids) do wanted[#wanted + 1] = tostring(one) end
    local ok, rows = pcall(mw.ext.cargo.query, 'ArcadeShop',
        'Ordering,Bonus,MaxBonus,IsPercent,MaxLevel,CostToMax',
        {
            where = 'Ordering IN (' .. table.concat(wanted, ',') .. ')',
            limit = tostring(#ids),
        })
    if not ok or not rows or #rows == 0 then return '' end

    local byId = {}
    for _, row in ipairs(rows) do
        if row.Ordering ~= nil then byId[tonumber(row.Ordering)] = row end
    end

    -- The rotations page shows the newest open and the rest collapsed, so the
    -- class is a parameter rather than a fixed string.
    local collapsed = frame.args.collapsed and frame.args.collapsed ~= ''
    local classes = 'wikitable'
    if collapsed then classes = classes .. ' mw-collapsible mw-collapsed' end

    -- A collapsed table needs a caption, or only part of it collapses.
    -- `jquery.makeCollapsible` puts the toggle in the caption when there is
    -- one and folds every row away; with no caption it puts the toggle in the
    -- first row and leaves that row showing, which here is the first three
    -- cards. So one is supplied rather than left to the caller.
    local caption = frame.args.caption
    if (caption == nil or caption == '') and collapsed then
        caption = 'Bonuses'
    end

    local out = { '{| class="' .. classes .. '"' }
    if caption and caption ~= '' then
        out[#out + 1] = '|+ ' .. caption
    end
    local missing = {}
    for at, id in ipairs(ids) do
        if (at - 1) % ACROSS == 0 then out[#out + 1] = '|-' end
        local row = byId[id]
        if row == nil then
            -- Named but not in the table. Said rather than skipped: a silently
            -- shorter grid looks like a rotation with fewer bonuses in it.
            missing[#missing + 1] = tostring(id)
            out[#out + 1] = "|style='vertical-align:top'|<span class=\"error\">" ..
                'no bonus ' .. tostring(id) .. '</span>'
        else
            local most = tostring(row.MaxBonus or '')
            if tostring(row.IsPercent) == '1' then most = most .. '%' end
            out[#out + 1] = table.concat({
                "|style='vertical-align:top'|",
                '[[File:Gold Ball Shop ', tostring(row.Ordering), '.png|', ICON,
                '|link=]] ',
                "'''", tostring(row.Bonus or ''), "'''<br>",
                -- No max level on a card: it is 100 for every bonus in the
                -- shop, so saying it nine times a rotation is nine times the
                -- same sentence. `MaxLevel` stays in Cargo for a page that
                -- wants to state it once.
                "<small>'''Max Bonus:''' ", most, '<br>',
                -- No ball beside the number: the wiki has no file for a plain
                -- gold ball, and a red link is worse than a bare figure.
                "'''Cost to Max:''' ", commas(row.CostToMax), '</small>',
            })
        end
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

-- Every bonus the shop sells, as one searchable table, with the ones on offer
-- now marked.
--
-- `wikitable-sortable` is the wiki's own gadget and it FILTERS rather than
-- sorts: `data-sortable-options` names the choices in its dropdown and
-- `data-sortable-default` picks one to start on, so the table opens showing the
-- current rotation and the reader clears the filter to see all of them.
--
-- Which nine are on offer is the one thing here a person still has to say. A
-- rotation is an event with no date in the game's files, so `purchasable` is
-- hand-set -- one line per rotation, against the sixty-odd rows it used to be.
function p.all(frame)
    local ok, rows = pcall(mw.ext.cargo.query, 'ArcadeShop',
        'Ordering,Bonus,MaxBonus,IsPercent,CostToMax',
        { orderBy = 'Ordering', limit = '500' })
    if not ok or not rows or #rows == 0 then return '' end

    local buying = {}
    for one in tostring(frame.args.purchasable or ''):gmatch('%d+') do
        buying[tonumber(one)] = true
    end

    local out = {
        '{| class="wikitable wikitable-sortable" ' ..
            'data-sortable-options="Purchasable" ' ..
            'data-sortable-default="Purchasable"',
    }
    if frame.args.caption and frame.args.caption ~= '' then
        out[#out + 1] = '|+ ' .. frame.args.caption
    end
    -- The last heading is left empty, as the hand-written table left it: the
    -- word itself is in the cells, which is what the filter matches on.
    out[#out + 1] = '! Bonus !! Max Bonus !! Cost to Max !! '
    for _, row in ipairs(rows) do
        -- A row with no Ordering is not a bonus. Saving `Module:Arcade` leaves
        -- one empty row behind in the table every time -- it clears on the next
        -- `Special:RecreateCargoData` -- and drawing it would put a blank line
        -- and a red picture link in the middle of the shop.
        if row.Ordering ~= nil and tostring(row.Ordering) ~= '' then
        local most = tostring(row.MaxBonus or '')
        if tostring(row.IsPercent) == '1' then most = most .. '%' end
        out[#out + 1] = '|-'
        out[#out + 1] = table.concat({
            '|{{Icons|Gold Ball Shop ', tostring(row.Ordering),
            '|text=', tostring(row.Bonus or ''), '}}',
            '||', most,
            '||', commas(row.CostToMax),
            '||', buying[tonumber(row.Ordering)] and 'Purchasable' or '',
        })
        end
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

return p

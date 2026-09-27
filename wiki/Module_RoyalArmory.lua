-- Reads the Royal Armory data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:RoyalArmory/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store  emits one RoyalArmoryStore per upgrade. Data:Royal Armory calls
--          this, and that is what fills the RoyalArmory Cargo table.
-- p.table  draws the Armory's shelves in the game's order, and the upgrades on
--          no shelf in a collapsed table beneath.
-- p.count  how many upgrades the data holds.

local data = mw.loadJsonData('Module:RoyalArmory/data.json')
local p = {}

-- What the wiki calls each royal resource, by the game's index. The game names
-- none of them: its screens draw File:RGres<N>.png and an amount. Editors fill
-- this in, one line per resource: [0] = 'Name',
local RESOURCES = {
}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    -- `expandTemplate` passes each value as it is, and one call per row keeps
    -- the store out of the post-expand limit.
    local out = {}
    for _, one in ipairs(data.upgrades) do
        out[#out + 1] = frame:expandTemplate {
            title = 'RoyalArmoryStore',
            args = {
                shelf = value(one.shelf),
                row = value(one.row),
                name = value(one.name),
                nameKey = value(one.nameKey),
                description = value(one.description),
                resource = value(one.resource),
                requires = value(one.requires),
                baseCost = value(one.baseCost),
                costScaling = value(one.costScaling),
                bonusPerLevel = value(one.bonusPerLevel),
                maxLevel = value(one.maxLevel),
                firstCost = value(one.firstCost),
                costToMax = value(one.costToMax),
            },
        }
    end
    return table.concat(out, '\n')
end

-- `#data.upgrades` is 0: mw.loadJsonData hands back a read-only proxy whose
-- length operator is not implemented. `ipairs` walks it.
function p.count()
    local found = 0
    for _ in ipairs(data.upgrades) do found = found + 1 end
    return found
end

-- A number with thousands separators, and no trailing `.0`.
local function number(text)
    local said = tostring(text or '')
    if said == '' then return '' end
    local whole, rest = said:match('^(%-?%d+)(%.?%d*)$')
    if whole == nil then return said end
    if rest == '.0' then rest = '' end
    local more
    repeat
        whole, more = whole:gsub('^(%-?%d+)(%d%d%d)', '%1,%2')
    until more == 0
    return whole .. rest
end

-- The game's description as a page shows it. `@` is the game's line break: a
-- run of them is one break, and one at either end is dropped. Every other mark
-- stands for a number the game fills from a save, and is shown as X.
local function said(text)
    local out = tostring(text or '')
    out = (out:gsub('%s*@[%s@]*', '@'))
    out = (out:gsub('^@', ''))
    out = (out:gsub('@$', ''))
    out = (out:gsub('@', '<br>'))
    out = (out:gsub('[{}%$%^~]', 'X'))
    return out
end

-- Prices are drawn in the game's own notation, the exact figure on hover.
local Numbers = require('Module:NumberFormater')

local function price(text)
    if text == nil or tostring(text) == '' then return '&mdash;' end
    return Numbers.formatnumberwithtootip(tostring(text))
end

local function resource(index)
    if index == nil or tostring(index) == '' then return '&mdash;' end
    local at = tonumber(index)
    local name = RESOURCES[at] or ('Resource ' .. tostring(at))
    return '[[File:RGres' .. tostring(at) .. '.png|24px|link=]] ' .. name
end

local function most(level)
    if level == nil or tostring(level) == '' then return '&infin;' end
    return number(level)
end

-- The cost to max, or an infinity where the upgrade has no limit.
local function total(row)
    if row.MaxLevel == nil or tostring(row.MaxLevel) == '' then return '&infin;' end
    return price(row.CostToMax)
end

local FIELDS = 'Shelf,RowIndex,Name,Description,Resource,Requires,BaseCost,' ..
    'CostScaling,BonusPerLevel,MaxLevel,FirstCost,CostToMax'

-- The shelves, in the game's order, with the upgrades on no shelf in a
-- collapsed table beneath them.
function p.table(frame)
    local ok, rows = pcall(mw.ext.cargo.query, 'RoyalArmory', FIELDS,
        { orderBy = 'Shelf, RowIndex', limit = '500' })
    if not ok or not rows or #rows == 0 then return '' end

    local shelved, unshelved = {}, {}
    for _, row in ipairs(rows) do
        -- A row with no name is the blank one a module save leaves behind.
        if row.Name ~= nil and tostring(row.Name) ~= '' then
            if row.Shelf ~= nil and tostring(row.Shelf) ~= '' then
                shelved[#shelved + 1] = row
            else
                unshelved[#unshelved + 1] = row
            end
        end
    end
    table.sort(shelved, function(a, b)
        return tonumber(a.Shelf) < tonumber(b.Shelf)
    end)

    local out = {
        '{| class="wikitable"',
        '|+ Royal Armory',
        '! Shelf !! Image !! Name !! Bonus !! Bonus per Lv !! Resource ' ..
            '!! Unlocks at !! Max Lv !! First Cost !! Cost Scaling !! Cost to Max',
    }
    for _, row in ipairs(shelved) do
        out[#out + 1] = '|-'
        out[#out + 1] = table.concat({
            '| ', tostring(row.Shelf),
            ' || [[File:Royal Armory Upgrade ', tostring(row.Shelf),
            '.png|link=]]',
            " || '''", tostring(row.Name), "'''",
            ' || ', said(row.Description),
            ' || ', number(row.BonusPerLevel),
            ' || ', resource(row.Resource),
            ' || ', number(row.Requires),
            ' || ', most(row.MaxLevel),
            ' || ', price(row.FirstCost),
            ' || ', number(row.CostScaling),
            ' || ', total(row),
        })
    end
    out[#out + 1] = '|}'

    if #unshelved > 0 then
        out[#out + 1] = '{| class="wikitable mw-collapsible mw-collapsed"'
        out[#out + 1] = '|+ In the game\'s files, on no shelf'
        out[#out + 1] = '! Name !! Bonus !! Bonus per Lv !! Max Lv !! ' ..
            'Base Cost !! Cost Scaling'
        for _, row in ipairs(unshelved) do
            out[#out + 1] = '|-'
            out[#out + 1] = table.concat({
                "| '''", tostring(row.Name), "'''",
                ' || ', said(row.Description),
                ' || ', number(row.BonusPerLevel),
                ' || ', most(row.MaxLevel),
                ' || ', number(row.BaseCost),
                ' || ', number(row.CostScaling),
            })
        end
        out[#out + 1] = '|}'
    end
    return frame:preprocess(table.concat(out, '\n'))
end

return p

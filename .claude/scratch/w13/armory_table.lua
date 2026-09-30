-- The game's description as a page shows it. `@` is the game's line break: a
-- run of them is one break, and one at either end is dropped.
local function lines(text)
    local out = tostring(text or '')
    out = (out:gsub('%s*@[%s@]*', '@'))
    out = (out:gsub('^@', ''))
    out = (out:gsub('@$', ''))
    return (out:gsub('@', '<br>'))
end

-- A description the bot did not fill: every mark stands for a number the game
-- fills from a save, and is shown as X.
local function said(text)
    return (lines(text):gsub('[{}%$%^~]', 'X'))
end

-- Every amount is drawn as {{Numdisplay}} draws it: the game's own notation,
-- the exact figure on hover. Called directly rather than through the template.
local Numbers = require('Module:NumberFormater')

local function amount(text)
    if text == nil or tostring(text) == '' then return '&mdash;' end
    return Numbers.formatnumberwithtootip(tostring(text))
end

local function resource(index)
    if index == nil or tostring(index) == '' then return '&mdash;' end
    local at = tonumber(index)
    local name = RESOURCES[at] or ('World ' .. tostring(math.floor(at / 10) + 1) ..
        ' Resource ' .. tostring(at % 10 + 1))
    return '[[File:RGres' .. tostring(at) .. '.png|24px|link=]] ' .. name
end

-- Kingdom Sovereignty's recruits, one row per level, collapsed until opened.
local function units(list)
    local out = {
        '{| class="wikitable mw-collapsible mw-collapsed"',
        '|+ Unit recruited at each level',
        '! Level !! Unit !! World',
    }
    for _, one in ipairs(list) do
        out[#out + 1] = '|-'
        out[#out + 1] = '| ' .. amount(one.level) .. ' || ' .. one.unit ..
            ' || World ' .. tostring(one.world)
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

-- The Bonus cell: the bot's filled text, what its values follow in small
-- type, and Kingdom Sovereignty's recruits. `{4 per level}` is the level times
-- 4; a line under it names another upgrade a value follows.
local function bonus(row)
    if row.bonus == nil then return said(row.description) end
    local out = lines(row.bonus)
    if row.explain then
        local small = {}
        for _, one in ipairs(row.explain) do small[#small + 1] = one end
        out = out .. (out ~= '' and '<br>' or '') ..
            '<small>' .. table.concat(small, '<br>') .. '</small>'
    end
    if row.units then out = out .. '\n' .. units(row.units) end
    return out
end

-- The shelves, in the game's order, read from the data page. An upgrade on no
-- shelf is left out, as the game leaves it out.
function p.table(frame)
    local out = {
        '{| class="wikitable"',
        '|+ Royal Armory',
        '! Shelf !! Image !! Name !! Bonus !! Resource ' ..
            '!! Unlocks at !! Max Lv !! First Cost !! Cost Scaling !! Cost to Max',
    }
    for _, row in ipairs(data.upgrades) do
        if row.shelf ~= nil then
            local shelf = tostring(row.shelf)
            out[#out + 1] = '|-'
            out[#out + 1] = '| ' .. shelf
            out[#out + 1] = '| [[File:Royal Armory Upgrade ' .. shelf .. '.png|link=]]'
            out[#out + 1] = "| '''" .. tostring(row.name) .. "'''"
            out[#out + 1] = '| ' .. bonus(row)
            out[#out + 1] = '| ' .. resource(row.resource)
            out[#out + 1] = '| ' .. amount(row.requires)
            out[#out + 1] = '| ' .. amount(row.maxLevel)
            out[#out + 1] = '| ' .. amount(row.firstCost)
            out[#out + 1] = '| ' .. amount(row.costScaling)
            out[#out + 1] = '| ' .. amount(row.costToMax)
        end
    end
    out[#out + 1] = '|}'

    return frame:preprocess(table.concat(out, '\n'))
end

return p

-- Reads the Sushi Station data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:SushiStation/data.json and is written by the bot
-- from the game's own files. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation and glue.
--
-- p.store     emits one SushiStore per sushi and one SushiUpgradeStore per
--             station upgrade. Data:Sushi Station calls this, and that is
--             what fills the Sushi and SushiUpgrades Cargo tables.
-- p.sushi     draws every sushi by tier.
-- p.upgrades  draws the station's upgrades in the order the game lists them.

local data = mw.loadJsonData('Module:SushiStation/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    -- `expandTemplate` passes each value as it is, and one call per row keeps
    -- the store out of the post-expand limit.
    local out = {}
    for _, one in ipairs(data.sushi) do
        out[#out + 1] = frame:expandTemplate {
            title = 'SushiStore',
            args = {
                tier = value(one.tier),
                name = value(one.name),
                nameKey = value(one.nameKey),
                unlockBonus = value(one.unlockBonus),
                bonus = value(one.bonus),
                knowledgeCategory = value(one.knowledgeCategory),
                knowledge = value(one.knowledge),
                knowledgeBase = value(one.knowledgeBase),
            },
        }
    end
    for _, one in ipairs(data.upgrades) do
        out[#out + 1] = frame:expandTemplate {
            title = 'SushiUpgradeStore',
            args = {
                order = value(one.order),
                row = value(one.row),
                name = value(one.name),
                nameKey = value(one.nameKey),
                description = value(one.description),
                researchLevel = value(one.researchLevel),
                bonusPerLevel = value(one.bonusPerLevel),
                maxLevel = value(one.maxLevel),
                costExponent = value(one.costExponent),
                costMultiplier = value(one.costMultiplier),
                firstCost = value(one.firstCost),
                costToMax = value(one.costToMax),
            },
        }
    end
    return table.concat(out, '\n')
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

-- The game's text as a page shows it. `@` is the game's line break: a run of
-- them is one break, and one at either end is dropped. Every other mark stands
-- for a number the game fills from a save, and is shown as X.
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

local function named(row)
    return row.Name ~= nil and tostring(row.Name) ~= ''
end

-- Every sushi, by tier.
function p.sushi(frame)
    local ok, rows = pcall(mw.ext.cargo.query, 'Sushi',
        'Tier,Name,UnlockBonus,Knowledge,KnowledgeBase',
        { orderBy = 'Tier', limit = '500' })
    if not ok or not rows or #rows == 0 then return '' end

    local out = {
        '{| class="wikitable"',
        '! Tier !! Image !! Name !! Bonus !! Knowledge Bonus !! ' ..
            'Base Value / Level',
    }
    for _, row in ipairs(rows) do
        if named(row) then
            out[#out + 1] = '|-'
            out[#out + 1] = table.concat({
                '| ', tostring(row.Tier),
                ' || [[File:Sushi Station Sushi ', tostring(row.Tier),
                '.png|link=]]',
                " || '''", tostring(row.Name), "'''",
                ' || ', said(row.UnlockBonus),
                ' || ', said(row.Knowledge),
                ' || ', number(row.KnowledgeBase),
            })
        end
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

-- The station's upgrades, in the order the game lists them.
function p.upgrades(frame)
    local ok, rows = pcall(mw.ext.cargo.query, 'SushiUpgrades',
        'Ordering,RowIndex,Name,Description,ResearchLevel,BonusPerLevel,' ..
            'MaxLevel,CostExponent,FirstCost,CostToMax',
        { orderBy = 'Ordering', limit = '500' })
    if not ok or not rows or #rows == 0 then return '' end

    local out = {
        '{| class="wikitable"',
        '! Image !! Research Lv !! Upgrade !! Bonus !! Bonus per Lv !! ' ..
            'Max Lv !! First Cost !! Cost Mult !! Cost to Max',
    }
    for _, row in ipairs(rows) do
        if named(row) then
            local most = tostring(row.MaxLevel or '')
            local total = price(row.CostToMax)
            if most == '' then
                most = '&infin;'
                total = '&infin;'
            end
            out[#out + 1] = '|-'
            out[#out + 1] = table.concat({
                '| [[File:SushiUpg', tostring(row.RowIndex), '.png|link=]]',
                ' || ', tostring(row.ResearchLevel or ''),
                " || '''", tostring(row.Name), "'''",
                ' || ', said(row.Description),
                ' || ', number(row.BonusPerLevel),
                ' || ', most,
                ' || ', price(row.FirstCost),
                ' || ', number(row.CostExponent),
                ' || ', total,
            })
        end
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

return p

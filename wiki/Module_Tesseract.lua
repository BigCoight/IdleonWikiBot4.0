-- Draws the Arcane Cultist's Tesseract upgrades from the data IdleonWikiBot
-- publishes.
--
-- The data lives at Module:Tesseract/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Tesseract Notes (see Template:TableNote).
-- is among them.
--
-- p.upgrades   every upgrade: picture, name, bonus, tachyon, upgrades needed
--              first, highest level

local data = mw.loadJsonData('Module:Tesseract/data.json')
local T = require('Module:GameTable')

local p = {}

local function figure(value)
    return string.format('%.10g', value)
end

-- The upgrades whose $ the screen fills from a rule of its own, by position.
local function special(at, one)
    local r, per = data.rules, T.perLevel(one.perLevel)
    if not r then return nil end
    if at == 3 then
        return T.amount(r.prismaBase) .. ' (each Prisma Bubble found makes the next ' ..
            figure(r.prismaGrowth) .. 'x rarer)'
    elseif at == 7 then
        return per .. ' (at most the ' .. (r.tenteyecleTalent or 'talent') .. " talent's chance)"
    elseif at == 13 then
        return figure(r.chargeStart) .. ' − ' .. per .. ' (counted to ' .. figure(r.chargeBonusCap) ..
            ', at least ' .. figure(r.chargeFloor) .. ' kills)'
    elseif at == 40 then
        return '(' .. figure(r.cosmosBase) .. ' + ' .. T.perLevel(one.perLevel / 100) .. ')'
    elseif at == 45 then
        return '(' .. figure(r.prismaMultBase) .. ' + ' .. T.perLevel(one.perLevel / 100) .. ', at most ' ..
            figure(r.prismaMultCap) .. ')'
    elseif at == 58 then
        return per
    end
    return nil
end

function p.upgrades(frame)
    local rows = {}
    for at, one in ipairs(data.upgrades) do
        -- The game's index: the picture's number and what special() reads.
        local index = one.index or (at - 1)
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:ArcaneUpg' .. index .. '.png|link=]]', name = one.name,
            -- } is the bonus as a multiplier.
            bonus = T.text(T.withoutTotals(one.text), {
                ['{'] = T.perLevel(one.perLevel),
                ['}'] = '(1 + ' .. T.perLevel(one.perLevel / 100) .. ')',
                ['$'] = special(index, one),
            }),
            -- Typed a level, the tachyons it costs: the bot's formula, before discounts.
            tachyon = one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel,
                unit = 'x ' .. one.cost.name, note = 'Before discounts.',
                today = '[[File:' .. one.cost.name .. '.png|32px|link=]] ' .. one.cost.name })
                or '[[File:' .. one.cost.name .. '.png|32px|link=]] ' .. one.cost.name,
            requires = T.amount(one.requires),
            max = one.maxLevel and T.amount(one.maxLevel) or '',
        }, maxLevel = one.maxLevel }
    end
    return T.draw(frame, { name = 'upgrades', notes = T.notes('Data:Tesseract Notes'), caption = 'All Tesseract upgrades',
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' }, { id = 'bonus', head = 'Bonus' },
            { id = 'tachyon', head = 'Tachyon Type' }, { id = 'requires', head = 'Upg To Unlock' },
            { id = 'max', head = 'Max level' } }, rows = rows })
end

return p

-- Draws Gem Shop/Limited Specials from the data IdleonWikiBot publishes.
--
-- The data lives at Module:LimitedSpecials/data.json and is written by the bot
-- from every archived build of the game: one period per lineup, newest first,
-- each dated by the day its first build was published, with what its latest
-- build sold. Do not edit that page: the next run replaces it. This module is
-- safe to edit -- it is presentation.
--
-- p.periods  every period: a heading, the period's banner where the wiki has
--            one, and the lineup's table

local data = mw.loadJsonData('Module:LimitedSpecials/data.json')

local p = {}
local T = require('Module:GameTable')

--- The wiki's banner picture of each period, by the period's first build.
local BANNERS = {
    ['1.22'] = 'Gem Shop Limited Special 2026-09-18.png',
    ['1.20'] = 'Gem Shop Limited Special 2026-08-25.png',
    ['1.19'] = 'Gem Shop Limited Special 2026-06-21.png',
    ['1.18'] = 'Gem Shop Limited Special 2026-06-15.png',
    ['1.14'] = 'Gem Shop Limited Special 2026-04-24.png',
    ['1.10'] = 'Gem Shop Limited Special 2026-03-29.png',
    ['1.09'] = 'Gem Shop Limited Special 2026-03-17.png',
    ['1.06'] = 'Gem Shop Limited Special 2026-02-26.png',
    ['1.05'] = 'Gem Shop Limited Special 2026-02-20.png',
    ['1.03'] = 'Gem Shop Limited Special 2025-11-29.png',
    ['1.02'] = 'Gem Shop Limited Special 2025-11-23.png',
    ['1.00'] = 'Gem Shop Limited Special 2025-11-06.png',
}

--- The wiki's notes on a row, by the period's first build and the offer's
--- slot, written after the offer's name.
local NOTES = {
    ['1.19'] = {
        [4] = '{{Tooltip|This item is actually Diamond Horns despite the in-game shop name display|*}}',
    },
    ['1.06'] = {
        [1] = '{{Tooltip|Incorrectly named|*}}',
    },
    ['1.02'] = {
        [7] = '{{Tooltip|This item is actually Diamond Horns despite the in-game shop name display|*}}',
    },
}

--- The wiki's picture for an offer, by the offer's name, where it is not the
--- item's own: the pictures the page's rows used, and a file the wiki already
--- has for an offer whose name has none.
local PICTURES = {
    ['Legion Commander Hat'] = 'Legion Commander Hat',
    ['World 6 Kills Ring'] = 'World 6 Kills Ring',
    ['Exalted Stamps'] = 'Exalted Stamp',
    ['Random Hyper Obol'] = 'Hyper Obol Stack',
    ['Pardoned Turkey Hat'] = 'Pardoned Turkey Hat',
    ['Siege Captain Hat'] = 'Siege Captain Hat',
    ['Elemental Sorcerer Hat'] = 'Elemental Sorcerer Hat',
    ['Deathbringer Hood'] = 'Deathbringer Hood',
    ['Insta Onyx Statue'] = 'Insta Onyx Statue',
    ['Helpful Pocketwatch'] = 'Helpful Pocketwatch',
    ['Cosmic Balls'] = 'Cosmic Ball',
    ['Equinox Pingy'] = 'Equinox Penguins',
    ['Arcade Ballz'] = 'Arcade Ball',
    ['Island Bottles'] = 'Message Bottle',
    ['Discount Balls'] = 'Med Arcade Balls',
    ['Dungeon Dice'] = 'Dungeon Loot Dice',
}

local MONTHS = {
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December',
}

--- `2026-09-18` as `September 18, 2026`.
local function day(iso)
    local y, m, d = iso:match('^(%d+)-(%d+)-(%d+)$')
    return MONTHS[tonumber(m)] .. ' ' .. tonumber(d) .. ', ' .. y
end

--- An exact figure in full, with separators: a price the reader pays.
local function exact(value)
    return mw.getContentLanguage():formatNum(value)
end

--- The game's `@` is a line break; a run of them is one, and none at either end.
local function lines(text)
    local joined = text:gsub('%s*@[%s@]*', '@')
    return (mw.text.trim(joined, '%s@'):gsub('@', '<br>'))
end

local function heading(period, newest)
    local from = period.started and day(period.started) or ('Version ' .. period.first)
    local to
    if newest then
        to = 'Current'
    elseif period.ended then
        to = day(period.ended)
    else
        to = 'Version ' .. period.last
    end
    return '==' .. from .. ' &ndash; ' .. to .. '=='
end

local function costs(offer)
    local out = { "'''Base:''' " .. exact(offer.cost) }
    if offer.increment > 0 then
        table.insert(out, "'''Increment:''' " .. exact(offer.increment))
        if offer.final then table.insert(out, "'''Final:''' " .. exact(offer.final)) end
    end
    if offer.total then table.insert(out, "'''Total:''' " .. exact(offer.total)) end
    return table.concat(out, '<br/>')
end

local function row(period, offer)
    local link = offer.item and ('|link=' .. offer.item) or '|link='
    local note = (NOTES[period.first] or {})[offer.slot] or ''
    return { key = offer.slot, maxLevel = offer.max, cells = {
        image = '[[File:' .. (PICTURES[offer.name] or offer.picture) .. '.png|50px' .. link .. ']]',
        name = offer.name .. note,
        description = lines(offer.description),
        max = offer.max and exact(offer.max) or '&infin;',
        -- Typed how many are bought, the next price and the gems spent and to go:
        -- the bot's formula.
        costs = offer.costFormula and T.costs({ formula = offer.costFormula, max = offer.max, format = 'full',
            unit = ' gems', today = costs(offer) }) or costs(offer),
    } }
end

local function period_text(frame, period, newest)
    local out = { heading(period, newest) }
    local banner = BANNERS[period.first]
    if banner then table.insert(out, '[[File:' .. banner .. '|center]]') end
    local rows = {}
    for _, offer in ipairs(period.offers) do table.insert(rows, row(period, offer)) end
    table.insert(out, T.draw(frame, { name = 'period ' .. period.first, title = 'name', style = 'text-align:center',
        rows = rows, columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'description', head = 'Description' }, { id = 'max', head = 'Max Purchases' },
            { id = 'costs', head = 'Gem Costs' } } }))
    return table.concat(out, '\n')
end

function p.periods(frame)
    local out = {}
    for index, period in ipairs(data.periods) do
        table.insert(out, period_text(frame, period, index == 1))
    end
    -- Each table comes from Module:GameTable expanded; the headings and
    -- banners hold no template.
    return table.concat(out, '\n\n')
end

return p

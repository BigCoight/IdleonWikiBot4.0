-- Draws Divinity's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Divinity/data.json and is written by the bot from the
-- game's own lists and rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.offerings  each offering's cost in Divinity points, by divines pleased
--              before it and by its odds
-- p.styles     the meditation styles: the level each opens at, and the game's text
-- p.links      each god's link bonuses: the major bonus, and the minor one by
--              Divinity level with a level box
-- p.blessings  each god's blessing by blessing level with a level box, and its
--              price in the currency it is paid in

local data = mw.loadJsonData('Module:Divinity/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}
local notes

-- What the game does not say, from Data:Divinity Notes (a TableNote keyed by the
-- table's name and the god).
local function reader()
    notes = notes or T.notes('Data:Divinity Notes')
    return notes
end

function p.offerings(frame)
    local columns = { { id = 'pleased', head = 'Divines Pleased Before' } }
    for at, odds in ipairs(data.odds) do
        columns[#columns + 1] = { id = 'c' .. at, head = string.format('%g%%', odds * 100) }
    end
    local rows = {}
    for _, one in ipairs(data.offerings) do
        local cells = { pleased = string.format('%d', one.pleased) }
        for at, cost in ipairs(one.costs) do cells['c' .. at] = T.amount(cost) end
        rows[#rows + 1] = { key = one.pleased, cells = cells }
    end
    return T.draw(frame, { name = 'offerings', class = 'wikitable mw-collapsible', rows = rows, columns = columns })
end

function p.styles(frame)
    local rows = {}
    for _, one in ipairs(data.styles) do
        rows[#rows + 1] = { key = one.name, cells = {
            style = '[[File:Divinity Style ' .. one.name .. '.png|57px|link=]]',
            level = one.level and T.amount(one.level) or '&mdash;', text = T.text(one.text),
        } }
    end
    return T.draw(frame, { name = 'styles', rows = rows, columns = {
        { id = 'style', head = 'Style' }, { id = 'level', head = 'Level Requirement' }, { id = 'text', head = 'Description' } } })
end

-- The wiki's file for a god's name where it spells the god as the game does
-- not.
local FILE = { Kattlekruk = 'Kattlecruk' }

-- A god's name as its picture, the wiki's file for it. The tables drawing it are
-- wide (spec.wide), so the word keeps its own width above the card's text.
local function god(one)
    return '[[File:Divine Name- ' .. (FILE[one.name] or one.name) .. '.png|link=' .. one.name .. ']]'
end

-- What linking to each god grants: the major bonus as the game writes it, and
-- the minor one by Divinity level (its curve; the row's box computes it), and
-- the most it approaches.
function p.links(frame)
    local rows = {}
    for _, one in ipairs(data.gods or {}) do
        local minor = one.passiveCurve and T.text(one.passive, { ['{'] = PerLevel.text(one.passiveCurve) })
            or T.text(one.passive)
        rows[#rows + 1] = { key = one.name, cells = {
            name = god(one), major = T.text(one.major),
            minor = minor .. (one.passiveMax and ('<br><small>Approaches ' .. T.amount(one.passiveMax) .. '</small>') or ''),
        } }
    end
    return T.draw(frame, { name = 'links', wide = true, notes = reader(), caption = frame.args.caption, rows = rows, columns = {
        { id = 'name', head = 'Name' }, { id = 'major', head = 'Major Link Bonus' },
        { id = 'minor', head = 'Minor Link Bonus (by Divinity Level)' } } })
end

-- A price in the currency a blessing is paid in, as the wiki writes each.
local PRICED = {
    Bits = function(value) return '{{Bitsdisplay|' .. string.format('%.17g', value) .. '}}' end,
    Coins = function(value) return '{{Coindisplay|' .. string.format('%.17g', value) .. '}}' end,
    Treasure = function(value) return T.amount(value) .. ' [[File:Sailing Treasure 0.png|32px|link=Sailing]]' end,
    Atoms = function(value) return T.amount(value) .. ' [[File:Atoms.png|32px|link=Construction#Atom_Collider-0]]' end,
}

-- How the calculator writes a price in each currency: bits and coins as the
-- game draws them, the others as a number with the currency after it.
local FORMAT = { Bits = 'bits', Coins = 'coins' }
local UNIT = { Treasure = ' Treasure', Atoms = ' Atoms' }

-- Each god's blessing by blessing level (the row's box computes it, up to the
-- most level), and its price: every level to the most while no level is typed,
-- and the next level's, what is spent and what is left once one is.
function p.blessings(frame)
    local rows = {}
    for _, one in ipairs(data.gods or {}) do
        local priced = PRICED[one.currency or ''] or T.amount
        local total = one.totalCost and ("'''Total:''' " .. priced(one.totalCost)) or ''
        rows[#rows + 1] = { key = one.name, maxLevel = one.blessingMax, cells = {
            name = god(one),
            blessing = one.blessingCurve and T.text(one.blessing, { ['{'] = PerLevel.text(one.blessingCurve) })
                or T.text(one.blessing),
            cost = T.costs({ formula = one.costFormula, max = one.blessingMax, today = total,
                format = FORMAT[one.currency or ''] or 'game', unit = UNIT[one.currency or ''] }),
        } }
    end
    return T.draw(frame, { name = 'blessings', wide = true, notes = reader(), caption = frame.args.caption, rows = rows, columns = {
        { id = 'name', head = 'Name' }, { id = 'blessing', head = 'Blessing (by Blessing Level)' },
        { id = 'cost', head = 'Blessing Cost' } } })
end

return p
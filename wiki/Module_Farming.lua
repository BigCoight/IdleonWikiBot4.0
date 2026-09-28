-- Draws Farming's seeds, land ranks and stickers from the data IdleonWikiBot
-- publishes.
--
-- The data lives at Module:Farming/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Farming Notes (see Template:TableNote).
--
-- p.seeds      every seed: name, base chance to evolve, crops it grows, notes
-- p.landRanks  every land rank upgrade: picture, rank, name, value, bonus
-- p.stickers   every sticker: name, seed, bonus

local data = mw.loadJsonData('Module:Farming/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Farming Notes')
    return notes
end

function p.seeds(frame)
    local rows = {}
    for _, one in ipairs(data.seeds) do
        local name = T.name(one.name) .. ' Seed'
        rows[#rows + 1] = { key = name, cells = {
            name = '[[File:Farm_Seed_' .. T.name(one.name) .. '.gif|link=]]<br>' .. name,
            evolve = T.chance(one.evolve), crops = T.amount(one.crops),
            -- The Farming level the seed needs, the game's own (a skill starts at
            -- level 1, so 1 is met from the start); notes add to it.
            note = (one.level or 0) > 1 and ('Requires Farming Lv. ' .. T.amount(one.level)) or 'Initially unlocked',
        } }
    end
    return T.draw(frame, { name = 'seeds', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'name', head = 'Name' }, { id = 'evolve', head = 'Base Evolution Chance' },
            { id = 'crops', head = 'Available Crops Amount' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

local function figure(value)
    return string.format('%.10g', value)
end

-- A land rank upgrade's bonus: its value per level, or a curve reaching
-- curveMost times its value.
local function rankBonus(one)
    if not one.curveMost then return T.perLevel(one.value) end
    return '{' .. figure(one.curveMost * one.value) .. ' × level ÷ (' .. figure(one.curveHalf) .. ' + level)}'
end

function p.landRanks(frame)
    local rows = {}
    for _, one in ipairs(data.landRanks) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Land Rank Icon Rank ' .. string.format('%.0f', one.rank) .. '.png|link=]]',
            rank = T.amount(one.rank), name = one.name, value = T.amount(one.value),
            -- { is the upgrade's bonus at its level (the game's LankRankUpgBonus),
            -- which the text then applies per rank of the plot.
            bonus = T.text(one.text, { ['{'] = rankBonus(one) }),
        } }
    end
    return T.draw(frame, { name = 'landRanks', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Image ' }, { id = 'rank', head = ' Land Rank ' },
            { id = 'name', head = ' Name ' }, { id = 'value', head = ' Value ' }, { id = 'bonus', head = ' Bonus' } },
        rows = rows })
end

function p.stickers(frame)
    local rows = {}
    for _, one in ipairs(data.stickers) do
        rows[#rows + 1] = { key = one.name, cells = {
            -- { is the bonus per sticker owned, } that as a multiplier (the game's StickerBonus).
            name = one.name, seed = T.name(one.seed), bonus = T.text(one.text, {
                ['{'] = '{' .. figure(one.perSticker) .. ' per sticker}',
                ['}'] = '(1 + {' .. figure(one.perSticker / 100) .. ' per sticker})' }),
        } }
    end
    return T.draw(frame, { name = 'stickers', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'name', head = ' Sticker ' }, { id = 'seed', head = ' Seed Type ' },
            { id = 'bonus', head = ' Bonus' } }, rows = rows })
end

return p

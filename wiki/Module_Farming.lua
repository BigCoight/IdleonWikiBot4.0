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
            name = '[[File:Farm_Seed_' .. T.name(one.name) .. '.gif]]<br>' .. name,
            evolve = T.chance(one.evolve), crops = T.amount(one.crops), note = '',
        } }
    end
    return T.draw(frame, { name = 'seeds', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'name', head = 'Name' }, { id = 'evolve', head = 'Base Evolution Chance' },
            { id = 'crops', head = 'Available Crops Amount' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

function p.landRanks(frame)
    local rows = {}
    for _, one in ipairs(data.landRanks) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Land Rank Icon Rank ' .. string.format('%.0f', one.rank) .. '.png]]',
            rank = T.amount(one.rank), name = one.name, value = T.amount(one.value),
            -- The value is not a per-level step (the game scales it by the plot's
            -- rank), so the text's mark stays X; the Value column holds the number.
            bonus = T.text(one.text),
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
            name = one.name, seed = T.name(one.seed), bonus = T.text(one.text),
        } }
    end
    return T.draw(frame, { name = 'stickers', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'name', head = ' Sticker ' }, { id = 'seed', head = ' Seed Type ' },
            { id = 'bonus', head = ' Bonus' } }, rows = rows })
end

return p

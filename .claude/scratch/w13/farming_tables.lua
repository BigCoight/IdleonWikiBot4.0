function p.stickers(frame)
    local rows = {}
    for _, one in ipairs(data.stickers) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:' .. one.image .. '|40px|link=]]',
            -- { is the bonus per sticker owned, } that as a multiplier (the game's StickerBonus).
            name = one.name, seed = T.name(one.seed), bonus = T.text(one.text, {
                ['{'] = '{' .. figure(one.perSticker) .. ' per sticker}',
                ['}'] = '(1 + {' .. figure(one.perSticker / 100) .. ' per sticker})' }),
        } }
    end
    -- The event-shop upgrades the Sticker Depot draws after the farmed stickers.
    -- The game counts them in no sticker total.
    for _, one in ipairs(data.eventStickers or {}) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:' .. one.image .. '|40px|link=]]',
            name = one.name, seed = '[[Event Shop]]',
            bonus = T.text(one.text) .. '<br><small>Not counted in Total Stickers</small>',
        } }
    end
    return T.draw(frame, { name = 'stickers', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Image ' }, { id = 'name', head = ' Sticker ' },
            { id = 'seed', head = ' Seed Type ' }, { id = 'bonus', head = ' Bonus' } }, rows = rows })
end

-- A growing time as the game writes one: 1D 2H 3M 4S, an empty part left out.
local function duration(seconds)
    local out, left = {}, math.floor(seconds)
    for _, part in ipairs({ { 86400, 'D' }, { 3600, 'H' }, { 60, 'M' }, { 1, 'S' } }) do
        local count = math.floor(left / part[1])
        left = left - count * part[1]
        if count > 0 then out[#out + 1] = count .. part[2] end
    end
    return table.concat(out, ' ')
end

-- Every crop, one tab per seed. The game names no crop: a crop is its picture
-- and its place in its seed (Basic 1), and the wiki's name for it is a note,
-- {{TableNote|crops|<crop id>|crop=Apple}}. Evolution chance, time and EXP are
-- the game's, before bonuses; a seed's last crop does not evolve.
function p.crops(frame)
    local notes = reader()
    local order, by = {}, {}
    for _, one in ipairs(data.crops) do
        if not by[one.seed] then
            by[one.seed] = {}
            order[#order + 1] = one.seed
        end
        local note = notes.get('crops', one.id)
        local name = (note and note.crop and note.crop ~= '') and note.crop
            or (T.name(one.seed) .. ' ' .. tostring(one.place + 1))
        local list = by[one.seed]
        list[#list + 1] = { key = tostring(one.id), cells = {
            name = '[[File:FarmCrop' .. tostring(one.id) .. '.png|40px|link=]] ' .. name,
            evolve = T.chance(one.evolve), time = duration(one.seconds), exp = T.amount(one.exp),
        } }
    end
    local tabs = {}
    for _, seed in ipairs(order) do
        tabs[#tabs + 1] = T.name(seed) .. '=' .. T.draw(frame, { name = 'crops', notes = notes,
            columns = { { id = 'name', head = 'Name' }, { id = 'evolve', head = 'Evo-Chance' },
                { id = 'time', head = 'Time to collect' }, { id = 'exp', head = 'Base Exp' } },
            rows = by[seed] })
    end
    return frame:extensionTag('tabber', table.concat(tabs, '\n|-|\n'))
end

return p

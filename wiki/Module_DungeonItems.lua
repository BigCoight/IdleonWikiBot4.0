-- Draws the dungeons' RNG items from the data IdleonWikiBot publishes.
--
-- The data lives at Module:DungeonItems/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Dungeon Items Notes (see Template:TableNote); the achievement and world
-- that unlock each item are among them.
--
-- p.items   one rarity's items (rarity=Common ... Legendary) as {{RNGItem}} boxes;
--           raw=1 returns the calls unexpanded

local data = mw.loadJsonData('Module:DungeonItems/data.json')
local T = require('Module:GameTable')

local p = {}

-- The box's parameters, in the order the calls write them. A TableNote argument
-- named after one replaces it.
local PARAMS = { 'name', 'desc', 'increment', 'rarity', 'maxlvl', 'achievement', 'world' }

function p.items(frame)
    local wanted = frame.args.rarity
    local notes = T.notes('Data:Dungeon Items Notes')
    local out = {}
    for _, one in ipairs(data.items) do
        if one.rarity == wanted then
            -- { is the item's value: its level-1 value and what each level adds,
            -- counted from level 1, computed by the item's own level box with its
            -- cost lines (the bot's formula).
            local value = require('Module:PerLevel').text({ kind = 'add', per = one.perLevel, base = one.base,
                offset = -1 })
            local values = {
                name = one.name,
                desc = T.levelGroup({ name = one.name, maxLevel = one.maxLevel, minLevel = 1,
                    body = T.text(one.text, { ['{'] = value }) .. (one.costFormula and
                        T.costs({ formula = one.costFormula, max = one.maxLevel, from = 1 }) or '') }),
                increment = T.text((one.levelText:gsub('^%s*Next Lv:%s*', '')), { ['{'] = string.format('%.10g', one.perLevel) }),
                rarity = one.rarity, maxlvl = string.format('%.0f', one.maxLevel),
            }
            local note = notes.get('items', one.name) or {}
            local call = { '{{RNGItem' }
            for _, param in ipairs(PARAMS) do
                local value = (note[param] and note[param] ~= '') and note[param] or values[param]
                if value then call[#call + 1] = param .. '=' .. value end
            end
            out[#out + 1] = table.concat(call, '|') .. '}}'
        end
    end
    -- Every rarity's page reads the one notes table: a note on another rarity's
    -- item is not a stray here.
    for _, one in ipairs(data.items) do notes.get('items', one.name) end
    for _, line in ipairs(notes.problems('items')) do out[#out + 1] = line end
    -- The gadget loads on pages in its category; a category inside an item's
    -- infobox is dropped, so it is added here, once.
    if #out > 0 then out[#out + 1] = '[[Category:Pages using gadget GameCalculator]]' end
    local text = table.concat(out, '\n')
    if frame.args.raw == '1' then return text end
    return frame:preprocess(text)
end

return p

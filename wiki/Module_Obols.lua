-- Draws the obol altar's slots and the obol tiers from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Obols/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This module
-- is safe to edit -- it is presentation.
--
-- p.slots       one tab's slots (tab=personal or family), a row of the table
--               per row of the altar: each slot's level and shape
-- p.combining   each tier that combines: the chance it succeeds and loses the
--               obols, and what combining two costs
-- p.fragmenting each tier: the fragments an obol breaks into, without and with
--               the achievement

local data = mw.loadJsonData('Module:Obols/data.json')
local T = require('Module:GameTable')

local p = {}

local CAPTIONS = { personal = 'Personal Obol Level Reqs', family = 'Family Obol Level Reqs' }

function p.slots(frame)
    local tab = frame.args.tab or 'personal'
    local rows = data.slots[tab]
    if not rows then
        return '<span class="error">Module:Obols: tab=' .. mw.text.nowiki(tab) .. ' is not personal or family</span>'
    end
    local out = { '{| class="wikitable" style="text-align:center; min-width:45%;"',
        '! style="text-align:center" | ' .. CAPTIONS[tab] }
    for _, row in ipairs(rows) do
        local cells = {}
        for _, slot in ipairs(row) do
            cells[#cells + 1] = "'''" .. string.format('%d', slot.level) .. "'''<br>" .. slot.shape
        end
        out[#out + 1] = '|-'
        out[#out + 1] = '|style="padding:0.4em 0;"|'
        out[#out + 1] = '{| style="width:100%"'
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. table.concat(cells, '||')
        out[#out + 1] = '|}'
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

local function percent(value)
    return T.chance(value)
end

function p.combining(frame)
    local heads, success, loss, fragments, coins = { '' }, { 'Success' }, { 'Lost Obol' }, { 'Frag. Cost' }, { 'Gold Cost' }
    for _, tier in ipairs(data.tiers) do
        if tier.combines then
            heads[#heads + 1] = tier.name
            success[#success + 1] = percent(tier.success)
            loss[#loss + 1] = tier.loss > 0 and percent(tier.loss) or '0%'
            fragments[#fragments + 1] = T.amount(tier.fragmentCost)
            coins[#coins + 1] = '{{Coindisplay|' .. string.format('%d', tier.coinCost) .. '}}'
        end
    end
    local out = { '{| class="wikitable"', '! ' .. table.concat(heads, ' !! ') }
    for _, row in ipairs({ success, loss, fragments, coins }) do
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. table.concat(row, '||')
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

function p.fragmenting(frame)
    local rows = {}
    for _, tier in ipairs(data.tiers) do
        rows[#rows + 1] = { key = tier.name, cells = {
            tier = tier.name, base = T.amount(tier.fragments), achievement = T.amount(tier.fragmentsWithAchievement),
        } }
    end
    return T.draw(frame, { rows = rows, columns = { { id = 'tier', head = 'Tier' },
        { id = 'base', head = 'Base Fragments' }, { id = 'achievement', head = 'Fragments w/ Achievement' } } })
end

return p

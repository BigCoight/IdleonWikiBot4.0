-- Draws every area's portal requirements from the data IdleonWikiBot publishes.
--
-- The data lives at Module:PortalRequirements/data.json and is written by the
-- bot from the game's own lists and scenes. Do not edit that page: the next run
-- replaces it. This module is safe to edit -- it is presentation, through the
-- page's own Template:PortalRequirementsTable/head and /row. The wiki's own
-- names live on Data:Portal Requirements Notes (see Template:TableNote): a
-- target the wiki names otherwise ("Plat" is "Platinum Node").
--
-- p.world   one world's tables (world=<the game's world name>): its monster
--           areas, then each skill's areas, each area with its targets, how
--           many monsters it holds and the kills each exit asks for

local data = mw.loadJsonData('Module:PortalRequirements/data.json')
local T = require('Module:GameTable')

local p = {}

-- The table each kind of area goes in, in order, and the skill a skilling
-- table's rows name.
local KINDS = {
    { kind = 'FIGHTING', title = 'Monster areas' },
    { kind = 'MINING', title = 'Mining areas', skill = 'Mining' },
    { kind = 'CHOPPIN', title = 'Choppin areas', skill = 'Choppin' },
    { kind = 'FISHING', title = 'Fishing areas', skill = 'Fishing' },
    { kind = 'CATCHING', title = 'Catching areas', skill = 'Catching' },
    { kind = 'SPELUNKING', title = 'Spelunking areas', skill = 'Spelunking' },
}

local function figure(value)
    return string.format('%.10g', value)
end

function p.world(frame)
    local world = frame.args.world or ''
    local notes = T.notes('Data:Portal Requirements Notes')
    local out = {}
    for _, group in ipairs(KINDS) do
        local rows = {}
        for _, area in ipairs(data.areas) do
            if area.world == world and area.kind == group.kind then
                local targets, reqs, leads = {}, {}, {}
                for _, target in ipairs(area.targets) do
                    targets[#targets + 1] = (notes.get('targets', target) or {}).name or target
                end
                for _, way in ipairs(area.exits) do
                    reqs[#reqs + 1] = figure(way.kills)
                    leads[#leads + 1] = way.to or 'NULL'
                end
                local call = { '{{PortalRequirementsTable/row', '|area=' .. area.name,
                    '|targets=' .. table.concat(targets, ',') }
                if group.skill then
                    call[#call + 1] = '|skillname=' .. group.skill
                elseif area.amount then
                    call[#call + 1] = '|mobAmount=' .. figure(area.amount)
                end
                if #reqs > 0 then
                    call[#call + 1] = '|portalreqs=' .. table.concat(reqs, ',')
                    call[#call + 1] = '|portalareas=' .. table.concat(leads, ',')
                end
                rows[#rows + 1] = table.concat(call, '\n') .. '}}'
            end
        end
        if #rows > 0 then
            out[#out + 1] = '{{PortalRequirementsTable/head|title=' .. group.title .. '|collapsed=' ..
                (frame.args.collapsed or '') .. '}}\n' .. table.concat(rows, '\n') .. '\n|}'
        end
    end
    if #out == 0 then
        return '<span class="error">Module:PortalRequirements: world=' .. mw.text.nowiki(world) .. ' has no areas</span>'
    end
    return frame:preprocess(table.concat(out, '\n'))
end

return p

-- Draws Weekly Battles' boss boxes and UI skins from the data IdleonWikiBot publishes.
--
-- The data lives at Module:WeeklyBattles/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live
-- on Data:Weekly Battles Notes (see Template:TableNote).
--
-- The tasks, actions, Trophies and items are declared on the data page and
-- drawn by Module:GameTable (#invoke:GameTable|table|WeeklyBattles|<table>).
-- These two stay here, being no table rows:
-- p.bosses  every boss as its {{WeeklyBoss}} box, one tab each (a tabber)
-- p.ui      the shop's UI skins, {{UI/row}} each, under {{UI/header}}

local data = mw.loadJsonData('Module:WeeklyBattles/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Weekly Battles Notes')
    return notes
end

-- {{WeeklyBoss/Req}}'s keys, by the task's place in the game's list from 0:
-- a to w, then y and z. The template has no x; its keys name the Req Icon pictures.
local REQUIREMENT_KEYS = 'abcdefghijklmnopqrstuvwyz'

--- Every boss as its {{WeeklyBoss}} box, one tab each.
function p.bosses(frame)
    local tabs = {}
    for _, one in ipairs(data.bosses) do
        local requires = {}
        for _, at in ipairs(one.requires) do
            requires[#requires + 1] = '{{WeeklyBoss/Req|' .. REQUIREMENT_KEYS:sub(at + 1, at + 1) .. '}}'
        end
        tabs[#tabs + 1] = one.name .. '={{WeeklyBoss|name=' .. one.name .. '\n|requirements=' ..
            -- Plain figures: the box computes each difficulty's health from them.
            table.concat(requires) .. '\n|health=' .. string.format('%.10g', one.health) .. '\n|healthmulti=' ..
            string.format('%.10g', one.healthMulti) .. '\n}}'
    end
    return frame:extensionTag('tabber', '|-|' .. table.concat(tabs, '\n|-|'))
end

--- The shop's UI skins, each with its preview on hover ({{UI/row}}). A row
--- the game does not sell is the wiki's: a note `ui|before <name>|raw=`.
function p.ui(frame)
    local out = { '{{UI/header}}' }
    local notes = reader()
    for _, one in ipairs(data.shop) do
        if one.section == 'UI' then
            local before = notes.get('ui', 'before ' .. one.name)
            if before and before.raw and before.raw ~= '' then out[#out + 1] = before.raw end
            out[#out + 1] = '{{UI/row|' .. one.name .. '|' .. T.amount(one.cost) .. '}}'
        end
    end
    out[#out + 1] = '|}'
    for _, line in ipairs(notes.problems('ui')) do out[#out + 1] = line end
    return frame:preprocess(table.concat(out, '\n'))
end

return p
-- Draws a trap's box types on its item page, through Module:GameTable, from the
-- data IdleonWikiBot publishes.
--
-- The data lives at Module:Trapping/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- The Trapping page's box types (boxes) and a trap's (trap, item=<internal
-- name>) are declared on the data page and drawn by Module:GameTable. These
-- stay here, Module:ItemSections reading them on every item page:
-- p.forItem(item)  a trap's table for its item page; nil for an item that is no trap
-- p.item           the same, {{#invoke:Trapping|item|item=<internal name>}}

local data = mw.loadJsonData('Module:Trapping/data.json')

local p = {}

--- The table for a trap item's page, or nil for an item that is no trap: the box
--- types it can choose, 1 to its own, and a line saying whether it adds its own.
function p.forItem(item, frame)
    if not data.traps[item] then return nil end
    frame = frame or mw.getCurrentFrame()
    return require('Module:GameTable').table(frame:newChild { title = 'Module:GameTable',
        args = { 'Trapping', 'trap', item = item, caption = 'Trap Data' } })
end

--- {{#invoke:Trapping|item|item=<internal name>}}: p.forItem, for a page.
function p.item(frame)
    return p.forItem(frame.args.item or frame.args[1] or '', frame) or ''
end

return p

-- Draws the Laboratory's mainframe board from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Laboratory/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- The nodes, jewels and chips are declared on the data page and drawn by
-- Module:GameTable (#invoke:GameTable|table|Laboratory|<table>). This stays
-- here, being a picture laid out by position, not table rows:
-- p.board   the mainframe board: every node and jewel at its place, named on
--           hover and linking to its row, with the fixed connection ranges and
--           the ring the screen draws

local data = mw.loadJsonData('Module:Laboratory/data.json')

local p = {}

-- A ring centred on (x, y): `range` is its radius.
local function ring(root, x, y, range, border, title)
    root:tag('div')
        :attr('title', title)
        :css({ position = 'absolute', left = (x - range) .. 'px', top = (y - range) .. 'px',
               width = (2 * range) .. 'px', height = (2 * range) .. 'px', ['box-sizing'] = 'border-box',
               border = border, ['border-radius'] = '50%', ['z-index'] = 1 })
end

-- One node or jewel: its picture centred on (x, y), named on hover, linking to its row.
local function icon(root, one, half)
    root:tag('div')
        :css({ position = 'absolute', left = (one.x - half) .. 'px', top = (one.y - half) .. 'px',
               ['line-height'] = '0', ['z-index'] = 2 })
        :wikitext('[[File:' .. one.file .. '|link=Laboratory#' .. one.name .. '|' .. one.name .. ']]')
end

function p.board(frame)
    local board = data.board
    local root = mw.html.create('div')
        :css({ position = 'relative', width = board.width .. 'px', height = board.height .. 'px',
               ['max-width'] = 'none' })
    root:tag('span')
        :css({ position = 'absolute', left = '0px', top = '0px', ['z-index'] = 0 })
        :wikitext('[[File:' .. board.background .. '|' .. board.width .. 'x' .. board.height .. 'px|link=]]')
    root:tag('div')
        :attr('title', 'Prism')
        :css({ position = 'absolute', left = board.prism.x .. 'px', top = board.prism.y .. 'px',
               ['line-height'] = '0', ['z-index'] = 2 })
        :wikitext('[[File:' .. board.prism.file .. '|link=|Prism]]')
    for _, list in ipairs({ { data.board.nodes, board.nodeHalf }, { data.board.jewels, board.jewelHalf } }) do
        for _, one in ipairs(list[1]) do
            -- A fixed connection range, the same whatever bonuses connect further.
            if one.fixed then
                ring(root, one.x, one.y, one.range, '2px dashed rgba(255, 255, 255, 0.85)',
                    one.name .. ': connection range ' .. one.range .. ' px, fixed')
            end
            if one.name == board.ring.jewel then
                ring(root, one.x, one.y, board.ring.radius, board.ring.width .. 'px solid ' .. board.ring.colour,
                    one.name .. ': ' .. board.ring.radius .. ' px')
            end
            icon(root, one, list[2])
        end
    end
    return '<div style="overflow-x:auto; max-width:100%;">' .. tostring(root) .. '</div>'
end

return p
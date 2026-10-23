-- Module:Slab: every item the Slab lists, in the game's order, in tabs.
--
-- The tabs are drawn from the Slab's own rows (ItemData's SlabOrder, stored by
-- the item data pages), so a build that adds or removes an item moves the tab
-- labels and adds a tab with no edit; the tabs are Module:GameTable's.
--
-- Each cell is written here, styled by Template:Slab/styles.css: the page draws
-- every item, and a cell with its styles inline (Template:SlabGrid/Cell) would
-- take the page past the wiki's 2 MB include size.
--
-- {{#invoke:Slab|tabs}}          tabs of 500 items
-- {{#invoke:Slab|tabs|per=400}}  tabs of another size

local T = require('Module:GameTable')

local p = {}

local function cell(one)
	local name = one.Name or ''
	return '<div class="slab-cell"><span class="slab-pos">' .. (one.Position or '') .. '</span>[[File:' .. name ..
		'.png|48px|link=' .. name .. ']]<small>[[' .. name .. ']]</small></div>'
end

function p.tabs(frame)
	local per = tonumber(frame.args.per) or 500
	local rows = mw.ext.cargo.query('ItemData', 'Name,SlabOrder=Position',
		{ where = 'SlabOrder >= 1', orderBy = 'SlabOrder', limit = 10000 })
	local tabs = {}
	for first = 1, #rows, per do
		local cells = {}
		for at = first, math.min(first + per - 1, #rows) do cells[#cells + 1] = cell(rows[at]) end
		local last = rows[math.min(first + per - 1, #rows)].Position
		tabs[#tabs + 1] = { name = rows[first].Position .. '–' .. last,
			body = '<div class="slab-grid">' .. table.concat(cells) .. '</div>' }
	end
	return frame:extensionTag('templatestyles', '', { src = 'Template:Slab/styles.css' }) .. T.tabs(frame, { tabs = tabs })
end

return p
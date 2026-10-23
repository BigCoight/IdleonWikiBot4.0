-- Module:Slab: every item the Slab lists, in the game's order, in tabs.
--
-- The tabs are drawn from the Slab's own rows (ItemData's SlabOrder, stored by
-- the item data pages), so a build that adds or removes an item moves the tab
-- labels and adds a tab with no edit. Each cell is Template:SlabGrid/Cell.
--
-- {{#invoke:Slab|tabs}}          tabs of 500 items
-- {{#invoke:Slab|tabs|per=400}}  tabs of another size

local p = {}

local function last_position()
	local got = mw.ext.cargo.query('ItemData', 'MAX(SlabOrder)=last', { where = 'SlabOrder >= 1' })
	return tonumber(got[1] and got[1].last) or 0
end

function p.tabs(frame)
	local per = tonumber(frame.args.per) or 500
	local last = last_position()
	local labels = {}
	for first = 1, last, per do
		labels[#labels + 1] = { first = first, to = math.min(first + per - 1, last) }
	end
	local names = {}
	for i, one in ipairs(labels) do
		one.text = one.first .. '–' .. one.to
		names[i] = one.text
	end
	local out = { '{{Tab Box|' .. table.concat(names, '|') .. '}}' }
	for _, one in ipairs(labels) do
		out[#out + 1] = '{{Tab Box/Tab|' .. one.text .. '}}'
		out[#out + 1] = '<div style="text-align:center">'
		out[#out + 1] = '{{#cargo_query:tables=ItemData|fields=Name,SlabOrder=Position'
			.. '|where=SlabOrder >= ' .. one.first .. ' AND SlabOrder <= ' .. one.to
			.. '|order by=SlabOrder|format=template|template=SlabGrid/Cell|named args=yes'
			.. '|limit=' .. per .. '|more results text=}}'
		out[#out + 1] = '</div>'
	end
	out[#out + 1] = '{{Tab Box/End}}'
	return frame:preprocess(table.concat(out, '\n'))
end

return p
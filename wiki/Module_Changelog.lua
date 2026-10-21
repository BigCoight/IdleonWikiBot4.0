-- Draws one build's changelog from Module:Changelog/<build>/data.json, written
-- by the bot. The data nests area -> system -> subsystem -> table (one table of
-- the game's data) -> row. The page draws, in order:
--   * what the build brings: a card per new system and per new table;
--   * the contents: areas in columns, each listing its systems with their counts;
--   * each area holding its systems, each system its tables and subsystems, and
--     in each table the changed rows beside the new ones, with the removed rows
--     struck through under the changed.
-- A level holding one thing only is one fold named by its path
-- (Sailing › Artifacts); a table alone in its place takes the place's name.
-- Every row the data page holds is drawn; a system starts folded.
--
-- Called from Changelog/<build> as {{#invoke:Changelog|build|<build>}}.
-- A cell is wikitext (a drawn item, a number through Numdisplay), so the whole
-- output is preprocessed once.

local p = {}

local STYLES = 'Template:Changelog/styles.css'

-- A row's picture, where the data page names a file the wiki holds.
local PICTURE = '[[File:%s|32px|link=]]'

local PATH = ' › '

-- mw.loadJsonData returns a read-only proxy whose # is 0.
local function count(list)
	local n = 0
	if list then
		for _ in ipairs(list) do
			n = n + 1
		end
	end
	return n
end

local function counted(new, changed, removed)
	local parts = {}
	if new > 0 then table.insert(parts, new .. ' new') end
	if changed > 0 then table.insert(parts, changed .. ' changed') end
	if removed > 0 then table.insert(parts, removed .. ' removed') end
	return table.concat(parts, ' · ')
end

local function tables_said(n)
	return n == 1 and '1 table' or n .. ' tables'
end

-- What a system or subsystem holds, in order: its own tables, then its subsystems.
local function children(node)
	local out = {}
	for _, one in ipairs(node.tables or {}) do
		table.insert(out, { table = one })
	end
	for _, one in ipairs(node.subsystems or {}) do
		table.insert(out, { node = one })
	end
	return out
end

-- New, changed and removed rows, and the tables, under a table or a node.
local function tally(item)
	if item.table then
		local one = item.table
		return count(one.new), count(one.changed), count(one.removed), 1
	end
	local new, changed, removed, tables = 0, 0, 0, 0
	for _, kid in ipairs(children(item.node)) do
		local a, c, r, t = tally(kid)
		new, changed, removed, tables = new + a, changed + c, removed + r, tables + t
	end
	return new, changed, removed, tables
end

local function cell(text)
	return (tostring(text):gsub('\n', '<br>'))
end

local function field(parent, one, side)
	local line = parent:tag('div'):addClass('cl-field')
	line:tag('span'):addClass('cl-label'):wikitext(one.label)
	if one.note then
		line:addClass('cl-note')
		return
	end
	if one.inside then
		local inside = line:tag('div'):addClass('cl-inside')
		for _, nested in ipairs(one.inside) do
			field(inside, nested, side)
		end
		return
	end
	if one.before and side ~= 'new' then
		line:wikitext(' '):tag('s'):addClass('cl-before'):wikitext(cell(one.before))
	end
	if one.after and side ~= 'removed' then
		if one.before and side == 'changed' then
			line:wikitext(' → ')
		else
			line:wikitext(' ')
		end
		line:tag('span'):addClass('cl-after'):wikitext(cell(one.after))
	end
end

local function badge(parent, text)
	parent:tag('span'):addClass('cl-badge'):wikitext(text)
end

-- A row's tag says it is new only inside a table that was already there: in a
-- table the build brings, every row is new and the table's badge says so.
local function rows(parent, list, side, heading, tagged)
	local n = count(list)
	if n == 0 then
		return
	end
	local head = parent:tag('div'):addClass('cl-col-head'):addClass('cl-col-' .. side)
	head:wikitext(heading .. ' '):tag('span'):addClass('cl-count'):wikitext(n)
	for _, row in ipairs(list) do
		local box = parent:tag('div'):addClass('cl-row'):addClass('cl-' .. side)
		local name = box:tag('div'):addClass('cl-name')
		if row.picture then
			name:tag('span'):addClass('cl-picture'):wikitext(string.format(PICTURE, row.picture))
		end
		if side == 'removed' then
			name:tag('s'):wikitext(row.name)
		else
			name:tag('span'):wikitext(row.name)
		end
		if tagged then
			badge(name, 'NEW')
		end
		for _, one in ipairs(row.fields) do
			field(box, one, side)
		end
	end
end

local function anchor(text)
	return 'cl-' .. mw.uri.anchorEncode(text)
end

-- Where a fold is linked to: a table by its full name, a system or subsystem by
-- its area and name, so a system and a table of one name do not share an id.
local function id_of(area, item)
	if item.table then
		return anchor(item.table.table)
	end
	return anchor(area .. ' ' .. item.node.name)
end

-- A fold's head: its name, the badge for what the build brings, its counts.
-- ``ids`` are the anchors of the levels it stands for; the first is its own.
local function fold(parent, ids, title, said, counts, level)
	local box = parent:tag('div'):addClass('cl-fold cl-' .. level .. ' mw-collapsible mw-collapsed'):attr('id', ids[1])
	if said then
		box:addClass('cl-arrived')
	end
	for at = 2, #ids do
		box:tag('span'):attr('id', ids[at])
	end
	local head = box:tag('div'):addClass('cl-head mw-collapsible-toggle')
	head:wikitext(title .. ' ')
	if said then
		badge(head, said)
	end
	head:tag('span'):addClass('cl-count'):wikitext(counts)
	return box:tag('div'):addClass('mw-collapsible-content')
end

-- A table's rows: changed and removed on the left, new on the right.
local function columns(parent, one)
	local new, changed, removed = count(one.new), count(one.changed), count(one.removed)
	local cols = parent:tag('div'):addClass('cl-cols')
	-- A table with rows on one side only gives that side the whole width.
	if new == 0 or changed + removed == 0 then
		cols:addClass('cl-one')
	end
	if changed + removed > 0 then
		local left = cols:tag('div'):addClass('cl-col')
		rows(left, one.changed, 'changed', 'Changed')
		rows(left, one.removed, 'removed', 'Removed')
	end
	if new > 0 then
		rows(cols:tag('div'):addClass('cl-col'), one.new, 'new', 'New', not one.arrived)
	end
end

local function level_of(item, top)
	if item.table then
		return 'table'
	end
	return top and 'system' or 'subsystem'
end

-- What the build brings, said once: on the highest level it is true of.
local function brought(item, parent_arrived, level)
	local arrived = item.table and item.table.arrived or item.node and item.node.arrived
	if not arrived or parent_arrived then
		return nil
	end
	if level == 'table' then
		return 'NEW TABLE'
	end
	return level == 'system' and 'NEW SYSTEM' or 'NEW'
end

-- A system, a subsystem or a table under its title. A level holding one thing
-- only hands its title, badge and anchor down instead of drawing a fold.
local function draw(parent, area, item, title, parent_arrived, level, said, ids)
	said = said or brought(item, parent_arrived, level)
	ids = ids or {}
	table.insert(ids, id_of(area, item))
	local arrived = parent_arrived or said ~= nil
	if item.node then
		local kids = children(item.node)
		if #kids == 1 then
			local kid = kids[1]
			local deeper = kid.node and (title .. PATH .. kid.node.name) or title
			local below = level_of(kid, false)
			return draw(parent, area, kid, deeper, arrived, below, said or brought(kid, arrived, below), ids)
		end
	end
	local new, changed, removed, tables = tally(item)
	local counts = counted(new, changed, removed)
	if item.table then
		columns(fold(parent, ids, title, said, counts, level), item.table)
		return
	end
	local content = fold(parent, ids, title, said, tables_said(tables) .. ' · ' .. counts, level)
	for _, kid in ipairs(children(item.node)) do
		draw(content, area, kid, kid.table and kid.table.name or kid.node.name, arrived, level_of(kid, false))
	end
end

-- Every new system and every new table or subsystem in a system that was
-- there, for the cards at the top.
local function arrivals(area, item, parent_arrived, found, level)
	local said = brought(item, parent_arrived, level)
	if said then
		local name = item.table and item.table.table or item.node.name
		table.insert(found, { area = area, id = id_of(area, item), name = name, item = item, said = said })
		return
	end
	if item.node then
		for _, kid in ipairs(children(item.node)) do
			arrivals(area, kid, parent_arrived, found, level_of(kid, false))
		end
	end
end

-- The contents at the top of the page: areas in newspaper columns, each a list
-- of its systems with their counts.
local function contents(picker, index)
	picker:addClass('cl-columns')
	for _, area in ipairs(index) do
		local block = picker:tag('div'):addClass('cl-column-area')
		block:tag('div'):addClass('cl-group-head'):wikitext('[[#' .. area.id .. '|' .. area.name .. ']]')
		for _, one in ipairs(area.systems) do
			local line = block:tag('div'):addClass('cl-line')
			local name = line:tag('span'):addClass('cl-line-name')
			name:wikitext('[[#' .. one.id .. '|' .. one.name .. ']]')
			if one.arrived then
				badge(name, 'NEW')
			end
			line:tag('span'):addClass('cl-count'):wikitext(counted(one.new, one.changed, one.removed))
		end
	end
end

function p.build(frame)
	local build = mw.text.trim(frame.args[1] or '')
	local data = mw.loadJsonData('Module:Changelog/' .. build .. '/data.json')
	local root = mw.html.create('div'):addClass('cl-page')
	root:tag('p'):wikitext('What the game changed from ' .. data.old .. ' to ' .. data.new .. '.')
	local news = root:tag('div'):addClass('cl-arrivals')
	local picker = root:tag('div'):addClass('cl-picker')
	local found = {}
	local index = {}
	for _, area in ipairs(data.areas) do
		local id = anchor(area.name)
		local box = root:tag('div'):addClass('cl-area mw-collapsible'):attr('id', id)
		local head = box:tag('div'):addClass('cl-head mw-collapsible-toggle')
		local content = box:tag('div'):addClass('mw-collapsible-content')
		local listed = { name = area.name, id = id, systems = {}, new = 0, changed = 0, removed = 0 }
		local tables = 0
		for _, system in ipairs(area.systems) do
			local item = { node = system }
			if system.name == area.name then
				-- A system named as its area (Items, Cards) is the area itself.
				for _, kid in ipairs(children(system)) do
					draw(content, area.name, kid, kid.table and kid.table.name or kid.node.name, false, level_of(kid, true))
				end
			else
				draw(content, area.name, item, system.name, false, 'system')
			end
			arrivals(area.name, item, false, found, 'system')
			local a, c, r, t = tally(item)
			listed.new, listed.changed, listed.removed, tables = listed.new + a, listed.changed + c, listed.removed + r, tables + t
			table.insert(listed.systems, {
				name = system.name, id = id_of(area.name, item), arrived = system.arrived,
				new = a, changed = c, removed = r,
			})
		end
		table.insert(index, listed)
		head:wikitext(area.name .. ' ')
		local systems = count(area.systems)
		local said = (systems == 1 and '1 system' or systems .. ' systems') .. ' · ' .. tables_said(tables)
		head:tag('span'):addClass('cl-count'):wikitext(said .. ' · ' .. counted(listed.new, listed.changed, listed.removed))
	end
	contents(picker, index)
	if #found > 0 then
		news:tag('div'):addClass('cl-arrivals-head'):wikitext('New on this build')
		for _, one in ipairs(found) do
			local card = news:tag('div'):addClass('cl-card cl-card-arrived')
			card:wikitext('[[#' .. one.id .. '|' .. one.name .. ']]')
			badge(card, one.said)
			card:tag('div'):addClass('cl-count'):wikitext(one.area .. ' · ' .. counted(tally(one.item)))
		end
	end
	local styles = frame:extensionTag('templatestyles', '', { src = STYLES })
	return styles .. frame:preprocess(tostring(root))
end

-- The History footer: at the foot of an entity's or a system's page, every build
-- that changed it, the newest open and the older folded, every changed field
-- before -> after. Module:Changelog/history/data.json names, for each page title,
-- the system slices it reads (Module:Changelog/history/<area>/<system>/data.json)
-- and the rows it draws from each: every row on a system page, on an entity page
-- its own rows and the rows naming it. New rows and new tables are one line each,
-- linked to the build's changelog. Called by Template:History; |page= draws
-- another page's history.

local HISTORY = 'Module:Changelog/history'

-- Lists the names of rows in one line, linked to the build's changelog.
local function names_of(list)
	local out = {}
	for _, row in ipairs(list or {}) do
		table.insert(out, row.name)
	end
	return table.concat(out, ', ')
end

-- Whether a text names ``title`` through a display template ({{ItemDisplay|X}}).
local function names(text, title)
	text = tostring(text or '')
	return text:find('|' .. title .. '}}', 1, true) ~= nil or text:find('|' .. title .. '|', 1, true) ~= nil
end

-- The fields of a row that name ``title``, keeping the fields they sit in.
local function naming(fields, title)
	local out = {}
	for _, one in ipairs(fields or {}) do
		if one.inside then
			local inside = naming(one.inside, title)
			if #inside > 0 then
				table.insert(out, { label = one.label, inside = inside })
			end
		elseif names(one.before, title) or names(one.after, title) then
			table.insert(out, one)
		end
	end
	return out
end

-- A table's rows the page draws: all of them, or those ``keep`` names. With
-- ``only_naming``, a row reached because it names ``title`` keeps only the
-- fields naming it.
local function picked(one, keep, title, only_naming)
	if not keep then
		return one
	end
	local out, any = { name = one.name, table = one.table, place = one.place, arrived = one.arrived }, false
	for _, kind in ipairs({ 'changed', 'new', 'removed' }) do
		for _, row in ipairs(one[kind] or {}) do
			local how = keep[one.repository .. '|' .. row.key]
			if how and only_naming and how == 'named' and kind == 'changed' then
				local fields = naming(row.fields, title)
				row = #fields > 0 and { name = row.name, key = row.key, picture = row.picture, fields = fields } or nil
			end
			if how and row then
				out[kind] = out[kind] or {}
				table.insert(out[kind], row)
				any = true
			end
		end
	end
	return any and out or nil
end

-- A table's name under its place: its subsystem first where it has one.
local function table_title(one, system, whole)
	local parts = {}
	if not whole then
		table.insert(parts, system)
	end
	for at = 3, count(one.place) do
		table.insert(parts, one.place[at])
	end
	if one.name ~= parts[#parts] then
		table.insert(parts, one.name)
	end
	return table.concat(parts, PATH)
end

local function history_table(parent, found, build)
	local one = found.table
	local link = '[[Changelog/' .. build .. '#' .. anchor(one.table) .. '|'
	local box = parent:tag('div'):addClass('cl-history-table')
	local head = box:tag('div'):addClass('cl-col-head')
	head:wikitext(table_title(one, found.system, found.whole) .. ' ')
	local new, changed, removed = count(one.new), count(one.changed), count(one.removed)
	if one.arrived and found.whole then
		badge(head, 'NEW TABLE')
		box:tag('div'):addClass('cl-field'):wikitext(link .. new .. (new == 1 and ' row' or ' rows') .. ' added]]')
		return
	end
	head:tag('span'):addClass('cl-count'):wikitext(counted(new, changed, removed))
	rows(box, one.changed, 'changed', 'Changed')
	if removed > 0 then
		box:tag('div'):addClass('cl-field cl-removed-line'):wikitext('Removed: <s>' .. names_of(one.removed) .. '</s>')
	end
	if new > 0 then
		local said = found.whole and (new .. (new == 1 and ' row' or ' rows') .. ' added') or ('Added: ' .. names_of(one.new))
		box:tag('div'):addClass('cl-field cl-new-line'):wikitext(found.whole and (link .. said .. ']]') or said)
	end
end

function p.history(frame)
	local parent = frame:getParent()
	local title = mw.text.trim(frame.args.page or (parent and parent.args.page) or '')
	if title == '' then
		title = mw.title.getCurrentTitle().text
	end
	local only_naming = (frame.args.named or (parent and parent.args.named)) == 'fields'
	local index = mw.loadJsonData(HISTORY .. '/data.json')
	local entry = index.pages[title]
	if not entry then
		return ''
	end
	local by_build = {}
	for where, wanted in pairs(entry.slices) do
		local keep
		if wanted ~= true then
			keep = {}
			for _, one in ipairs(wanted) do
				keep[one[1] .. '|' .. one[2]] = one[3] or 'own'
			end
		end
		local data = mw.loadJsonData(HISTORY .. '/' .. where .. '/data.json')
		for _, b in ipairs(data.builds) do
			for _, one in ipairs(b.tables) do
				local drawn = picked(one, keep, title, only_naming)
				if drawn then
					by_build[b.build] = by_build[b.build] or {}
					table.insert(by_build[b.build], { table = drawn, system = data.system, whole = wanted == true })
				end
			end
		end
	end
	local root = mw.html.create('div'):addClass('cl-page cl-history')
	local first = true
	for _, build in ipairs(index.builds) do
		local found = by_build[build]
		if found then
			local new, changed, removed = 0, 0, 0
			for _, one in ipairs(found) do
				new, changed, removed = new + count(one.table.new), changed + count(one.table.changed), removed + count(one.table.removed)
			end
			local box = root:tag('div'):addClass('cl-fold cl-system mw-collapsible')
			if not first then
				box:addClass('mw-collapsed')
			end
			first = false
			local head = box:tag('div'):addClass('cl-head mw-collapsible-toggle')
			head:wikitext(build .. ' ')
			head:tag('span'):addClass('cl-count'):wikitext(counted(new, changed, removed))
			local content = box:tag('div'):addClass('mw-collapsible-content')
			for _, one in ipairs(found) do
				history_table(content, one, build)
			end
			content:tag('div'):addClass('cl-history-link'):wikitext('[[Changelog/' .. build .. '|Every change in ' .. build .. ']]')
		end
	end
	if entry.introduced then
		local said = entry.introduced
		if said ~= 'before 1.00' then
			said = '[[Changelog/' .. said .. '|' .. said .. ']]'
		end
		root:tag('div'):addClass('cl-introduced'):wikitext("'''Introduced:''' " .. said)
	end
	local styles = frame:extensionTag('templatestyles', '', { src = STYLES })
	return '\n== History ==\n' .. styles .. frame:preprocess(tostring(root))
end

return p

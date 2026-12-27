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
--
-- Entries editors add are {{Changelog}} calls on Data:Changelog <year> Notes, read
-- through Module:Notes and drawn at the bottom of the heading each names, with an
-- Editor tag. An entry's heading the build does not have is made: below the last one
-- found, or as an area of its own at the end of the page.
-- A cell is wikitext (a drawn item, a number through Numdisplay), so the whole
-- output is preprocessed once.

local p = {}

local STYLES = 'Template:Changelog/styles.css'

local Notes = require('Module:Notes')

-- The notes page holding the entries for the builds published in a year.
local NOTES_PAGE = 'Data:Changelog %s Notes'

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

-- A heading's own line, where it holds no table made by the game: its counts alone.
local function totals(tables, counts)
	return tables > 0 and tables_said(tables) .. ' · ' .. counts or counts
end

-- What a system, a subsystem or a table's foot holds, in order: its own tables, its
-- subsystems, then the entries editors added. A table's group no entry names is left out.
local function children(node)
	local out = {}
	for _, one in ipairs(node.tables or {}) do
		table.insert(out, { table = one })
	end
	for _, one in ipairs(node.subsystems or {}) do
		if not one.group or count(one.entries) + count(one.subsystems) > 0 then
			table.insert(out, { node = one })
		end
	end
	if count(node.entries) > 0 then
		table.insert(out, { entries = node.entries })
	end
	return out
end

-- What editors added below a table's rows.
local function foot(one)
	return { subsystems = one.subsystems, entries = one.entries }
end

-- New, changed and removed rows, and the tables, under a table or a node.
local function tally(item)
	local new, changed, removed, tables = 0, 0, 0, 0
	for _, one in ipairs(item.entries or {}) do
		new = new + (one.side == 'new' and 1 or 0)
		changed = changed + (one.side == 'changed' and 1 or 0)
		removed = removed + (one.side == 'removed' and 1 or 0)
	end
	local one = item.table
	if one then
		new, changed, removed, tables = count(one.new), count(one.changed), count(one.removed), 1
	end
	for _, kid in ipairs(children(one and foot(one) or item.node or {})) do
		local a, c, r, t = tally(kid)
		new, changed, removed, tables = new + a, changed + c, removed + r, tables + t
	end
	return new, changed, removed, tables
end

local function cell(text)
	return (tostring(text):gsub('\n', '<br>'))
end

-- A list's entries are keyed by their place in it (1, 2, 4); the place is the
-- game's bookkeeping, never shown.
local function positional(list)
	local any = false
	for _, one in ipairs(list) do
		if one.inside or not tostring(one.label or ''):match('^%d+$') then
			return false
		end
		any = true
	end
	return any
end

-- What happened to a list entry on a changed row, new first.
local KINDS = {
	{ 'Added', function(one) return one.after and not one.before end },
	{ 'Changed', function(one) return one.after and one.before end },
	{ 'Removed', function(one) return one.before and not one.after end },
}

local field

-- A list's entries without their places: on a changed row grouped as added,
-- changed and removed, each entry whole on both sides (a changed chance shows
-- the whole drop); on a new or removed row, listed.
local function entries(line, list, side)
	local inside = line:tag('div'):addClass('cl-inside')
	if side ~= 'changed' then
		for _, one in ipairs(list) do
			field(inside, { label = '', before = one.before, after = one.after }, side)
		end
		return
	end
	for _, kind in ipairs(KINDS) do
		local found = {}
		for _, one in ipairs(list) do
			if kind[2](one) then
				table.insert(found, one)
			end
		end
		if #found > 0 then
			local part = inside:tag('div'):addClass('cl-field cl-group')
			part:tag('span'):addClass('cl-label'):wikitext(kind[1])
			local box = part:tag('div'):addClass('cl-inside')
			for _, one in ipairs(found) do
				field(box, { label = '', before = one.before, after = one.after }, side)
			end
		end
	end
end

function field(parent, one, side)
	local line = parent:tag('div'):addClass('cl-field')
	line:tag('span'):addClass('cl-label'):wikitext(one.label)
	if one.note then
		line:addClass('cl-note')
		return
	end
	if one.inside and positional(one.inside) then
		line:addClass('cl-group')
		entries(line, one.inside, side)
		return
	end
	if one.inside then
		line:addClass('cl-group')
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

-- A row's box under its picture and name, and the name's own box.
local function named(parent, row, side)
	local box = parent:tag('div'):addClass('cl-row'):addClass('cl-' .. side)
	local name = box:tag('div'):addClass('cl-name')
	if row.picture then
		name:tag('span'):addClass('cl-picture'):wikitext(string.format(PICTURE, row.picture))
	end
	name:tag(side == 'removed' and 's' or 'span'):wikitext(row.name)
	return box, name
end

-- The entries editors added under one heading, in the order they are written.
local function added(parent, list)
	if count(list) == 0 then
		return
	end
	local col = parent:tag('div'):addClass('cl-cols cl-one'):tag('div'):addClass('cl-col')
	for _, one in ipairs(list) do
		local box, name = named(col, one, one.side)
		badge(name, 'Editor')
		field(box, { label = '', before = one.before, after = one.after }, one.side)
	end
end

-- A row's tag says it is new only inside a table that was already there: in a
-- table the build brings, every row is new and the table's badge says so.
-- ``wide``, where given, says which rows take a grid's whole width.
-- The rows one part of a table too large for one page draws: ``{ first, last }``,
-- or nil for every row. Set by p.build from its ``part`` argument.
local WINDOW = nil

-- Rows a part draws, a table at a time.
local PART_ROWS = 25

-- A page naming items more often than this links them by name, without their hover cards: a
-- card is some 4 KB of the 2 MB a page's templates may come to.
local HOVER_CARDS = 400

local function rows(parent, list, side, heading, tagged, wide)
	local n = count(list)
	if n == 0 then
		return
	end
	local head = parent:tag('div'):addClass('cl-col-head'):addClass('cl-col-' .. side)
	head:wikitext(heading .. ' '):tag('span'):addClass('cl-count'):wikitext(n)
	for at, row in ipairs(list) do
	if not WINDOW or (at >= WINDOW[1] and at <= WINDOW[2]) then
		local box, name = named(parent, row, side)
		if wide and wide(row) then
			box:css('grid-column', '1 / -1')
		end
		if tagged then
			badge(name, 'NEW')
		end
		for _, one in ipairs(row.fields) do
			field(box, one, side)
		end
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

-- A table's rows by the group each names (a bubble's cauldron), in the order the
-- groups first appear; a row naming none is under the table's own name. Nil where
-- the rows make one group only.
local function groups_of(one)
	local order, by = {}, {}
	for _, kind in ipairs({ 'changed', 'new', 'removed' }) do
		for _, row in ipairs(one[kind] or {}) do
			local name = row.group or one.name
			local group = by[name]
			if not group then
				group = { name = name, arrived = one.arrived }
				by[name] = group
				table.insert(order, group)
			end
			group[kind] = group[kind] or {}
			table.insert(group[kind], row)
		end
	end
	return #order > 1 and order or nil
end

local draw

-- What editors added below a table's rows: the headings they made, then the
-- entries. ``drawn`` names the groups already drawn with theirs.
local function draw_foot(parent, area, one, drawn)
	for _, kid in ipairs(children(foot(one))) do
		if kid.entries then
			added(parent, kid.entries)
		elseif not drawn[kid.node.name] then
			draw(parent, area, kid, kid.node.name, true, 'subsystem')
		end
	end
end

-- A table's rows: changed and removed on the left, new on the right; a table
-- whose rows fall into groups draws a fold per group. A part of a table too large
-- for one page counts its rows across the whole table, so it is never grouped.
local function columns(parent, area, one)
	local groups = not WINDOW and groups_of(one)
	if groups then
		local drawn = {}
		for _, group in ipairs(groups) do
			for _, kid in ipairs(one.subsystems or {}) do
				if kid.group and kid.name == group.name then
					group.subsystems, group.entries = kid.subsystems, kid.entries
				end
			end
			drawn[group.name] = true
			local counts = counted(tally({ table = group }))
			columns(fold(parent, { anchor(one.table .. ' ' .. group.name) }, group.name, nil, counts, 'table'), area, group)
		end
		draw_foot(parent, area, one, drawn)
		return
	end
	local new, changed, removed = count(one.new), count(one.changed), count(one.removed)
	if new + changed + removed == 0 then
		draw_foot(parent, area, one, {})
		return
	end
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
	draw_foot(parent, area, one, {})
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
function draw(parent, area, item, title, parent_arrived, level, said, ids)
	said = said or brought(item, parent_arrived, level)
	ids = ids or {}
	table.insert(ids, id_of(area, item))
	local arrived = parent_arrived or said ~= nil
	if item.node then
		local kids = children(item.node)
		if #kids == 1 and not kids[1].entries then
			local kid = kids[1]
			local deeper = kid.node and (title .. PATH .. kid.node.name) or title
			local below = level_of(kid, false)
			return draw(parent, area, kid, deeper, arrived, below, said or brought(kid, arrived, below), ids)
		end
	end
	local new, changed, removed, tables = tally(item)
	local counts = counted(new, changed, removed)
	if item.table then
		columns(fold(parent, ids, title, said, counts, level), area, item.table)
		return
	end
	local content = fold(parent, ids, title, said, totals(tables, counts), level)
	for _, kid in ipairs(children(item.node)) do
		if kid.entries then
			added(content, kid.entries)
		else
			draw(content, area, kid, kid.table and kid.table.name or kid.node.name, arrived, level_of(kid, false))
		end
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
-- of its systems with their counts. ``link`` turns an area and an anchor into
-- a link target: the page itself, or the area's own page on a split build.
local function contents(picker, index, link)
	picker:addClass('cl-columns')
	for _, area in ipairs(index) do
		local block = picker:tag('div'):addClass('cl-column-area')
		block:tag('div'):addClass('cl-group-head'):wikitext('[[' .. link(area.name, area.id) .. '|' .. area.name .. ']]')
		for _, one in ipairs(area.systems) do
			local line = block:tag('div'):addClass('cl-line')
			local name = line:tag('span'):addClass('cl-line-name')
			name:wikitext('[[' .. link(area.name, one.id) .. '|' .. one.name .. ']]')
			if one.arrived then
				badge(name, 'NEW')
			end
			line:tag('span'):addClass('cl-count'):wikitext(counted(one.new, one.changed, one.removed))
		end
	end
end

-- Every build page the bot has written, oldest first: Module:Changelog/builds.json.
local function listed()
	return mw.loadJsonData('Module:Changelog/builds.json').builds
end

-- A build's name as it is compared: an early build answers to both of its names,
-- EA1.91a and 0.1.91a.
local function same_name(build)
	return (mw.ustring.lower(mw.text.trim(build)):gsub('^ea%s*(%d+%.%d)', '0.%1'))
end

-- The year whose notes page holds a build's entries, or nil for a build the list
-- does not have. A build the list gives no day is of the year of the one before it.
local function year_of(version)
	local wanted, year = same_name(version), nil
	for _, one in ipairs(listed()) do
		year = one.date and one.date:sub(1, 4) or year
		if same_name(one.build) == wanted or one.was and same_name(one.was) == wanted then
			return year, one
		end
	end
	return nil
end

-- A system or subsystem that takes entries: a copy, the data page's own being read-only.
local function open_node(node)
	local out = { name = node.name, arrived = node.arrived, tables = {}, subsystems = {}, entries = {} }
	for _, one in ipairs(node.tables or {}) do
		local copy = { name = one.name, table = one.table, arrived = one.arrived,
			new = one.new, changed = one.changed, removed = one.removed, subsystems = {}, entries = {} }
		for _, group in ipairs(groups_of(one) or {}) do
			table.insert(copy.subsystems, { name = group.name, group = true, tables = {}, subsystems = {}, entries = {} })
		end
		table.insert(out.tables, copy)
	end
	for _, one in ipairs(node.subsystems or {}) do
		table.insert(out.subsystems, open_node(one))
	end
	return out
end

-- The headings directly below a place, as the page draws them: below the page its
-- areas, then every area's systems; below an area its systems, and the parts of a
-- system named as its area.
local function headings(place)
	local out = {}
	local function add(list)
		for _, one in ipairs(list or {}) do
			table.insert(out, one)
		end
	end
	add(place.areas)
	for _, area in ipairs(place.areas or { place }) do
		for _, system in ipairs(area.systems or {}) do
			if system.name ~= area.name then
				table.insert(out, system)
			elseif not place.areas then
				add(system.tables)
				add(system.subsystems)
			end
		end
	end
	add(place.tables)
	add(place.subsystems)
	return out
end

-- The heading a group starts with and what follows it, ignoring case. The longest
-- wins, so a heading that holds a comma is matched whole.
local function leading(group, found)
	local best, rest
	local lowered = mw.ustring.lower(group)
	for _, one in ipairs(found) do
		local name = mw.ustring.lower(one.name)
		local after = lowered:sub(1, #name) == name and group:sub(#name + 1):match('^%s*(.*)$')
		if after and (after == '' or after:sub(1, 1) == ',') and (not best or #name > #best.name) then
			best, rest = one, after:sub(2)
		end
	end
	return best, rest
end

-- A heading the build does not have, at the end of the place it belongs to.
local function make_heading(place, name)
	local one = { name = name, by_hand = true, tables = {}, subsystems = {}, entries = {} }
	if place.areas then
		one.systems = {}
	end
	table.insert(place.areas or place.systems or place.subsystems, one)
	return one
end

-- Puts one call at the bottom of the deepest heading its group names, making the
-- headings the build does not have.
local function put(page, args)
	local place, last = page, nil
	local rest = mw.text.trim(args.group or '')
	while rest ~= '' do
		local found, after = leading(rest, headings(place))
		if found then
			place, last = found, found.name
		else
			local name
			name, after = rest:match('^([^,]*),?(.*)$')
			name = mw.text.trim(name)
			if name ~= '' then
				place, last = make_heading(place, name), name
			end
		end
		rest = mw.text.trim(after)
	end
	if last then
		local before, after = args.before, args.after
		table.insert(place.entries, {
			name = args.what or last, before = before, after = after,
			side = before and after and 'changed' or after and 'new' or 'removed',
		})
	end
end

-- An argument left empty is one not given.
local function given(args)
	local out = {}
	for key, value in pairs(args) do
		if value ~= '' then
			out[key] = value
		end
	end
	return out
end

-- A build's areas with the entries of its year's notes page in them. The data page's
-- own ``year`` is used where it has one, so the page need not read the list of builds.
local function with_entries(data, build)
	local year, was = data.year, data.was
	if not year then
		local one
		year, one = year_of(build)
		was = one and one.was
	end
	local mine = {}
	for _, note in ipairs(year and Notes.read(NOTES_PAGE:format(year), 'Changelog').notes or {}) do
		local args = given(note.args)
		local names = args.version and same_name(args.version)
		if names and args.group and (args.before or args.after)
			and (names == same_name(build) or was and names == same_name(was)) then
			table.insert(mine, args)
		end
	end
	if #mine == 0 then
		return data.areas
	end
	local page = { areas = {} }
	for _, area in ipairs(data.areas) do
		local copy = { name = area.name, systems = {}, entries = {} }
		for _, system in ipairs(area.systems) do
			table.insert(copy.systems, open_node(system))
		end
		table.insert(page.areas, copy)
	end
	for _, args in ipairs(mine) do
		put(page, args)
	end
	return page.areas
end

-- A system or table with its rows left out: what editors added to it alone, or nil.
local function only_added(item)
	local one = item.table
	if one then
		local out = { table = { name = one.name, table = one.table, subsystems = one.subsystems, entries = one.entries } }
		return #children(foot(one)) > 0 and out or nil
	end
	local out = { name = item.node.name, tables = {}, subsystems = {}, entries = item.node.entries }
	for _, kid in ipairs(children(item.node)) do
		local kept = not kid.entries and only_added(kid)
		if kept then
			table.insert(kept.table and out.tables or out.subsystems, kept.table or kept.node)
		end
	end
	return #children(out) > 0 and { node = out } or nil
end

-- An area's parts when it is drawn a page each: its systems, or, for a system
-- named as its area (Items), that system's tables and subsystems. A heading editors
-- made has no page of its own.
local function units_of(area)
	local out = {}
	for _, system in ipairs(area.systems) do
		if system.by_hand then
			-- Drawn on the area's own page.
		elseif system.name == area.name then
			for _, kid in ipairs(children(system)) do
				table.insert(out, { name = kid.table and kid.table.name or kid.node.name, item = kid })
			end
		else
			table.insert(out, { name = system.name, item = { node = system } })
		end
	end
	return out
end

-- A build's page. A build too large for one page under the include cap is split:
--   ``areas=pages``: the contents and new-on-this-build cards, linking to each area's page;
--   ``area=<name>``: that area alone (``Changelog/<build>/Areas/<area>``);
--   ``area=<name>|systems=pages``: an area still too large, listing its systems' pages;
--   ``area=<name>|system=<name>``: one system (``.../Areas/<area>/<system>``);
--   ``...|parts=<n>``: a system still too large, listing its n parts;
--   ``...|part=<k>``: rows 25(k-1)+1 to 25k of each of its tables (``.../<system>/<k>``).
function p.build(frame)
	local build = mw.text.trim(frame.args[1] or '')
	local only = mw.text.trim(frame.args.area or '')
	local paged = mw.text.trim(frame.args.areas or '') == 'pages'
	local only_unit = mw.text.trim(frame.args.system or '')
	local units_paged = mw.text.trim(frame.args.systems or '') == 'pages'
	local part = tonumber(frame.args.part or '')
	local parts = tonumber(frame.args.parts or '')
	WINDOW = part and { (part - 1) * PART_ROWS + 1, part * PART_ROWS } or nil
	local data = mw.loadJsonData('Module:Changelog/' .. build .. '/data.json')
	-- A part's page draws the game's rows alone: the page listing the parts draws the entries.
	local all = part and data.areas or with_entries(data, build)
	local made = {}
	for _, area in ipairs(all) do
		made[area.name] = area.by_hand
	end
	-- An area editors made has no page of its own: the contents page draws it.
	local function link(area, id)
		return paged and not made[area] and ('Changelog/' .. build .. '/Areas/' .. area .. '#' .. id) or ('#' .. id)
	end
	local root = mw.html.create('div'):addClass('cl-page')
	local area_page = 'Changelog/' .. build .. '/Areas/' .. only
	if only_unit ~= '' then
		local said = part and (', rows ' .. WINDOW[1] .. ' to ' .. WINDOW[2] .. ' of each table') or ''
		root:tag('p'):wikitext('What the game changed in ' .. only_unit .. ' (' .. only .. ') from ' .. data.old
			.. ' to ' .. data.new .. said .. '. The whole area: [[' .. area_page .. ']].')
	elseif only ~= '' then
		root:tag('p'):wikitext('What the game changed in ' .. only .. ' from ' .. data.old .. ' to ' .. data.new
			.. '. Every area: [[Changelog/' .. build .. ']].')
	else
		root:tag('p'):wikitext('What the game changed from ' .. data.old .. ' to ' .. data.new .. '.')
	end
	if count(all) == 0 then
		root:tag('p'):wikitext('This build changed nothing the changelog publishes.')
	end
	local news = root:tag('div'):addClass('cl-arrivals')
	local picker = root:tag('div'):addClass('cl-picker')
	local found = {}
	local index = {}
	local areas = {}
	-- Where an area's list of system or part pages goes: inside its box, so the
	-- box's toggle folds something.
	local holder = root
	for _, area in ipairs(all) do
		if only == '' or area.name == only then
			table.insert(areas, area)
		end
	end
	for _, area in ipairs(areas) do
		local id = anchor(area.name)
		local contents_only = paged and not area.by_hand
		-- A contents-only page draws no area: its box is never shown.
		local box = (contents_only and mw.html.create('div') or root:tag('div')):addClass('cl-area mw-collapsible'):attr('id', id)
		local head = box:tag('div'):addClass('cl-head mw-collapsible-toggle')
		local content = box:tag('div'):addClass('mw-collapsible-content')
		if only ~= '' then
			holder = content:tag('div')
		end
		local listed = { name = area.name, id = id, systems = {}, new = 0, changed = 0, removed = 0 }
		local tables = 0
		-- A contents page counts the rows; the pages it lists draw them. What editors
		-- added where no listed page draws it is drawn here.
		local function show(item, name, by_hand)
			if contents_only or (units_paged and not by_hand) or (only_unit ~= '' and only_unit ~= name) then
				return
			end
			item = parts and only_added(item) or not parts and item
			if item then
				draw(content, area.name, item, name, false, level_of(item, true))
			end
		end
		for _, system in ipairs(area.systems) do
			local item = { node = system }
			if system.name == area.name then
				-- A system named as its area (Items, Cards) is the area itself: its box
				-- answers to the system's link too.
				box:tag('span'):attr('id', id_of(area.name, item))
				for _, kid in ipairs(children(system)) do
					show(kid, kid.table and kid.table.name or kid.node.name)
				end
			else
				show(item, system.name, system.by_hand)
			end
			arrivals(area.name, item, false, found, 'system')
			local a, c, r, t = tally(item)
			listed.new, listed.changed, listed.removed, tables = listed.new + a, listed.changed + c, listed.removed + r, tables + t
			table.insert(listed.systems, {
				name = system.name, id = id_of(area.name, item), arrived = system.arrived,
				new = a, changed = c, removed = r,
			})
		end
		if count(area.entries) > 0 then
			if not contents_only and only_unit == '' then
				added(content, area.entries)
			end
			local a, c, r = tally({ entries = area.entries })
			listed.new, listed.changed, listed.removed = listed.new + a, listed.changed + c, listed.removed + r
			local line
			for _, one in ipairs(listed.systems) do
				line = one.name == area.name and one or line
			end
			if not line then
				line = { name = area.name, id = id, new = 0, changed = 0, removed = 0 }
				table.insert(listed.systems, line)
			end
			line.new, line.changed, line.removed = line.new + a, line.changed + c, line.removed + r
		end
		table.insert(index, listed)
		head:wikitext(area.name .. ' ')
		local systems = count(area.systems)
		local said = totals(tables, counted(listed.new, listed.changed, listed.removed))
		if systems > 0 then
			said = (systems == 1 and '1 system' or systems .. ' systems') .. ' · ' .. said
		end
		head:tag('span'):addClass('cl-count'):wikitext(said)
	end
	if only == '' then
		contents(picker, index, link)
	end
	-- An area or a system drawn a page each: the list of those pages.
	if units_paged then
		local list = holder:tag('ul')
		for _, area in ipairs(areas) do
			for _, unit in ipairs(units_of(area)) do
				local a, c, r = tally(unit.item)
				list:tag('li'):wikitext('[[' .. area_page .. '/' .. unit.name .. '|' .. unit.name .. ']] '
					.. '<span class="cl-count">' .. counted(a, c, r) .. '</span>')
			end
		end
	elseif parts then
		local list = holder:tag('ul')
		for k = 1, parts do
			list:tag('li'):wikitext('[[' .. area_page .. '/' .. only_unit .. '/' .. k .. '|' .. only_unit
				.. ', rows ' .. ((k - 1) * PART_ROWS + 1) .. ' to ' .. (k * PART_ROWS) .. ']]')
		end
	end
	if #found > 0 then
		news:tag('div'):addClass('cl-arrivals-head'):wikitext('New on this build')
		for _, one in ipairs(found) do
			local card = news:tag('div'):addClass('cl-card cl-card-arrived')
			card:wikitext('[[' .. link(one.area, one.id) .. '|' .. one.name .. ']]')
			badge(card, one.said)
			card:tag('div'):addClass('cl-count'):wikitext(one.area .. ' · ' .. counted(tally(one.item)))
		end
	end
	local styles = frame:extensionTag('templatestyles', '', { src = STYLES })
	local drawn = tostring(root)
	local _, named_items = drawn:gsub('{{ItemDisplay|', '')
	if named_items > HOVER_CARDS then
		drawn = drawn:gsub('{{ItemDisplay|([^|{}]+)}}', '[[%1]]')
	end
	return styles .. frame:preprocess(drawn)
end

-- What is wrong with a call's version, for {{Changelog}} to say on its notes page:
-- nothing, ``unknown`` for a build no page is of, or the year whose notes page the
-- call belongs on.
function p.check(frame)
	local year = year_of(frame.args[1] or '')
	local here = mw.title.getCurrentTitle().prefixedText:match('^' .. NOTES_PAGE:format('(%d+)') .. '$')
	if not year then
		return 'unknown'
	end
	return here and here ~= year and year or ''
end

-- The calls on the notes page being drawn that could not be read, a line each.
function p.unread()
	local out = {}
	for _, problem in ipairs(Notes.read(mw.title.getCurrentTitle().prefixedText, 'Changelog').problems) do
		table.insert(out, '* ' .. problem)
	end
	return table.concat(out, '\n')
end

-- A build's publication day (Steam's, on US Pacific time), as the wiki writes a date.
local function dated(one)
	if not one.date then
		return ''
	end
	return mw.getContentLanguage():formatDate('F j, Y', one.date)
end

-- The builds from ``first`` to ``last`` (both included, in build order); with no
-- ``last``, to the newest, so a year still running grows with each build. A
-- ``first`` the list holds only as a build compared with (the archive's first,
-- 1.00) leads the range by name.
local function between(first, last)
	local found, inside = {}, first == ''
	for _, one in ipairs(listed()) do
		if not inside and one.old == first then
			inside = true
			table.insert(found, { build = first })
		end
		if one.build == first then
			inside = true
		end
		if inside then
			table.insert(found, one)
		end
		if one.build == last then
			break
		end
	end
	return found
end

-- A year page's box of build links, in Template:DetChangeLinksBox's look:
-- {{#invoke:Changelog|links|year=2025}} lists every build published that year (its
-- Steam date); {{#invoke:Changelog|links|1.05}} lists 1.05 and every build after it,
-- {{#invoke:Changelog|links|1.00|1.04c}} a closed range. ``also=1.50,1.51`` lists
-- the wiki's own pages for builds no capture holds, ahead of the rest.
function p.links(frame)
	local year = mw.text.trim(frame.args.year or '')
	local found = {}
	for label in mw.text.gsplit(mw.text.trim(frame.args.also or ''), ',', true) do
		if mw.text.trim(label) ~= '' then
			table.insert(found, { build = mw.text.trim(label) })
		end
	end
	if year ~= '' then
		for _, one in ipairs(listed()) do
			if one.date and one.date:sub(1, 4) == year then
				table.insert(found, one)
			end
		end
	else
		for _, one in ipairs(between(mw.text.trim(frame.args[1] or ''), mw.text.trim(frame.args[2] or ''))) do
			table.insert(found, one)
		end
	end
	local out = { '{{ChangelogHeader}}\n<div class="GenericFlex">' }
	if #found > 0 then
		table.insert(out, '<div class="GenericChild"><table class="wikitable patchnote">'
			.. '<tr><th colspan="5">[[Changelog/All Builds|Detailed Changelog]]</th></tr>')
		for at = 1, #found, 5 do
			table.insert(out, '<tr>')
			for i = at, at + 4 do
				local one = found[i]
				local link = one and ('•[[Changelog/' .. one.build .. '|' .. one.build .. ']]') or ''
				if one and one.date then
					link = link .. ' <small>(' .. dated(one) .. ')</small>'
				end
				table.insert(out, '<td>' .. link .. '</td>')
			end
			table.insert(out, '</tr>')
		end
		table.insert(out, '</table></div>')
	end
	table.insert(out, '<div class="GenericChild">__TOC__</div></div>')
	return frame:preprocess(table.concat(out))
end

-- Every build's page, newest first, with what it changed: Changelog/All Builds.
function p.index(frame)
	local builds = listed()
	local out = { '{| class="wikitable sortable"\n! Build !! Published !! Compared with !! New !! Changed !! Removed !! Tables' }
	for at = count(builds), 1, -1 do
		local one = builds[at]
		local name = '[[Changelog/' .. one.build .. '|' .. one.build .. ']]'
		if one.areas then
			name = name .. ' (by area)'
		end
		local day = one.date and ('data-sort-value="' .. one.date .. '" | ' .. dated(one)) or ''
		local cells = { name, day, one.old, one.new, one.changed, one.removed, one.tables }
		if one.tables == 0 then
			cells = { name, day, one.old, "colspan=\"4\" | ''changed nothing the changelog publishes''" }
		end
		table.insert(out, '|-\n| ' .. table.concat(cells, ' || '))
	end
	table.insert(out, '|}')
	return frame:preprocess(table.concat(out, '\n'))
end

-- Shared with Module:History, which draws a page's history from the same rows.
p.count, p.counted, p.rows, p.badge, p.anchor, p.STYLES = count, counted, rows, badge, anchor, STYLES
p.groups_of = groups_of

return p

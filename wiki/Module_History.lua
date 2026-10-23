-- The History footer: at the foot of an entity's or a system's page, every build
-- that changed it, the newest open and the older folded, every changed field
-- before -> after. Module:History/data.json names, for each page title,
-- the system slices it reads (Module:History/<area>/<system>/data.json)
-- and the rows it draws from each: every row on a system page, on an entity page
-- its own rows and the rows naming it. A table the build brings is one line
-- linked to the build's changelog; in a table, new rows come first. An entity
-- is its kind and its title ({{History|item}}, {{History|enemy}}): an item and
-- a monster sharing a name are two pages. Called by Template:History; |page= draws
-- another page's history. Rows and fields are drawn by Module:Changelog's own
-- functions, so a row reads the same on both.

local p = {}

local C = require('Module:Changelog')
local count, counted, rows, badge, anchor, STYLES = C.count, C.counted, C.rows, C.badge, C.anchor, C.STYLES

local PATH = ' › '

local HISTORY = 'Module:History'
local OWN_STYLES = 'Template:History/styles.css'

-- A row is drawn on the grid's whole width where its longest line, as read,
-- passes WIDE characters; narrower rows sit several to a line.
local WIDE = 60

local function plain(text)
	text = tostring(text or '')
	text = text:gsub('%[%[File:[^%]]*%]%]', '')
	text = text:gsub('{{%w+[Dd]isplay|([^|}]*)[^}]*}}', '%1')
	text = text:gsub('%[%[[^|%]]*|([^%]]*)%]%]', '%1')
	text = text:gsub('%[%[([^%]]*)%]%]', '%1')
	text = text:gsub('<[^>]+>', '')
	return text
end

local function widest(fields, depth)
	local most = 0
	for _, one in ipairs(fields or {}) do
		local n
		if one.inside then
			n = widest(one.inside, depth + 1)
		else
			n = 3 * depth + mw.ustring.len(plain(one.label)) + mw.ustring.len(plain(one.before))
				+ mw.ustring.len(plain(one.after)) + 3
		end
		if n > most then
			most = n
		end
	end
	return most
end

local function wide(row)
	return widest(row.fields, 0) > WIDE
end

-- A table's rows the page draws: all of them, or those ``keep`` names. A row
-- naming the entity is drawn whole.
-- Two parts of one table as one: the rows of each side, one after the other.
local function joined(one, other)
	local out = { name = one.name, table = one.table, place = one.place, arrived = one.arrived, repository = one.repository }
	for _, kind in ipairs({ 'changed', 'new', 'removed' }) do
		for _, part in ipairs({ one, other }) do
			for _, row in ipairs(part[kind] or {}) do
				out[kind] = out[kind] or {}
				table.insert(out[kind], row)
			end
		end
	end
	return out
end

local function picked(one, keep)
	if not keep then
		return one
	end
	local out, any = { name = one.name, table = one.table, place = one.place, arrived = one.arrived }, false
	for _, kind in ipairs({ 'changed', 'new', 'removed' }) do
		for _, row in ipairs(one[kind] or {}) do
			if keep[one.repository .. '|' .. row.key] then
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

-- A table the build brings, on a system page: one line linking to the build's
-- changelog, never its rows.
local function arrived_table(parent, found, build)
	local one = found.table
	local new = count(one.new)
	local line = parent:tag('div'):addClass('cl-col-head cl-history-arrived')
	line:wikitext(table_title(one, found.system, found.whole) .. ' ')
	badge(line, 'NEW TABLE')
	line:tag('span'):addClass('cl-count'):wikitext('[[Changelog/' .. build .. '#' .. anchor(one.table) .. '|'
		.. new .. (new == 1 and ' row' or ' rows') .. ' in the changelog]]')
end

-- A table's rows as a fold: new first, then changed, then removed.
local function history_table(parent, found, folded)
	local one = found.table
	local box = parent:tag('div'):addClass('cl-fold cl-table mw-collapsible')
	if folded then
		box:addClass('mw-collapsed')
	end
	local head = box:tag('div'):addClass('cl-head mw-collapsible-toggle')
	head:wikitext(table_title(one, found.system, found.whole) .. ' ')
	head:tag('span'):addClass('cl-count'):wikitext(counted(count(one.new), count(one.changed), count(one.removed)))
	local col = box:tag('div'):addClass('mw-collapsible-content')
		:tag('div'):addClass('cl-cols cl-one'):tag('div'):addClass('cl-col')
	rows(col, one.new, 'new', 'New', not one.arrived, wide)
	rows(col, one.changed, 'changed', 'Changed', false, wide)
	rows(col, one.removed, 'removed', 'Removed', false, wide)
end

function p.history(frame)
	local parent = frame:getParent()
	local title = mw.text.trim(frame.args.page or (parent and parent.args.page) or '')
	if title == '' then
		title = mw.title.getCurrentTitle().text
	end
	-- An entity page names its kind (item, enemy); a system page names none.
	local kind = mw.text.trim(frame.args[1] or (parent and parent.args[1]) or '')
	if kind == '' then
		kind = 'system'
	end
	local index = mw.loadJsonData(HISTORY .. '/data.json')
	-- One History per page: an entity's page also draws any system filed under
	-- its title (a system whose article it is).
	local own = index[kind] and index[kind][title]
	local system = kind ~= 'system' and index.system and index.system[title] or nil
	local entry = own or system
	if own and system then
		entry = { slices = {}, introduced = own.introduced, subpage = system.subpage }
		for _, one in ipairs({ own, system }) do
			for where, wanted in pairs(one.slices) do
				entry.slices[where] = wanted
			end
		end
	end
	if not entry then
		return ''
	end
	local by_build = {}
	for where, wanted in pairs(entry.slices) do
		local keep
		if wanted ~= true then
			keep = {}
			for _, one in ipairs(wanted) do
				keep[one[1] .. '|' .. one[2]] = true
			end
		end
		local data = mw.loadJsonData(HISTORY .. '/' .. where .. '/data.json')
		for _, b in ipairs(data.builds) do
			for _, one in ipairs(b.tables) do
				local drawn = picked(one, keep)
				if drawn then
					by_build[b.build] = by_build[b.build] or {}
					-- A slice too large for one page is split by row key into parts:
					-- a table's rows from several parts are joined into one table.
					local same
					for _, seen in ipairs(by_build[b.build]) do
						if seen.system == data.system and seen.table.table == drawn.table then
							same = seen
						end
					end
					if same then
						same.table = joined(same.table, drawn)
					else
						table.insert(by_build[b.build], { table = drawn, system = data.system, whole = wanted == true })
					end
				end
			end
		end
	end
	local root = mw.html.create('div'):addClass('cl-page cl-history')
	local first = true
	-- A system's own page draws each table's latest change and links its History
	-- subpage, which draws every build; an entity's page draws every build.
	local here = mw.title.getCurrentTitle()
	local latest = kind == 'system' and (here.text == title or here.subpageText == title)
	local held = false
	if latest then
		local seen, kept = {}, {}
		for _, build in ipairs(index.builds) do
			for _, one in ipairs(by_build[build] or {}) do
				local key = one.system .. '|' .. one.table.table
				if seen[key] then
					held = true
				else
					seen[key] = true
					kept[build] = kept[build] or {}
					table.insert(kept[build], one)
				end
			end
		end
		by_build = kept
	end
	for _, build in ipairs(index.builds) do
		local found = by_build[build]
		if found then
			local new, changed, removed = 0, 0, 0
			for _, one in ipairs(found) do
				new, changed, removed = new + count(one.table.new), changed + count(one.table.changed), removed + count(one.table.removed)
			end
			local newest = first
			first = false
			local box = root:tag('div'):addClass('cl-fold cl-system mw-collapsible')
			if not newest then
				box:addClass('mw-collapsed')
			end
			local head = box:tag('div'):addClass('cl-head mw-collapsible-toggle')
			head:wikitext(build .. ' ')
			head:tag('span'):addClass('cl-count'):wikitext(counted(new, changed, removed))
			local content = box:tag('div'):addClass('mw-collapsible-content')
			for _, one in ipairs(found) do
				if one.table.arrived and one.whole then
					arrived_table(content, one, build)
				end
			end
			for _, one in ipairs(found) do
				if not (one.table.arrived and one.whole) then
					history_table(content, one, not newest)
				end
			end
			content:tag('div'):addClass('cl-history-link'):wikitext('[[Changelog/' .. build .. '|Every change in ' .. build .. ']]')
		end
	end
	if held then
		root:tag('div'):addClass('cl-history-link'):wikitext("'''Full history:''' [[" .. title .. '/History]]')
	end
	if entry.introduced then
		local said = entry.introduced
		if said ~= 'before 1.00' then
			said = '[[Changelog/' .. said .. '|' .. said .. ']]'
		end
		root:tag('div'):addClass('cl-introduced'):wikitext("'''Introduced:''' " .. said)
	end
	if first and not held and not entry.introduced then
		-- Nothing recorded: no section at all.
		return ''
	end
	local styles = frame:extensionTag('templatestyles', '', { src = STYLES })
		.. frame:extensionTag('templatestyles', '', { src = OWN_STYLES })
	return '\n== History ==\n' .. styles .. frame:preprocess(tostring(root))
end

return p
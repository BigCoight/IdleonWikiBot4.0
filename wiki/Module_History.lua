-- The History footer: at the foot of an entity's or a system's page, every build
-- that changed it, the newest open and the older folded, every changed field
-- before -> after. Module:History/data.json names, for each page title,
-- the system slices it reads (Module:History/<area>/<system>/data.json)
-- and the rows it draws from each: every row on a system page, on an entity page
-- its own rows and the rows naming it. New rows and new tables are one line each,
-- linked to the build's changelog. Called by Template:History; |page= draws
-- another page's history. Rows and fields are drawn by Module:Changelog's own
-- functions, so a row reads the same on both.

local p = {}

local C = require('Module:Changelog')
local count, counted, rows, badge, anchor, STYLES = C.count, C.counted, C.rows, C.badge, C.anchor, C.STYLES

local PATH = ' › '

local HISTORY = 'Module:History'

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

-- The History section, the last of an item's, enemy's, NPC's, class's or system's
-- article: a timeline of the builds that changed it, newest first, each build's
-- values facing each other in three columns, What, Before and After.
--
-- {{History|item}}, {{History|enemy}}, {{History|npc}}, {{History|class}}; {{History}}
-- on a system's page. The bot writes the data:
--   * Module:History/pages/<00-ff>/data.json: the entities by "<kind>:<title>", on the
--     page the first two hex digits of that text's MD5 name;
--   * Module:History/systems/data.json: a system's article -> its data pages;
--   * Module:History/<area>/<system>/data.json: one system's builds.
-- A system's article draws the system's newest builds, a long one cut short, its /History
-- page every build.
--
-- A build's changes are a tree: tables, subtables, and an entity's nested fields.
-- p.slim keeps a heading only where it holds more than one thing. A cell is wikitext
-- (a drawn item, a number through Numdisplay), each distinct template call run once.
--
-- An entry an editor added is in its build's ``entries``: the headings it is under, its
-- name and its values. It is drawn last under the deepest of those headings the build
-- has, any other made for it, with an Editor tag; it counts, and keeps to the one-row
-- rule, as the game's own changes do.
-- Template:History/styles.css draws the timeline; the folds are MediaWiki's own, and
-- Gadget-GameTableFolds runs "Fold all".

local p = {}

local DATA = 'Module:History/%s/data.json'
local STYLES = 'Template:History/styles.css'
local PICTURE = '[[File:%s|26px|link=]] '
local MONTHS = { 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec' }

-- The newest builds drawn open, and the builds shown before "Show more".
local OPEN_BUILDS, SHOWN_BUILDS = 3, 5

-- The builds of its system a system's article draws, and the changes drawn of each.
local ARTICLE_BUILDS, ARTICLE_CHANGES = 3, 20

-- A page naming items more often than this draws them without their hover cards: a card is
-- about 0.8 KB each time and a query of its own, and a long history passes the page's limits.
local HOVER_CARDS = 200

local SIDES = { 'changed', 'new', 'removed' }

-- Two names of a path as one: "Cove: Upgrade". A list's entry is named after its list
-- ("Drops 3" in Drops), which is then said once.
local function joined(above, name)
	if not above or above == '' or name == above then
		return name
	end
	if not name or name == '' then
		return above
	end
	return name:sub(1, #above + 1) == above .. ' ' and name or above .. ': ' .. name
end

-- ---------------------------------------------------------------- the one-row rule

local function node(name)
	return { name = name, items = {}, kids = {}, entries = {} }
end

-- The node a path of names leads to, whatever their case, made where it is not there yet.
local function at_path(root, path)
	local at = root
	for _, name in ipairs(path) do
		local found
		for _, kid in ipairs(at.kids) do
			found = found or mw.ustring.lower(kid.name) == mw.ustring.lower(name) and kid
		end
		if not found then
			found = node(name)
			table.insert(at.kids, found)
		end
		at = found
	end
	return at
end

-- Whether every change of a node is to one value of one row.
local function one_value(items)
	for _, one in ipairs(items) do
		if one.by_hand or one.kind ~= 'changed' or one.row ~= items[1].row or one.label ~= items[1].label then
			return false
		end
	end
	return #items > 0
end

-- A tree with a heading only where it holds more than one thing: one change is a row
-- named by its path, a heading over one heading is one heading.
function p.slim(tree)
	local out = node(tree.name)
	for _, one in ipairs(tree.items) do
		table.insert(out.items, one)
	end
	for _, one in ipairs(tree.entries) do
		table.insert(out.entries, one)
	end
	for _, kid in ipairs(tree.kids) do
		kid = p.slim(kid)
		if #kid.items + #kid.entries == 0 and #kid.kids == 1 then
			local only = kid.kids[1]
			kid = { name = joined(kid.name, only.name), items = only.items, kids = only.kids, entries = only.entries }
		end
		local one = kid.entries[1] or kid.items[1]
		if #kid.kids == 0 and #kid.items + #kid.entries == 1 and one.by_hand then
			table.insert(out.items, { kind = one.kind, by_hand = true, label = joined(kid.name, one.label),
				before = one.before, after = one.after })
		elseif #kid.kids + #kid.entries == 0 and one_value(kid.items) then
			for _, change in ipairs(kid.items) do
				table.insert(out.items, { kind = 'changed', label = joined(joined(kid.name, change.row), change.label),
					before = change.before, after = change.after })
			end
		elseif #kid.items + #kid.kids + #kid.entries > 0 then
			table.insert(out.kids, kid)
		end
	end
	return out
end

-- ------------------------------------------------------------------- a build's tree

local function row_name(row)
	return (row.picture and PICTURE:format(row.picture) or '') .. row.name
end

-- A row's fields, the nested ones named by their path: ``add(path, label, field)``.
local function each_field(fields, path, add)
	for _, one in ipairs(fields or {}) do
		if one.inside then
			local below = {}
			for _, name in ipairs(path) do
				table.insert(below, name)
			end
			table.insert(below, one.label)
			each_field(one.inside, below, add)
		else
			add(path, one.label, one)
		end
	end
end

-- The headings a table's changes are under. A table filed under its area's own system
-- (Items, Enemies) is the entity's own, so its fields have none.
local function table_path(one, entity)
	local path, depth = {}, 0
	for at, name in ipairs(one.place) do
		depth = at
		if at > 2 or entity and at == 2 then
			table.insert(path, name)
		end
	end
	if entity and depth == 2 and one.place[1] == one.place[2] then
		return {}
	end
	if path[#path] ~= one.name then
		table.insert(path, one.name)
	end
	return path
end

-- A bonus's text as a name: its formula as the ``x`` the game writes there.
local function short(name)
	return (name:gsub('%b{}x', 'x'):gsub('%b{}', 'x'))
end

local function rows_of(one)
	local n = 0
	for _, side in ipairs(SIDES) do
		for _ in ipairs(one[side] or {}) do
			n = n + 1
		end
	end
	return n
end

local function add_table(root, one, entity)
	local path = table_path(one, entity)
	local under = at_path(root, path)
	-- An entity's only row in a table is the entity itself, which the page names.
	local itself = entity and rows_of(one) == 1
	for _, row in ipairs(one.changed or {}) do
		local name = not itself and row_name(row) or nil
		each_field(row.fields, {}, function(inside, label, field)
			local change = { kind = 'changed', row = name, label = label, before = field.before, after = field.after }
			if itself then
				table.insert(at_path(under, inside).items, change)
				return
			end
			for at = #inside, 1, -1 do
				change.label = joined(short(inside[at]), change.label)
			end
			table.insert(under.items, change)
		end)
	end
	for _, side in ipairs({ 'new', 'removed' }) do
		for _, row in ipairs(one[side] or {}) do
			local kind = side == 'new' and one.arrived and not entity and 'arrived' or side
			table.insert(under.items, { kind = kind, row = row_name(row), fields = row.fields })
		end
	end
end

-- A build's changes as a tree of headings, each holding its changes.
function p.tree(build, entity)
	local root = node()
	for _, one in ipairs(build.tables or {}) do
		add_table(root, one, entity)
	end
	for _, one in ipairs(build.own or {}) do
		add_table(root, one, false)
	end
	for _, one in ipairs(build.sources or {}) do
		table.insert(at_path(root, { one.kind }).items,
			{ kind = 'changed', label = one.name, before = one.before, after = one.after })
	end
	for _, one in ipairs(build.listed or {}) do
		table.insert(root.items,
			{ kind = one.after and 'new' or 'removed', said = true, label = one.name, before = one.before, after = one.after })
	end
	for _, one in ipairs(build.entries or {}) do
		local kind = one.before and one.after and 'changed' or one.after and 'new' or 'removed'
		table.insert(at_path(root, one.path).entries,
			{ kind = kind, by_hand = true, label = one.what, before = one.before, after = one.after })
	end
	return root
end

-- ---------------------------------------------------------------------- the drawing

local function counts(tree, into)
	into = into or { new = 0, changed = 0, removed = 0, all = 0 }
	for _, list in ipairs({ tree.items, tree.entries }) do
		for _, one in ipairs(list) do
			local kind = one.kind == 'arrived' and 'new' or one.kind
			into[kind], into.all = into[kind] + 1, into.all + 1
		end
	end
	for _, kid in ipairs(tree.kids) do
		counts(kid, into)
	end
	return into
end

local function counted(tree)
	local found, said = counts(tree), {}
	for _, kind in ipairs({ 'new', 'changed', 'removed' }) do
		if found[kind] > 0 then
			table.insert(said, found[kind] .. ' ' .. kind)
		end
	end
	return table.concat(said, ', ')
end

local function cell(text)
	return (tostring(text):gsub('\n', '<br>'))
end

-- One row: what changed, its old value and its new one, either of them ``nil``.
-- Returns the cell holding the new value. ``by_hand`` tags an entry an editor added, so a
-- reader tells it from the game's data.
local function draw_row(parent, what, before, after, by_hand)
	local line = parent:tag('div'):addClass('hs-row')
	local name = line:tag('div'):wikitext(what)
	if by_hand then
		name:wikitext(' '):tag('span'):addClass('hs-tag'):wikitext('Editor')
	end
	local old, new = line:tag('div'), line:tag('div')
	if before then
		old:addClass('hs-old'):wikitext(cell(before))
	end
	if after then
		new:addClass('hs-new'):wikitext(cell(after))
	end
	return new
end

-- MediaWiki's own fold: the box, its toggle and what it folds.
local function fold(parent, class, shut)
	local box = parent:tag('div'):addClass(class .. ' mw-collapsible')
	if shut then
		box:addClass('mw-collapsed')
	end
	return box:tag('div'):addClass('mw-collapsible-toggle'), box:tag('div'):addClass('mw-collapsible-content')
end

local function names(items)
	local said = {}
	for _, one in ipairs(items) do
		table.insert(said, one.row)
	end
	return table.concat(said, ', ')
end

-- What a new row holds, a value a line with its name in bold, nested ones set in under their heading.
local function draw_values(parent, fields)
	for _, field in ipairs(fields) do
		local line = parent:tag('div'):addClass('hs-in')
		local name = "'''" .. field.label .. (field.after and ':' or '') .. "'''"
		line:wikitext(field.after and name .. ' ' .. cell(field.after) or name)
		draw_values(line, field.inside or {})
	end
end

-- Whether a new row holds any value; the wiki's read-only data has no length.
local function holds(one)
	return (one.fields or {})[1] ~= nil
end

-- Each new row named on the left, its values beside it; those that hold none, on one line.
local function draw_new(parent, items, above)
	local bare = {}
	for _, one in ipairs(items) do
		if holds(one) then
			local new = draw_row(parent, (above and above .. ': ' or '') .. "'''" .. one.row .. "''' (New)", nil, '')
			draw_values(new, one.fields)
		else
			table.insert(bare, one)
		end
	end
	if #bare > 0 then
		draw_row(parent, joined(above, #bare .. ' new'), nil, names(bare))
	end
end

-- A node's own changes: each changed value a row, then each new row, then its removed
-- rows on a line. ``above`` names the node where no heading does.
local function draw_items(parent, items, above)
	local by = { arrived = {}, new = {}, removed = {} }
	-- A thing with several changes is named once, on the first.
	local named
	for _, one in ipairs(items) do
		if one.by_hand then
			draw_row(parent, one.label, one.before, one.after, true)
		elseif one.said or one.kind == 'changed' then
			local what = joined(above, one.label) or ''
			local first = one.row and one.row ~= named
			draw_row(parent, first and "'''" .. one.row .. "'''<br>" .. what or what, one.before, one.after)
			named = one.row
		else
			table.insert(by[one.kind], one)
		end
	end
	if #by.arrived > 0 then
		local new = draw_row(parent, above and joined(above, 'new table') or 'New table', nil, '')
		local head, content = fold(new, 'hs-more', true)
		head:wikitext(#by.arrived .. (#by.arrived == 1 and ' row' or ' rows'))
		content:wikitext(names(by.arrived))
	end
	if #by.new > 0 then
		draw_new(parent, by.new, above)
	end
	if #by.removed > 0 then
		draw_row(parent, joined(above, #by.removed .. ' removed'), names(by.removed), nil)
	end
end

-- Whether a node is one line without a heading: one new row, new rows without values, or
-- rows all removed.
local function one_line(tree)
	for _, one in ipairs(tree.items) do
		if one.kind == 'new' and #tree.items > 1 and holds(one) then
			return false
		end
		if one.by_hand or one.said or one.kind == 'changed' or one.kind ~= tree.items[1].kind then
			return false
		end
	end
	return #tree.kids + #tree.entries == 0
end

local function draw_tree(parent, tree, depth)
	draw_items(parent, tree.items)
	for _, kid in ipairs(tree.kids) do
		if one_line(kid) then
			draw_items(parent, kid.items, kid.name)
		else
			local head, content = fold(parent, 'hs-table hs-depth-' .. math.min(depth, 3))
			head:wikitext(kid.name .. ' '):tag('small'):wikitext(counted(kid))
			draw_tree(content, kid, depth + 1)
		end
	end
	for _, one in ipairs(tree.entries) do
		draw_row(parent, one.label, one.before, one.after, true)
	end
end

local function build_link(build)
	return '[[Changelog/' .. build .. '|' .. build .. ']]'
end

local function day(date)
	local year, month, number = (date or ''):match('^(%d+)-(%d+)-(%d+)$')
	return year and tonumber(number) .. ' ' .. MONTHS[tonumber(month)] .. ' ' .. year or ''
end

-- Cuts a tree to its first ``left`` changes, and returns what is left of the allowance.
local function cut(tree, left)
	for _, list in ipairs({ tree.items, tree.entries }) do
		while #list > left do
			table.remove(list)
		end
		left = left - #list
	end
	local kids = {}
	for _, kid in ipairs(tree.kids) do
		if left > 0 then
			table.insert(kids, kid)
			left = cut(kid, left)
		end
	end
	tree.kids = kids
	return left
end

local function draw_build(parent, at, build, tree, most)
	local head, content = fold(parent, 'hs-build', at > OPEN_BUILDS)
	local when = head:tag('div'):addClass('hs-when')
	when:tag('b'):wikitext(build_link(build.build))
	when:tag('small'):wikitext(day(build.date))
	head:tag('div'):addClass('hs-sum'):wikitext(counted(tree))
	local over = most and counts(tree).all - most or 0
	if over > 0 then
		cut(tree, most)
	end
	draw_tree(content, p.slim(tree), 1)
	if over > 0 then
		content:tag('div'):addClass('hs-foot'):wikitext(over .. ' more in ' .. build_link(build.build))
	end
end

-- The builds, those past SHOWN_BUILDS in a closed fold with its button below them. The
-- button holds both of its names, and the styles show the one its fold is in.
local function draw_builds(root, builds, entity, most)
	-- mw.loadJsonData's lists have no length of their own.
	local parent, held = root, 0
	for _ in ipairs(builds) do
		held = held + 1
	end
	for at, build in ipairs(builds) do
		if at == SHOWN_BUILDS + 1 then
			local head, content = fold(root, 'hs-rest', true)
			head:tag('span'):addClass('hs-show'):wikitext('Show ' .. held - SHOWN_BUILDS .. ' more')
			head:tag('span'):addClass('hs-hide'):wikitext('Show fewer')
			parent = content
		end
		draw_build(parent, at, build, p.tree(build, entity), most)
	end
end

local function draw_top(root, introduced, last)
	local said = {}
	if introduced then
		table.insert(said, "'''Introduced''' " .. (introduced.before and 'before ' or '') .. build_link(introduced.build)
			.. ' <small>' .. (introduced.before and '(before the Steam release)' or day(introduced.date)) .. '</small>')
	end
	if last then
		table.insert(said, "'''Last changed''' " .. build_link(last.build) .. ' <small>' .. day(last.date) .. '</small>')
	end
	root:tag('div'):addClass('hs-top'):wikitext(table.concat(said, ' · '))
end

-- The periods an item was a Limited Special, one still on offer having no last build.
local function draw_limited(root, periods)
	local said = {}
	for _, one in ipairs(periods) do
		local first, last = one[1], one[2]
		table.insert(said, last == '' and 'since ' .. first or first == last and first or first .. ' to ' .. last)
	end
	root:tag('div'):addClass('hs-foot'):wikitext("'''Gem Shop: Limited Specials:''' " .. table.concat(said, ' · '))
end

-- ------------------------------------------------------------------------- the data

-- A build's name as it sorts, its numbers all of one width.
local function order(build)
	return (build:gsub('%d+', function(digits)
		return ('%05d'):format(tonumber(digits))
	end))
end

-- A list of the data's own, which has no length, as one that has.
local function copied(list)
	local out = {}
	for _, one in ipairs(list) do
		table.insert(out, one)
	end
	return out
end

-- A system's History from its data pages, the builds of several put in one order.
local function system_history(title)
	local pages = mw.loadJsonData(DATA:format('systems')).articles[title]
	if not pages then
		return nil
	end
	if not pages[2] then
		return mw.loadJsonData(DATA:format(pages[1])).history
	end
	local out, by = { builds = {} }, {}
	for _, page in ipairs(pages) do
		local held = mw.loadJsonData(DATA:format(page)).history
		local came = held.introduced
		if came and (not out.introduced or order(came.build) < order(out.introduced.build)) then
			out.introduced = came
		end
		for _, build in ipairs(held.builds) do
			local one = by[build.build]
			if not one then
				one = { build = build.build, date = build.date, tables = {}, entries = {} }
				by[build.build] = one
				table.insert(out.builds, one)
			end
			for _, drawn in ipairs(build.tables) do
				table.insert(one.tables, drawn)
			end
			for _, entry in ipairs(build.entries or {}) do
				table.insert(one.entries, entry)
			end
		end
	end
	table.sort(out.builds, function(a, b)
		return order(a.build) > order(b.build)
	end)
	return out
end

-- The first ``ARTICLE_BUILDS`` builds, and whether any was left out.
local function newest(builds)
	local out, held = {}, false
	for at, build in ipairs(builds) do
		if at > ARTICLE_BUILDS then
			held = true
			break
		end
		table.insert(out, build)
	end
	return out, held
end

-- An entity's builds and those of the system drawn on its article, as one list, newest
-- first: the system's tables are held apart, as the article's own.
local function combined(entity_builds, system_builds)
	local out, by = {}, {}
	local function at(build)
		local one = by[build.build]
		if not one then
			one = { build = build.build, date = build.date, tables = {}, own = {}, entries = {}, sources = {}, listed = {} }
			by[build.build] = one
			table.insert(out, one)
		end
		return one
	end
	local function add(into, list)
		for _, value in ipairs(list or {}) do
			table.insert(into, value)
		end
	end
	for _, build in ipairs(entity_builds) do
		local one = at(build)
		add(one.tables, build.tables)
		add(one.entries, build.entries)
		add(one.sources, build.sources)
		add(one.listed, build.listed)
	end
	for _, build in ipairs(system_builds) do
		local one = at(build)
		add(one.own, build.tables)
		add(one.entries, build.entries)
	end
	table.sort(out, function(a, b)
		return order(a.build) > order(b.build)
	end)
	return out
end

local function earlier(one, other)
	if one and other then
		return order(other.build) < order(one.build) and other or one
	end
	return one or other
end

-- An article's History as wikitext, or '' where it has none.
function p.drawn(kind, title)
	local entity, whole = kind ~= '', false
	local history, system
	if entity then
		local key = kind .. ':' .. title
		history = mw.loadJsonData(DATA:format('pages/' .. mw.hash.hashValue('md5', key):sub(1, 2))).entities[key]
		system = system_history(title)
	else
		system = system_history(title)
		if not system then
			title = title:gsub('/History$', '')
			system, whole = system_history(title), true
		end
	end
	if not history and not system then
		return ''
	end
	local builds, held = history and history.builds or {}, false
	local most
	if system then
		local own = system.builds
		if not whole then
			own, held = newest(own)
			most = ARTICLE_CHANGES
			for _, build in ipairs(own) do
				local found = 0
				for _, one in ipairs(build.tables) do
					found = found + counts(p.tree({ tables = { one } }, false)).all
				end
				held = held or found > most
			end
		end
		builds = combined(builds, own)
		history = {
			builds = builds,
			introduced = earlier(history and history.introduced, system.introduced),
			limited = history and history.limited,
		}
	end
	local last = builds[1]
	if not last and not history.introduced then
		return ''
	end
	local root = mw.html.create('div'):addClass('hs')
	draw_top(root, history.introduced, last)
	if last then
		local head = root:tag('div'):addClass('hs-head')
		head:tag('div'):addClass('hs-all')
		local columns = head:tag('div'):addClass('hs-row')
		for _, name in ipairs({ 'What', 'Before', 'After' }) do
			columns:tag('div'):wikitext(name)
		end
		draw_builds(root, builds, entity, most)
	end
	if history.limited then
		draw_limited(root, history.limited)
	end
	if held then
		root:tag('div'):addClass('hs-foot'):wikitext('[[' .. title .. '/History|Every build]]')
	end
	return tostring(root)
end

-- The drawing with its template calls run, each distinct one once.
function p.expanded(frame, drawn)
	local _, named = drawn:gsub('{{ItemDisplay|', '')
	if named > HOVER_CARDS then
		drawn = drawn:gsub('{{ItemDisplay|([^|{}]+)}}', '{{ItemDisplay|%1|notext=1}}[[%1]]')
	end
	local run = {}
	return (drawn:gsub('{%b{}}', function(call)
		run[call] = run[call] or frame:preprocess(call)
		return run[call]
	end))
end

function p.history(frame)
	local current = mw.title.getCurrentTitle().prefixedText
	local title = mw.text.trim(frame.args.page or '')
	-- A /History page draws every build, whether or not its call names the article.
	if title == '' or current == title .. '/History' then
		title = current
	end
	local drawn = p.drawn(mw.text.trim(frame.args[1] or ''), title)
	if drawn == '' then
		return ''
	end
	return '\n== History ==\n' .. frame:extensionTag('templatestyles', '', { src = STYLES }) .. p.expanded(frame, drawn)
end

return p

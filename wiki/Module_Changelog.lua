-- Draws one build's changelog from Module:Changelog/<build>/data.json, written
-- by the bot: a card per area with its counts, then each area holding its
-- systems, and in each system the changed rows beside the new ones, with the
-- removed rows struck through under the changed. Every row the data page holds
-- is drawn; a system starts folded.
--
-- Called from Changelog/<build> as {{#invoke:Changelog|build|<build>}}.
-- A cell is wikitext (a drawn item, a number through Numdisplay), so the whole
-- output is preprocessed once.

local p = {}

local STYLES = 'Template:Changelog/styles.css'

-- A row's picture, where the data page names a file the wiki holds.
local PICTURE = '[[File:%s|32px|link=]]'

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

local function tally(system)
	return count(system.new), count(system.changed), count(system.removed)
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

-- A row's tag says it is new only inside a system that was already there: in a
-- system the build brings, every row is new and the system's badge says so.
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

local function anchor(area, one)
	return 'cl-' .. mw.uri.anchorEncode(area.name .. ' ' .. one.name)
end

local function system(parent, area, one)
	local new, changed, removed = tally(one)
	local box = parent:tag('div'):addClass('cl-system mw-collapsible mw-collapsed'):attr('id', anchor(area, one))
	if one.arrived then
		box:addClass('cl-arrived')
	end
	local head = box:tag('div'):addClass('cl-head mw-collapsible-toggle')
	head:wikitext(one.name .. ' ')
	if one.arrived then
		badge(head, 'NEW SYSTEM')
	end
	head:tag('span'):addClass('cl-count'):wikitext(counted(new, changed, removed))
	-- A system with rows on one side only gives that side the whole width.
	local cols = box:tag('div'):addClass('mw-collapsible-content cl-cols')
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
	return new, changed, removed
end

local function systems_said(n)
	return n == 1 and '1 new system' or n .. ' new systems'
end

function p.build(frame)
	local build = mw.text.trim(frame.args[1] or '')
	local data = mw.loadJsonData('Module:Changelog/' .. build .. '/data.json')
	local root = mw.html.create('div'):addClass('cl-page')
	root:tag('p'):wikitext('What the game changed from ' .. data.old .. ' to ' .. data.new .. '.')
	local arrivals = root:tag('div'):addClass('cl-arrivals')
	local picker = root:tag('div'):addClass('cl-picker')
	local arrived = 0
	for _, area in ipairs(data.areas) do
		local id = 'cl-' .. mw.uri.anchorEncode(area.name)
		local box = root:tag('div'):addClass('cl-area mw-collapsible'):attr('id', id)
		local head = box:tag('div'):addClass('cl-head mw-collapsible-toggle')
		local content = box:tag('div'):addClass('mw-collapsible-content')
		local new, changed, removed, here = 0, 0, 0, 0
		for _, one in ipairs(area.systems) do
			local a, c, r = system(content, area, one)
			new, changed, removed = new + a, changed + c, removed + r
			if one.arrived then
				here = here + 1
				if arrived == 0 then
					arrivals:tag('div'):addClass('cl-arrivals-head'):wikitext('New on this build')
				end
				arrived = arrived + 1
				local card = arrivals:tag('div'):addClass('cl-card cl-card-arrived')
				card:wikitext('[[#' .. anchor(area, one) .. '|' .. one.name .. ']]')
				card:tag('div'):addClass('cl-count'):wikitext(area.name .. ' · ' .. counted(tally(one)))
			end
		end
		local said = counted(new, changed, removed)
		head:wikitext(area.name .. ' ')
		if here > 0 then
			badge(head, systems_said(here))
		end
		head:tag('span'):addClass('cl-count'):wikitext(said)
		local card = picker:tag('div'):addClass('cl-card')
		card:wikitext('[[#' .. id .. '|' .. area.name .. ']]')
		if here > 0 then
			badge(card, systems_said(here))
		end
		card:tag('div'):addClass('cl-count'):wikitext(said)
	end
	local styles = frame:extensionTag('templatestyles', '', { src = STYLES })
	return styles .. frame:preprocess(tostring(root))
end

return p

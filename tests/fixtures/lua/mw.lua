-- The part of Scribunto's mw library the module mirrors use, for running one outside the
-- wiki: titles, JSON pages and #invoke frames come from ``PAGES`` and ``DATA`` (tests/lua_modules.py).

mw = { text = {}, uri = {}, title = {}, html = {}, ustring = { lower = string.lower } }

function mw.text.trim(text)
	return (text:gsub('^%s+', ''):gsub('%s+$', ''))
end

function mw.text.gsplit(text, by, plain)
	local at, done = 1, false
	return function()
		if done then return nil end
		local from, to = text:find(by, at, plain)
		local piece = text:sub(at, from and from - 1)
		at, done = to and to + 1, not from
		return piece
	end
end

function mw.uri.anchorEncode(text)
	return (text:gsub(' ', '_'))
end

function mw.title.new(title)
	return { prefixedText = title, getContent = function() return PAGES[title] end }
end

function mw.title.getCurrentTitle()
	return mw.title.new(CURRENT)
end

-- Scribunto's ipairs reads through a JSON page's proxy.
function ipairs(list)
	return function(_, at)
		at = at + 1
		if list[at] ~= nil then return at, list[at] end
	end, list, 0
end

-- As the wiki hands a JSON page over: reads through a proxy, its length 0, not to be written.
local function read_only(value)
	if type(value) ~= 'table' then return value end
	return setmetatable({}, {
		__index = function(_, key) return read_only(value[key]) end,
		__newindex = function() error('a JSON page is read-only') end,
	})
end

function mw.loadJsonData(title)
	return read_only(DATA[title] or error('no page ' .. title))
end

local Node = {}
Node.__index = Node

function mw.html.create(name)
	return setmetatable({ name = name, classes = {}, attributes = '', kids = {} }, Node)
end

function Node:tag(name)
	local kid = mw.html.create(name)
	table.insert(self.kids, kid)
	return kid
end

function Node:addClass(name)
	table.insert(self.classes, name)
	return self
end

function Node:attr(name, value)
	self.attributes = self.attributes .. ' ' .. name .. '="' .. value .. '"'
	return self
end

function Node:css(name, value)
	return self:attr('style', name .. ':' .. value)
end

function Node:wikitext(...)
	for _, text in ipairs({ ... }) do
		table.insert(self.kids, tostring(text))
	end
	return self
end

function Node:__tostring()
	local out = {}
	for _, kid in ipairs(self.kids) do
		table.insert(out, tostring(kid))
	end
	local class = #self.classes > 0 and ' class="' .. table.concat(self.classes, ' ') .. '"' or ''
	return '<' .. self.name .. class .. self.attributes .. '>' .. table.concat(out) .. '</' .. self.name .. '>'
end

function FRAME(args)
	return {
		args = args,
		preprocess = function(_, text) return text end,
		extensionTag = function() return '' end,
	}
end

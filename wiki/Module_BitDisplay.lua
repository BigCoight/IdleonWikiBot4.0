require('strict')

-- Writes an amount of Gaming bits as the game writes it: a figure on the game's
-- ladder and the colour of bit it is counted in.
--
-- The colours are Module:BitDisplay/bits.json: the one list every bit price on
-- the wiki reads, here and in the browser's calculators. Each colour is named
-- after its picture (File:Gaming Bits - <name>.png) and `power` is the power of
-- ten one bit of it is worth. A new colour is one line at the end of that page.
--
-- The game's rule (NotateNumber with "Bits"): while the amount is above the next
-- colour's worth, it is divided by the step to that colour and counted in it.
-- Then the figure is floored, not rounded: under 10,000 it is whole, then K, M,
-- B, T and Q at three figures (15.5K, 999T). No colour writes QQ; the last
-- colour writes an amount of 1e18 or more as 4.2e35, its exponent from the
-- game's own logarithm (natural logarithm ÷ 2.30259), so an amount just above a
-- power of ten reads 10e17. The full figure is on hover. {{Numdisplay}} rounds
-- up and is not used for bits.
--
-- p.main     {{Bitsdisplay|amount}}: the template's entry point
-- p.amount   an amount as wikitext, from Lua

local NumberFormater = require('Module:NumberFormater')
local Utility = require('Module:Utility')

local p = {}

local bits = mw.loadJsonData('Module:BitDisplay/bits.json')

-- Tables from mw.loadJsonData answer 0 to the # operator, so they are counted.
local colours = 0
for _ in ipairs(bits) do
	colours = colours + 1
end

-- The game's ladder: below each limit, the amount divided by `by`, floored to
-- `places` decimals, and the suffix.
local LADDER = {
	{ 1e4, 1, 0, '' },
	{ 1e5, 1e3, 1, 'K' }, { 1e6, 1e3, 0, 'K' },
	{ 1e7, 1e6, 2, 'M' }, { 1e8, 1e6, 1, 'M' }, { 1e9, 1e6, 0, 'M' },
	{ 1e10, 1e9, 2, 'B' }, { 1e11, 1e9, 1, 'B' }, { 1e12, 1e9, 0, 'B' },
	{ 1e13, 1e12, 2, 'T' }, { 1e14, 1e12, 1, 'T' }, { 1e15, 1e12, 0, 'T' },
	{ 1e16, 1e15, 2, 'Q' }, { 1e17, 1e15, 1, 'Q' }, { 1e18, 1e15, 0, 'Q' },
}

-- A floored figure as JavaScript writes it: no trailing zeros.
local function written(value)
	return (string.format('%.15g', value))
end

-- The figure the game writes for an amount already counted in its colour.
-- Divided in the game's order (by 10^(digits - places), then by 10^places), so
-- each figure floors exactly where the game's does.
local function figure(value)
	for _, step in ipairs(LADDER) do
		local limit, by, places, suffix = step[1], step[2], step[3], step[4]
		if value < limit then
			local scale = 10 ^ places
			return written(math.floor(value / (by / scale)) / scale) .. suffix
		end
	end
	local power = math.floor(math.log(math.max(value, 1)) / 2.30259)
	return written(math.floor(value / 10 ^ power * 100) / 100) .. 'e' .. string.format('%d', power)
end

--- The colour an amount is counted in and the amount in it, as the game divides.
--- @param value The amount in bits of the first colour.
--- @return The colour's index in `bits`, and the amount counted in it.
function p.colour(value)
	local colour = 1
	while colour < colours do
		local step = 10 ^ (bits[colour + 1].power - bits[colour].power)
		if not (value > step) then
			break
		end
		value = value / step
		colour = colour + 1
	end
	return colour, value
end

--- An amount as wikitext: the figure with the full amount on hover, then the
--- colour's picture.
--- @param value The amount, a number, in bits of the first colour.
function p.amount(value)
	local colour, counted = p.colour(value)
	local short = figure(counted)
	-- Fifteen significant figures, what a double holds: zeros below them, not noise.
	local exact = NumberFormater.formatwithseperator(string.format('%.15g', math.floor(value)))
	local shown = exact ~= short and string.format(Utility.tooltipstruct, exact, short) or short
	return shown .. ' [[File:Gaming Bits - ' .. bits[colour].name .. '.png|link=Gaming]]'
end

--- {{Bitsdisplay|amount}}: the amount as a number (2e5, 1E+90, 1500000).
function p.main(frame)
	local raw = mw.text.trim(frame:getParent().args[1] or frame.args[1] or '')
	local value = tonumber(raw)
	if value == nil or value < 0 or value ~= value or value == math.huge then
		return '<strong class="error">Bitsdisplay: "' .. mw.text.nowiki(raw) .. '" is not an amount of bits</strong>'
	end
	return p.amount(value)
end

return p

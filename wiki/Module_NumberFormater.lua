-- Writes a number the way the game writes it.
--
-- The rules are the game's own, read off the 1.21 bundle. Its display code is
-- a chain of range tests: below a thousand it writes the digits, and above
-- that each suffix covers THREE powers of ten with the decimals shrinking two,
-- one, none across them -- so every answer carries three significant figures.
-- Each band rounds UP, and the last suffix is QQ, which ends at 1e21; past
-- that the game writes an exponent.
--
-- Two things here are the wiki's and not the game's, and both are typography:
-- the space in `1.24 M`, which every page already has, and the comma
-- separators in the tooltip.
--
--   p.main                  the entry point templates call
--   p.formatnumber          one number, abbreviated
--   p.formatwithseperator   one number, with thousands separators
--   p.formatnumberwithtootip  the second, titled with the first

local p = {}
local NumberParser = require('Module:NumberParser')
local Utility = require("Module:Utility")

-- The game's suffixes, in order. There is no QQQ: at 1e21 the game stops
-- using suffixes and writes an exponent.
local SUFFIXES = { 'K', 'M', 'B', 'T', 'Q', 'QQ' }

-- Digits only, and whether anything was thrown away by taking them.
local function digits(text)
    return (tostring(text):gsub('[^%d]', ''))
end

-- Trailing zeros off a decimal: 1.20 -> 1.2, 3.00 -> 3.
local function trimmed(text)
    if text:find('%.') == nil then return text end
    text = text:gsub('0+$', '')
    return (text:gsub('%.$', ''))
end

-- A whole number, divided by ten to the `places` and written out.
--
-- Done on the digits rather than with arithmetic: the largest numbers the wiki
-- shows are past 1e38 and a Lua number is a float, which stops being exact
-- around 1e15. Moving a decimal point in a string is exact at any size.
local function shifted(whole, places)
    if places == 0 then return whole end
    while #whole <= places do whole = '0' .. whole end
    return trimmed(whole:sub(1, #whole - places) .. '.' .. whole:sub(#whole - places + 1))
end

-- The first `keep` digits of a whole number, rounded UP if anything followed.
-- The game's every band uses Math.ceil, and on a string that is: take the
-- digits you want, and add one if any of the rest was not a zero.
local function ceiled(whole, keep)
    if keep >= #whole then return whole end
    local head, tail = whole:sub(1, keep), whole:sub(keep + 1)
    if tail:match('^0*$') then return head end
    return string.format('%.0f', tonumber(head) + 1)
end

-- Round half away from zero, which is what the game's Math.round does.
-- `string.format` rounds half to even and would put 15.25 at 15.2.
local function round(value, places)
    local scale = 10 ^ places
    return trimmed(string.format('%.' .. places .. 'f',
        math.floor(value * scale + 0.5) / scale))
end

-- Below this a fraction is written as an exponent rather than as a run of
-- zeros. The same threshold Module:Chancedisplay already uses for the same
-- reason, so the two read alike.
local TINY = 0.001

-- Three significant figures, which is what a fraction gets when no mode is
-- asked for.
--
-- **This rule is the wiki's, and it is here because the game has none.** Its
-- finest mode stops at three decimals, so 0.004 is the smallest number it can
-- write: 0.0004 and everything below it comes out of the game as `0`. A page
-- saying a bonus is `0` when it is not is worse than a page saying `0.0004`.
--
-- Three figures rather than some other count because that is what the suffix
-- ladder gives at the other end -- `1.24 M`, `124 M` -- so one rule now covers
-- the whole range instead of two that meet in the middle.
local function significant(value)
    if value == 0 then return '0' end
    if value < TINY then
        -- `1.23 E-5`, which is the form the top of the range already uses --
        -- `4.29 E38` -- so one reader learns one notation.
        local power = math.floor(math.log10(value))
        return round(value / 10 ^ power, 2) .. ' E' .. tostring(power)
    end
    -- `math.log10`, not `math.log(value, 10)`: Scribunto is Lua 5.1, where
    -- math.log takes one argument and silently ignores a base, giving natural
    -- logs and three significant figures of the wrong number.
    local places = 2 - math.floor(math.log10(value))
    if places < 0 then places = 0 end
    return round(value, places)
end

-- The game's five ways of writing a number too small for a suffix. Each is a
-- sliding scale: the smaller the number, the more decimals it keeps. All of
-- them round to NEAREST, unlike the suffix ladder above, which rounds up.
--
-- Four of them only apply below 100. `micro` is tested before that and covers
-- any size.
local SMALL = {
    micro = function(value)
        if value > 10 then return round(value, 0) end
        if value > 0.1 then return round(value, 1) end
        if value > 0.01 then return round(value, 2) end
        return round(value, 3)
    end,
    small = function(value)
        if value < 1 then return round(value, 2) end
        return round(value, 1)
    end,
    smallish = function(value)
        if value < 10 then return round(value, 1) end
        return round(value, 0)
    end,
    smaller = function(value)
        if value < 10 then return round(value, 2) end
        return round(value, 1)
    end,
}

-- One number as the game writes it.
--
-- `mode` takes the game's own two alternatives: `smaller` keeps decimals on a
-- small number, `bigish` writes anything under ten thousand out in full.
function p.formatnumber(arg, mode)
    local text = tostring(arg or ''):match('^%s*(.-)%s*$')
    if text == '' then return '' end
    -- Lua writes a big number in exponent form -- `1e+22` -- and the digit
    -- reader below would take that as 122. A caller handing over a number
    -- rather than a string gets that for free, so it is undone here rather
    -- than at every call site.
    --
    -- Only above 1. A small one is never read as digits: it is not equal to
    -- its own floor, so it goes to `significant`, which works from the value.
    -- Writing it out instead would need a fixed number of decimals, and any
    -- number chosen is a cliff -- 20 of them turns 1e-21 into zero.
    if text:lower():find('e') ~= nil and tonumber(text) ~= nil
            and math.abs(tonumber(text)) >= 1 then
        text = NumberParser.parse(text)
    end

    local negative = text:sub(1, 1) == '-'
    local value = tonumber(text)
    local whole = digits(text:gsub('%..*$', ''))
    whole = whole:gsub('^0+(%d)', '%1')

    local said
    if mode == 'micro' and value ~= nil then
        said = SMALL.micro(math.abs(value))
    elseif SMALL[mode or ''] ~= nil and value ~= nil and math.abs(value) < 100 then
        said = SMALL[mode](math.abs(value))
    elseif value ~= nil and math.abs(value) < 1000 and value ~= math.floor(value) then
        -- Tested on the VALUE, not on whether the text holds a point. Lua
        -- writes a small float as `2e-06`, which has no point in it and whose
        -- digits read as 206 -- so a millionth came out as two hundred and six.
        -- A fraction, and no mode asked for. The game floors here and the
        -- value disappears, so it is written to three significant figures
        -- instead -- see `significant`, which is the wiki's rule and not the
        -- game's. A big whole number never reaches here: it equals its own
        -- floor, so it goes on to the digit-string path that keeps it exact.
        said = significant(math.abs(value))
    elseif #whole <= 3 then
        said = whole
    elseif mode == 'bigish' and #whole <= 4 then
        said = whole
    else
        local at = math.floor((#whole - 4) / 3)
        local band = (#whole - 4) % 3
        if at >= #SUFFIXES then
            -- Past QQ: two decimals, an E, and the power.
            local power = #whole - 1
            said = trimmed(shifted(whole:sub(1, 3), 2)) .. ' E' .. tostring(power)
        else
            -- Keep three significant figures, rounding up, then put the point
            -- back where the band wants it.
            said = shifted(ceiled(whole, #whole - (3 * at + 1 + band)), 2 - band)
                .. ' ' .. SUFFIXES[at + 1]
        end
    end
    if negative and said ~= '0' then said = '-' .. said end
    return said
end

-- A whole number with thousands separators, keeping any decimals.
function p.formatwithseperator(arg)
    local text = tostring(arg or ''):match('^%s*(.-)%s*$')
    if text:lower():find('e') ~= nil then text = NumberParser.parse(text) end
    local negative = text:sub(1, 1) == '-'
    local point = text:find('%.')
    local decimals = point and text:sub(point) or ''
    if tonumber(decimals:sub(2)) == 0 then decimals = '' end
    local whole = digits(point and text:sub(1, point - 1) or text)
    whole = whole:gsub('^0+(%d)', '%1')
    local out = ''
    while #whole > 3 do
        out = ',' .. whole:sub(-3) .. out
        whole = whole:sub(1, -4)
    end
    return (negative and '-' or '') .. whole .. out .. decimals
end

function p.formatnumberwithtootip(arg, mode)
    local exact = p.formatwithseperator(arg)
    local short = p.formatnumber(arg, mode)
    if exact ~= short then
        return string.format(Utility.tooltipstruct, exact, short)
    end
    return exact
end

function p.main(frame)
    local arg = frame.args[1]
    if arg == nil or arg == '' then
        return '<NIL>[[Category:Error Template NumberFormater]]' ..
            '[[Category:Error Template NumberFormater nil]]'
    end
    local text = tostring(arg):match('^%s*(.-)%s*$')
    if text:lower():find('e') ~= nil then text = NumberParser.parse(text) end
    if text == 'Lots' then return text end
    if tonumber(text) == nil then
        return '<BAD NUMBER>[[Category:Error Template NumberFormater]]' ..
            '[[Category:Error Template NumberFormater bad number]]'
    end

    local mode = frame.args.mode
    if frame.args.formattype == 'tooltip' then
        return p.formatnumberwithtootip(text, mode)
    end
    return p.formatnumber(text, mode)
end

return p

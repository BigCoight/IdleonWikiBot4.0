-- A drop chance, written the way the game writes a number.
--
-- Takes a probability -- 0.00025 -- and shows what a reader wants, which is
-- how often rather than how likely: `1 in 4 K`, with the percentage on hover.
--
-- The formatting is Module:NumberFormater's, which carries the game's own
-- rules: three significant figures, the K/M/B/T/Q/QQ ladder, and an exponent
-- below 0.001.
--
-- What is still this module's own business is everything that makes a chance a
-- chance: turning it upside down, the rare-table marker, the sort value, and
-- the text-only span the drop tables read.

local p = {}
local Numbers = require('Module:NumberFormater')

--: A chance whose denominator is beyond counting.
local NEVER = '1 in INF'

--: The most decimal places a percentage is written out to: down to about
--: 0.00000001%, one in ten billion. Smaller ones (a late crop's evolution
--: chance is near 1e-110) keep the formatter's exponent: a longer row of zeros
--: is unreadable, and `string.format` refuses a precision over 99.
local MOST_PLACES = 10

--- A percentage below 0.001, written out in full to three significant figures
--- with trailing zeros dropped; nil for a larger one, or one too small to
--- write out, which the formatter takes.
local function small_percent(value)
    if value <= 0 or value >= 0.001 then return nil end
    local places = 2 - math.floor(math.log10(value))
    if places > MOST_PLACES then return nil end
    local text = string.format('%.' .. places .. 'f', value)
    text = text:gsub('0+$', ''):gsub('%.$', '')
    return text .. '%'
end

function p.main(frame)
    local args = frame:getParent().args
    local chance = tonumber(args[1]) or 0
    local raretip = args.raretip or ''

    if chance == 0 then
        return mw.getCurrentFrame():extensionTag {
            name = 'span',
            content = NEVER,
            args = { title = '0%', class = 'tooltip', ['data-sort-value'] = '0' }
        }
    end

    -- `1 in N`, with N in the game's notation. A denominator is a count of
    -- attempts, so it reads the way every other big number on the wiki reads.
    local said = '1 in ' .. Numbers.formatnumber(1 / chance)

    -- The percentage goes in the tooltip. Below 0.001% it is written out in
    -- full to three significant figures (`0.00019%`), not in the game's
    -- exponent notation (`1.9 E-4%`), which reads as the probability rather
    -- than the percentage.
    local percent = small_percent(chance * 100) or (Numbers.formatnumber(chance * 100) .. '%')

    local plain = mw.html.create('span'):addClass('text-only'):wikitext(percent)

    local marker = ''
    if raretip ~= '' then
        marker = mw.getCurrentFrame():extensionTag {
            name = 'span',
            content = '~',
            args = {
                title = 'From a Rare table and actual rates may vary.',
                class = 'tooltip'
            }
        }
    end

    return marker .. mw.getCurrentFrame():extensionTag {
        name = 'span',
        content = said .. tostring(plain),
        args = {
            title = percent,
            class = 'tooltip',
            -- Sorted on the probability itself, not on what is shown: `1 in 4 K`
            -- and `1 in 900` sort backwards as text.
            ['data-sort-value'] = string.format('%.15f', chance)
        }
    }
end

function p.format(frame)
    return p.main(frame)
end

return p

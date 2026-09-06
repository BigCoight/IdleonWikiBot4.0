-- A drop chance, written the way the game writes a number.
--
-- Takes a probability -- 0.00025 -- and shows what a reader wants, which is
-- how often rather than how likely: `1 in 4 K`, with the percentage on hover.
--
-- **The formatting is not done here.** Module:NumberFormater carries the
-- game's own rules, read off its bundle, and this calls into them: three
-- significant figures, the K/M/B/T/Q/QQ ladder, and an exponent below 0.001.
-- This module used to keep its own copies of significant figures, thousands
-- separators and a tiny-value cutoff; three copies of one rule is three places
-- for it to drift.
--
-- What is still this module's own business is everything that makes a chance a
-- chance: turning it upside down, the rare-table marker, the sort value, and
-- the text-only span the drop tables read.

local p = {}
local Numbers = require('Module:NumberFormater/sandbox')

--: A chance whose denominator is beyond counting.
local NEVER = '1 in INF'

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

    -- The percentage goes in the tooltip, through the same formatter -- so a
    -- one-in-a-million chance is `1 E-4%` rather than a row of zeros.
    local percent = Numbers.formatnumber(chance * 100) .. '%'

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

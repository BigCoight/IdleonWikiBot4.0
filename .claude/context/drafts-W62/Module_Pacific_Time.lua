-- Pacific time, as the game's day turns: daylight time from the second Sunday of March at
-- 02:00 standard time to the first Sunday of November at 02:00 daylight time (the United
-- States rule since 2007). Moments are seconds since 1970, UTC.
local p = {}

--- Days from 1970-01-01 to a date of the proleptic Gregorian calendar.
local function daysFromCivil(y, m, d)
    y = (m <= 2) and (y - 1) or y
    local era = math.floor(y / 400)
    local yoe = y - era * 400
    local mp = (m + 9) % 12
    local doy = math.floor((153 * mp + 2) / 5) + d - 1
    local doe = yoe * 365 + math.floor(yoe / 4) - math.floor(yoe / 100) + doy
    return era * 146097 + doe - 719468
end

--- The `nth` Sunday of a month, as days from 1970-01-01.
local function sunday(year, month, nth)
    local first = daysFromCivil(year, month, 1)
    -- 1970-01-01 was a Thursday: (days + 4) % 7 is 0 on a Sunday.
    return first + (7 - (first + 4) % 7) % 7 + 7 * (nth - 1)
end

local MONTHS = { "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec" }
local DAYS = { "Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat" }

--- Whether a moment falls in Pacific daylight time.
function p.daylight(moment)
    local year = tonumber(os.date("!%Y", moment))
    return moment >= sunday(year, 3, 2) * 86400 + 10 * 3600 and moment < sunday(year, 11, 1) * 86400 + 9 * 3600
end

--- A moment as Pacific time: `Wed 28 Oct 2026, 5:00 PM PDT`.
--- @param moment integer
--- @return string
function p.format(moment)
    local daylight = p.daylight(moment)
    local t = os.date("!*t", moment + (daylight and -7 or -8) * 3600)
    local hour = t.hour % 12
    return string.format("%s %d %s %d, %d:%02d %s %s", DAYS[t.wday], t.day, MONTHS[t.month], t.year,
        hour == 0 and 12 or hour, t.min, t.hour < 12 and "AM" or "PM", daylight and "PDT" or "PST")
end

--- A UTC moment written `2026-10-18T20:43:20Z` or `20261018204320`, as seconds since 1970.
--- @param text string
--- @return integer|nil
function p.moment(text)
    local y, mo, d, h, mi, s = tostring(text or ""):match("^(%d%d%d%d)%-?(%d%d)%-?(%d%d)T?(%d%d):?(%d%d):?(%d%d)")
    if not y then
        return nil
    end
    return daysFromCivil(tonumber(y), tonumber(mo), tonumber(d)) * 86400 + tonumber(h) * 3600 + tonumber(mi) * 60
        + tonumber(s)
end

return p

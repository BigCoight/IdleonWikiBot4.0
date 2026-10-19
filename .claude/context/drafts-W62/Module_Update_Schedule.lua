-- One line on a page drawn from the recorded server readings: how often the readings are
-- taken, the newest one, the next one, and when the page's data was published.
--
--   {{#invoke:Update Schedule|line|subject=PetMart}}
--
-- `subject` names the data page (`Module:<subject>/data.json`); its `updates` values come
-- from the recording workflow's own schedule and the newest reading. The readings are
-- taken on that schedule; the data page is published by hand, so the line names no next
-- publish.
local T = require("Module:GameTable")
local Pacific = require("Module:Pacific Time")

local p = {}

--- The first scheduled reading after `now`: the next listed UTC hour at the minute.
local function nextReading(hours, minute, now)
    local day = math.floor(now / 86400) * 86400
    for offset = 0, 1 do
        for _, hour in ipairs(hours) do
            local at = day + offset * 86400 + hour * 3600 + minute * 60
            if at > now then
                return at
            end
        end
    end
    return nil
end

--- `00:17, 06:17, 12:17 and 18:17`.
local function times(hours, minute)
    local out = {}
    for _, hour in ipairs(hours) do
        out[#out + 1] = string.format("%02d:%02d", hour, minute)
    end
    if #out == 1 then
        return out[1]
    end
    return table.concat(out, ", ", 1, #out - 1) .. " and " .. out[#out]
end

function p.line(frame)
    local subject = frame.args.subject or ""
    local v = T.values(subject, "updates")
    if not v.readHours then
        return '<strong class="error">Update Schedule: no updates values on Module:' .. subject .. '/data.json</strong>'
    end
    local hours, minute = {}, v.readMinute
    for _, hour in ipairs(v.readHours) do
        hours[#hours + 1] = hour
    end
    local every = v.readEvery and string.format("every %d hours", v.readEvery) or "daily"
    local parts = { string.format("Read from the game %s (%s UTC).", every, times(hours, minute)) }
    local last = Pacific.moment(v.lastReadingAt)
    if last then
        parts[#parts + 1] = "Last reading: " .. Pacific.format(last) .. "."
    end
    local upcoming = nextReading(hours, minute, os.time())
    if upcoming then
        parts[#parts + 1] = string.format(
            'Next reading: %s (in <time class="countdown-timer" data-timestamp="%d" data-mode="labeled" data-min-unit="m"></time>).',
            Pacific.format(upcoming), upcoming)
    end
    local published = Pacific.moment(frame:preprocess("{{REVISIONTIMESTAMP:Module:" .. subject .. "/data.json}}"))
    if published then
        parts[#parts + 1] = "Page data published: " .. Pacific.format(published) .. "."
    end
    return '<div class="update-schedule" style="font-size: 90%;">' .. table.concat(parts, " ") .. "</div>"
end

return p

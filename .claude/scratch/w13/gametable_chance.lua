--- A probability (0 to 1) as {{Chancedisplay}} draws it: "1 in N", the
--- percentage on hover. 0 or nil is a dash: the template writes 0 as "1 in INF".
--- Written out in full, since the template refuses exponent notation, and to
--- every significant digit: a fixed count of decimals rounds a chance below
--- 1e-15 (a late crop's evolution) to 0.
function p.chance(value)
    if value == nil or value <= 0 then return '&mdash;' end
    local lead, rest, exponent = string.format('%.14e', value):match('^(%d)%.(%d+)e([-+]%d+)$')
    exponent = tonumber(exponent)
    local text
    if exponent >= 0 then
        text = string.format('%.15f', value):gsub('0+$', ''):gsub('%.$', '')
    else
        text = ('0.' .. string.rep('0', -exponent - 1) .. lead .. rest):gsub('0+$', '')
    end
    return '{{Chancedisplay|' .. text .. '}}'
end

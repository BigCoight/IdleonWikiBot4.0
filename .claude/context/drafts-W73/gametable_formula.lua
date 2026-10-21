    return table.concat(out) .. '>' .. shown .. '</span>'
end

--- A field the GameCalculator gadget works out from a formula (the bot's, in the gadget's
--- language) reading the page's inputs: { id, formula, format ('game' by default), nan (what
--- it shows where the formula is NaN), shown (before the gadget runs), label }.
function p.formulaField(spec)
    local attrs = { { 'type', 'plain' }, { 'formula', spec.formula }, { 'format', spec.format or 'game' } }
    if spec.nan then attrs[#attrs + 1] = { 'nan-text', spec.nan } end
    return calculatorField(spec.id, attrs, spec.shown or '&ndash;', spec.label)
end

--- A calculator of the page's own inputs: a box for each input ({ name, label, min, max }), then
--- each output ({ label, formula, format, after }) worked out from them. `name` keeps its
--- outputs' ids apart from another calculator's on the page.
function p.calculator(spec)
    local parts = { '<div class="gtc-container" style="margin:0.5em 0">' }
    for _, one in ipairs(spec.inputs) do
        parts[#parts + 1] = p.pageInput({ name = one.name, label = one.label, min = one.min, max = one.max })
    end
    for at, one in ipairs(spec.outputs) do
        parts[#parts + 1] = '<div><span class="gt-level"><b>' .. one.label .. ':</b> ' ..
            p.formulaField({ id = (spec.name or 'calc') .. '_' .. at, formula = one.formula, format = one.format }) ..
            (one.after or '') .. '</span></div>'
    end
    parts[#parts + 1] = '</div>'
    return table.concat(parts)
end

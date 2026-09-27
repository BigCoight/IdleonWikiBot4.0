local p = {}

-- Expands wikitext handed over as a value.
--
-- A Cargo field shown through a template arrives as plain text: a stored
-- `{{ItemDisplay|Copper Ore}}` is printed as those characters, not drawn. A
-- cell passing the value through here draws it.
--
--   {{#invoke:Wikitext|expand|{{{Rewards|}}}}}

function p.expand(frame)
    return frame:preprocess(frame.args[1] or '')
end

return p

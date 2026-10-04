"""Calculators, set 7: the gem shop's purchases whose price climbs.

`drafts.py --kind 7`, `render_drafts.py --kind 7`, `render_rows.py 7` and
`publish_kind.py 7 ...` read this. Nothing here is sent to the wiki.

Gem Shop is drawn from Cargo by Template:GemShopTable/row, so its cost lines
come from a new Module:Gemshop function the row template calls with the row's
NameKey and Cost; the Cargo table and its declaration are unchanged. Limited
Specials is drawn by Module:LimitedSpecials through Module:GameTable, where a
cost line gives its row a level box.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.subjects import limited_specials

GS_COUNT_OLD = """function p.count()"""
GS_COUNT_NEW = """-- A purchase's cost lines, for Template:GemShopTable/row: typed how many are
-- bought, the next one's price, the gems spent and the gems to buy the rest,
-- from the bot's formula. The row passes its NameKey and Cost (Insta Operation
-- is sold twice under one name, at two prices). Nothing for a fixed price.
function p.costs(frame)
    local key, cost = frame.args[1], tonumber(frame.args[2])
    for _, one in ipairs(data.purchasables) do
        if one.nameKey == key and one.cost == cost and one.costFormula then
            local T = require('Module:GameTable')
            return T.levelGroup({ name = 'gem' .. tostring(one.order), minLevel = 0, maxLevel = one.maxPurchases,
                body = T.costs({ formula = one.costFormula, max = one.maxPurchases, format = 'full',
                    unit = ' gems' }) })
        end
    end
    return ''
end

function p.count()"""

LS_ROW_OLD = """    return { key = offer.slot, cells = {"""
LS_ROW_NEW = """    return { key = offer.slot, maxLevel = offer.max, cells = {"""
LS_COSTS_OLD = """        costs = costs(offer),
    } }"""
LS_COSTS_NEW = """        -- Typed how many are bought, the next price and the gems spent and to go:
        -- the bot's formula.
        costs = offer.costFormula and T.costs({ formula = offer.costFormula, max = offer.max, format = 'full',
            unit = ' gems', today = costs(offer) }) or costs(offer),
    } }"""

DRAFTS_BY_TITLE: dict[str, list[tuple[str, str]]] = {
    "Module:Gemshop": [(GS_COUNT_OLD, GS_COUNT_NEW)],
    "Module:LimitedSpecials": [(LS_ROW_OLD, LS_ROW_NEW), (LS_COSTS_OLD, LS_COSTS_NEW)],
}

PAGES = {
    "Gem Shop/Limited Specials": ("Module:LimitedSpecials", limited_specials.limited_specials_data),
}
#: Sandbox pages rendered by render_rows.py, not render_drafts.py.
SANDBOX_EXTRA = ["Gem Shop"]

MODULES = [
    ("Module:Gemshop", "costs: a purchase's level box and cost lines, for the gem shop's table rows."),
    ("Module:LimitedSpecials", "Each offer whose price climbs: a box for how many are bought, and its cost lines."),
]
DataEntry = tuple[str, ...] | tuple[object, ...]
DATA: dict[str, DataEntry] = {
    "Module:Gemshop/data.json": ("gemshop", "gem_shop_data", "purchasables", {"costFormula"}, set()),
}
# Limited Specials' offers sit inside its periods: each period's offers, row by row.
DATA["Module:LimitedSpecials/data.json"] = ("limited_specials", "limited_specials_data", "periods.offers",
                                            {"costFormula"}, set())

# The row template's cost cell gains the purchase's cost lines.
GR_COST_OLD = """{{#expr:({{{MaxPurchases}}} / 2) * ({{{Cost|0}}} * 2 + {{{CostIncrement|0}}} * ({{{MaxPurchases}}} - 1))}}}}}}</td>"""
GR_COST_NEW = """{{#expr:({{{MaxPurchases}}} / 2) * ({{{Cost|0}}} * 2 + {{{CostIncrement|0}}} * ({{{MaxPurchases}}} - 1))}}}}}}{{#ifexpr:{{{CostIncrement|0}}} > 0|<br/>{{#invoke:Gemshop|costs|{{{NameKey|}}}|{{{Cost|}}}}}}}</td>"""
ARTICLES = {"Template:GemShopTable/row": [(GR_COST_OLD, GR_COST_NEW)]}
ARTICLE_NOTES = {"Template:GemShopTable/row": "each purchase whose price climbs gets its cost lines"}

from idleonwikibot.core.wiki.subjects import gemshop  # noqa: E402

#: render_rows.py: the article, its row template, the module the row calls and its data.
ROW_RENDER = {
    "article": "Gem Shop", "row": "Template:GemShopTable/row", "module": "Module:Gemshop",
    "call": "{{#invoke:Gemshop|costs|{{{NameKey|}}}|{{{Cost|}}}}}", "builder": gemshop.gem_shop_data,
}

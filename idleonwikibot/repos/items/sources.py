"""The routes `ItemSourceRepo` gathers an item's sources through.

One module per family of routes: `drops` (monsters, shared tables, pools and
nodes), `shops` (everything bought), `opened` (what a box, a pack or a used item
gives), `rewards` (what the game hands over for doing something), `crafted`
(what is made) and `custom` (the hand-written table).

**A route is a plain function.** It takes the built repositories it reads, the
naming helpers it needs and the mapping it fills, and appends one `ItemSource`
per claim under the item's internal name. It never builds a repository and
never reads a section: `ItemSourceRepo` owns the dependencies and the order the
routes run in, because a later route reads what an earlier one found (a code
grant gives way to the named route that hands out the same item).

**Every source carries the ``origin`` it was read out of**, written as a literal
at the call that builds it, so a wrong source is traced to its route and
`overrides/names/item_routes.toml`'s verdicts can be checked against the code
without building anything.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.items.item_source import ItemSource

#: What a route fills: an item's internal name to the sources found for it, in
#: the order the routes ran.
type Found = dict[str, list[ItemSource]]

#: A naming helper: a reference to the name a reader sees, and how that name was
#: arrived at. An empty name with `SourceNamedBy.Unnamed` is an admitted gap.
type Namer = Callable[[str], tuple[str, SourceNamedBy]]

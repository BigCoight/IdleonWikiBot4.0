# Tabs on the wiki's own tabs (W88)

Answers of the maintainer, 2026-10-22, to the question round.

1. **Repeated tab names on one page** (Alchemy: Mediocre/Decent/Grand Obols in two sets; Pet Mart and Pet Mart/History: Pet Mart and Pet Mart+ in two and three sets; Pets: Legacy, Fallen Spirits, Shallow Waters in two): `T.tabs` suffixes a repeat itself (`Mediocre_Obols`, `Mediocre_Obols-2`); an article writes `id1=` by hand on the second set. Reason: `{{Tab Box}}` and `{{Tab Box/Tab}}` are separate calls that must agree on one id, which a counter cannot guarantee.
2. **Old links**: the gadget maps `#tabber-<x>` and `#tabber-tabpanel-<x>-<N>` to the tab of that normalised name, and the links in articles are rewritten to the new ids (Gem Shop, Arcade, Sailing, Death Bringer, three item pages, Gold Pocketwatch/Applications, the Changelog pages, Module:Anvil and its data page). Each article write needs its own go.
3. **Sets the brief did not list**: both are in. The Slab (4 tabs, a `{{#cargo_query}}` grid each) joins the articles; `Module:TowerDefenseWaves` (the editors' module that writes the Worship pages' tab separators) is edited live, patched on the live text, and the 8 Worship pages lose their `{{#tag:tabber}}` wrapper.
4. **Template:Mainpage/FeaturesBox** has 8 tabs (General, World 1 to 7): the separators are written inline after a comment (`-->|-|World 2=`), which a line-start search misses. It goes to `{{Tab Box}}` with 8 tabs.

Survey method: a count of tab separators must match `|-|` anywhere, not only at a line start.

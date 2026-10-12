# Quests subpages, NPC descriptions, King Rat crown fixes

## Measured, 2026-10-13 (1.22, live wiki)

- **Quests subpages** (6 worlds plus `Quests/dialogue`) are hand-written
  `{{Questnpc|npc=...}}` lists under the wiki's region headings. Against
  `Module:NPC/data.json` (NPCs with quests): Blunder Hills 32 in the data, 23 on
  the page (10 event NPCs, Meel and Secretkeeper missing; Grasslands Gary on
  the page only); Yum-Yum Desert 22/20; Hyperion Nebula 10/9; Spirited Valley
  7/7 (Masterius in the data, Tribal Shaman on the page); Frostbite Tundra and
  Smolderin' Plateau match; Shimmerfin Deep (6) has no subpage.
- **NPC descriptions** read `Location: / Number of Quests: 0` on every NPC
  page. `#cargo_query` expands its `default=` (a Box with no values) before the
  query runs, and the first `#seo` call on a page wins (both tested).
- **King Rat's calculators** run the raw formula (`3 * L`) under a `}x` text.
- **The crown tables** count evolution from 0; the King Rat screen's
  "1 in N" is `1 / RatCrownOdds(0) * 1.111^crowns`.

## The maintainer's answers, 2026-10-13

1. **Quests subpages are drawn by map, from data**: a heading per map the NPCs
   stand on, an `{{Area}}` link with its tooltip; under it each NPC with quests,
   its picture, its name (the map's tooltip on hover) and its quest table,
   collapsed, no dialogue. The region headings go.
2. **Event NPCs are included**, and **`Quests/Shimmerfin Deep` is created**.
3. **The crown calculator shows the screen's estimate**:
   `min(100%, base x 1.5^E x multiplier) / 1.111^crowns` at each evolution,
   with a page box for the multiplier and a box per row for crowns found,
   labelled as the King Rat screen's estimate.

Defaults stated and not overruled: the description moves out of the Box into
`Template:NPCInfobox`, from `Module:NPC`'s data; a `}` text's calculator line
is `1 + value/100` with `x`, a `{%` one keeps the value with `%`; evolution is
written 1 to 10 in the three crown tables.

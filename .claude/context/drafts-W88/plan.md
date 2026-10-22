# Write plan, in order (every step needs its own go)

| # | Writes | Pages | What changes |
|---|---|---|---|
| 1 | `MediaWiki:Gadget-GameTabs.js` (editsitejs) | 1 | Old `#tabber-` and `#tabber-tabpanel-` links open the tab of that name; a set inside a set no longer takes its parent's clicks. Diff: `git diff main -- .claude/context/state/mediawiki/Gadget-GameTabs.js` |
| 2 | Modules | `Module:GameTable` (once), Arcade, Bonuses, Bosses, Farming, Leaderboards, Tournament, WeeklyBattles, Anvil | `<tabber>` replaced by `T.tabs`; repeated tab names take `-2`; Anvil links `#<World>`. Diff: `git diff main -- wiki/` |
| 3 | `Module:TowerDefenseWaves` and 8 Worship pages | 9 | Waves drawn through `T.tabs`; each page's `{{#tag:tabber}}` wrapper removed. Drafts: `drafts-W88/` |
| 4 | Templates | `Template:Mainpage/FeaturesBox` (8 tabs), `Template:Mainpage/ItemsBox` (6) | `<tabber>` to `{{Tab Box}}`. Last editor of both: Rpgmakeracevx |
| 5 | Articles, tabs | 20 (3D Printer, Achievements, Alchemy, Construction, Dungeons, Efaunt, Gaming, Obols, Pet Mart, Pet Mart/History, Pets, Star Signs, Summoning, Summoning/Endless Battles, Tasks/Unlocks, the 4 Caverns subpages, The Slab) | `<tabber>` to `{{Tab Box}}`, names kept; repeated names carry `id=`. Last editor not the bot's: Pets (Eleven), Summoning/Endless Battles (Rpgmakeracevx) |
| 6 | Articles, links | 13 pages, 51 links | `#tabber-X` to `#X`. Not the bot's: Changelog/2025 (Eleven), Gold Pocketwatch/Applications (Acecow). Two links name a tab repeated on Pets (Legacy, Fallen Spirits): the first set. |
| 7 | Data | `Module:Anvil/data.json` (`wiki-update --only Anvil`), 3 item pages' prose | links to `#<World>` |

Measured by rendering each page with the drafted page swapped in (TemplateSandbox, nothing saved): tab and panel counts equal, 0 errors, no leaked braces, visible text equal bar the strip and a larger table of contents where headings sat inside tabs (Efaunt, 3D Printer, Star Signs).

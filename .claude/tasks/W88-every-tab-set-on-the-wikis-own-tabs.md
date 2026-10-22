# Task W88 — Every tab set on the wiki's own tabs

**Model:** Sonnet 5.5 · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section and "Go easy on the wiki's server" above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-22, in the W61 session ("Yes, file it"): move every TabberNeue tab set to GameTable's own tabs. W61 built them: `T.tabs` in `Module:GameTable`, `{{Tab Box}}` for an article's text, `MediaWiki:Gadget-GameTabs.js` (source in `.claude/context/state/mediawiki/Gadget-GameTabs.js`): a tab linked by its name (`#Totals`), the browser's find opens a closed tab, "Show all" stacks every set, and without the script the panels read as sections.

## Scope (measured 2026-10-22: 55 sets on 43 pages, 211 tabs)

1. **`Module:GameTable`'s split `tabs` option** still draws `<tabber>`; switched to `T.tabs`, every subject table split into tabs moves (3,350 pages use the module). Saved once, at the end of the run.
2. **Seven subject modules with their own `<tabber>`**: Arcade, Bonuses, Bosses, Farming, Leaderboards, Tournament, WeeklyBattles, each to `T.tabs`.
3. **`Template:Mainpage/FeaturesBox`** (8 tabs) and **`Template:Mainpage/ItemsBox`** (6 tabs) to `{{Tab Box}}`.
4. **28 articles that hand-write `<tabber>`**, one-off edits to `{{Tab Box}}` with the tab names kept: 3D Printer, Achievements, Alchemy, Construction, Dungeons, Efaunt, Gaming, Obols, Pet Mart, Pet Mart/History, Pets, Star Signs, Summoning, Summoning/Endless Battles, Tasks/Unlocks, the 4 Caverns pages and the 8 Worship wave pages. Each built on the live text, in batches, each batch with the maintainer's go.
5. **Old links keep working**: the gadget sends `#tabber-<Name>` to the matching new tab; published with a go (the bot holds `editsitejs`).
6. **Delete list for the maintainer** (the bot deletes only its sandbox): `Template:ItemRecipeTabs`, `Template:Tabs` and `Module:RecipeDetails/Pull`, which have no callers.

Every write diffed against the live page and sent with the maintainer's go; each page's render checked on a sample, at 375 px and desktop.

## Acceptance

No `<tabber>` left in a bot module or template, the 28 articles on `{{Tab Box}}`, old `#tabber-` links landing on their tab, the delete list handed over. **CHECK, DON'T RECALL.**

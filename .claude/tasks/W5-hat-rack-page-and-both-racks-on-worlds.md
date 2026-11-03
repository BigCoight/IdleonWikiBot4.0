# Task W5 — A Hat Rack page, and the Hat Rack and Cape Vine on the Worlds page

**Model:** Opus · **Effort:** `high` · **Size:** L — a feature no repository reads yet, read from the code, a new page the way the Cape Vine page was built, and two rows on Worlds.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports. This task may build repositories and code facts.

## Source

The maintainer, 2026-11-03: [[Worlds]] World 4 needs the Cape Vine; the wiki has no Hat Rack page, so one should be made and added to Worlds.

## What was measured

- **Both are already in the Worlds data, undrawn.** `Worlds-data.json` (1.25) holds `{kind: sprite, sprite: Hatrack}` in Frostbite Towndra (map 100) and `{kind: sprite, sprite: Hatrack2}` in Outer World Town (map 150). `Hatrack2` is new in 1.25 (`ScenePictureRepo` changelog), and the town's code sets actor 22's animation to `Hatrack2`, the Cape Vine's stand. `Module:Worlds` draws a sprite only where a note on [[Data:Worlds Notes]] names it, and neither has one.
- **No Hat Rack page or picture on the wiki.** Search finds only mentions ("Hat Rack multi", "deposited to the Hat Rack in World 3"); no `File:` for either stand.
- **No repository reads the Hat Rack.** The 1.25 code names `HatrackBonusMulti` and `HatRackStand`; the multi's sources on the wiki today: premium hats in the Gem Shop ("+1 Hat Rack multi"), Wild Boar (Pets), Abalone Sashimi (Sushi Station), King of the Rack (Event Shop). The Tome counts hats deposited.
- **The Cape Vine page** is bot-made (`Module:CapeVine`, built by D1): its pattern (article text calling `{{#invoke:<Module>|value|…}}`, the table drawn by GameTable with calculator cells) is the one to follow.

## The work

1. **Hat Rack from the game:** what is deposited (which hats), what each grants, how `HatrackBonusMulti` is summed, unlock conditions, where the deposits are saved. A model, repository and code facts through shapes; bonuses reach the bonus index if it reads that kind of source. Unlabelled values go to the developer list.
2. **[[Hat Rack]] page** (Title Case), the Cape Vine way: `Module:HatRack` drawing through `Module:GameTable`, the article's text calling values, no prose in the module. Each creation (data, module, article) is its own go.
3. **Worlds rows:** notes on [[Data:Worlds Notes]] for `Frostbite Towndra/Hatrack` (Hat Rack) and `Outer World Town/Hatrack2` (Cape Vine), linking their pages; the two stand sprites uploaded under the wiki's naming with `wiki-files` if the wiki lacks them, or `img=-` until they are.
4. Sandbox pass (Worlds World 3 and 4 sections, the new page) at 375 px and desktop, a red/green change list, then the maintainer's go for each write.

## Acceptance

Worlds shows the Hat Rack in Frostbite Towndra and the Cape Vine in Outer World Town; [[Hat Rack]] stands from the game's values with its notes page empty; nothing typed without its check. **CHECK, DON'T RECALL.**

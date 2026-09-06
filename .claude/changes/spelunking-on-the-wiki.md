---
task: spelunking-wiki
bump: minor
format: false
renderer: false
---
- Spelunking's rocks are published to the wiki. `Module:Spelunking/data.json`
  carries all **115**, with the tunnel each belongs to, its POW requirement,
  health, amber multiplier and minimum depth -- and a flag saying which of them
  is a lore boss.
- **A lore boss is a rock.** The game keeps the ten of them in `SpelunkRocks`
  beside the pebbles, in the same eight columns; what marks one is that its
  minimum depth is its tunnel's boss depth, which picks out exactly one rock in
  each tunnel. The bot works that out so a page can draw the bosses without
  knowing the rule.
- `PowRequirement` is the game's own arithmetic, read out of the bundle rather
  than off the wiki: `100 x the tunnel's factor x the rock's base`, and where
  `InfinitePowScaling` is 1 the game raises `PowMulti` to the depth past the
  rock's first. That last part is not published as a number because it is not a
  fact about the rock -- it depends on how deep the player is.

`format` is false: no model changed and no exported key moved. `data_pages` gains
a page, which is not part of the export's shape.

- New wiki pages are named in Title Case, and a check now says so rather than
  leaving it to whoever remembers. The fourteen that predate that decision are
  named in the test as the debt they are, so a fifteenth cannot be added
  quietly -- `Data:Spelunking Notes` was `notes` until it was caught by eye,
  copied from `Data:Tome notes` without noticing that one is the debt rather
  than the pattern.

The nine presentation pages are in `wiki/`, named in `_pages.json`. Both tables
were rendered against the live parser before anything was published, with the
row templates joined the way Cargo joins them -- 4 and 3 `<tr>` where 4 and 3
were wanted, so neither collapses into one long row.

---
task: spelunking-wiki
bump: minor
format: false
renderer: false
---
- **A rock is one thing and a tunnel is another**, so each fills its own Cargo
  table and every field belongs to exactly one of them. `SpelunkingRocks` holds
  the 115 rocks with their tunnel's *number*; `SpelunkingTunnels` holds the ten
  the game has named, with the boss depth and what finishing one unlocks. A page
  wanting both joins on `Tunnel = Position` rather than reading a copied field.
- **Five tunnels are not published.** The game's list holds fifteen and has named
  ten; the rest are `Name11` to `Name15`, a position with nothing in it, and a
  placeholder on a page reads as a place. The ten that remain are exactly the ten
  that have rocks.
- Two subjects the bot did not model are modelled now. **`ElixirRepo`** reads
  `Spelunky` at 16 and 17 -- the twelve sentences and the twelve numbers that
  fill their `{` in -- and **`HaulRepo`** reads 3, 4 and 5, the twelve things an
  object can drop with the colour the game draws each in. Neither is named by
  the game: the elixirs are twelve copies of `Name0` and a drop is a slot
  number, so both are keyed by position.
- A repository can now say a placeholder field comes from **a plain list rather
  than a row**. `HaulRepo` reads three entries side by side, so no entry holds a
  row, and `Spelunky[3] column 0` would name a column that section has not got.
  The address stops at the entry instead.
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

The ten presentation pages are in `wiki/`, named in `_pages.json`. Both tables
were rendered against the live parser before anything was published, with the
row templates joined the way Cargo joins them -- 4 and 3 `<tr>` where 4 and 3
were wanted, so neither collapses into one long row.

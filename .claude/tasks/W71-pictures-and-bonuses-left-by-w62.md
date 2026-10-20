# Task W71 — Pictures and bonuses left by W62: hand picture names, shop cuts, SCP 4745, unread bonuses

**Model:** Sonnet 5.5 · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

What W62 (merged 2026-10-21) left, found in the merge review and on issue #6:

1. **Hand-kept picture tables**: `overrides/wiki/animation_files.toml` (165 wiki GIF names typed by hand) and `overrides/wiki/shop_cuts.toml` (11 crop boxes typed by hand). Read what the game holds (a sprite's own name, a shop's place in its map) and keep only what it cannot say, each with its reason.
2. **SCP 4745's Spelunking lore boss image** at the size of the other boss images (issue #6).
3. **Unread bonuses** (issue #6, "continue"): `unread-bonuses --version 1.23` lists 141 rows in 15 systems; read each into the bonus lists with its category and stacking, where the code holds it.
4. **The animation test** (`tests/test_animation_files.py`) passes only after `sprites --version 1.23` is run in the checkout: make it say so, or skip cleanly when the export is absent.

## Acceptance

The two hand tables shrunk to what the game cannot say; SCP 4745 matched; the unread rows read or listed with why; the test clear. **CHECK, DON'T RECALL.**

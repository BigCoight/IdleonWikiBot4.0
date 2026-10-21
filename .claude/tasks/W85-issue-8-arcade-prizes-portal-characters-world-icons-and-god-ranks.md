# Task W85 — Issue #8: Arcade prizes, portal character requirements, world icons and God Ranks

**Model:** Sonnet 5.5 · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports. This task may build repositories and facts where an item needs them: it fixes the bot side and the wiki side together.

## Source

Issue #8 (BigCoight/IdleonWikiBot4.0), items filed 2026-10-21. Comment on the issue which items this task took; tick a box only once its item is verified live.

## The work

1. **BallJoePickle** is missing from the Arcade page's `Bucket Rewards by Color` and `Rare Reward Odds` tables, and from `Module:Arcade/data.json` altogether (checked 2026-10-22). Find from the game's code which bucket and slot it drops from and at what odds; read it (a reward the repositories skip is a gap in `ArcadeRewardRepo` / `ArcadeGrantFacts`, fixed there, never typed). Its item page's source then carries its chance like the other Arcade prizes.
2. **Arcade prize sources name their bucket**: in the source infobox and the item page's Sources table, `Arcade (Dementia)` in place of `Arcade`, only `Arcade` linked. Through the item-source data, for every Arcade prize.
3. **Portal requirements and characters**: a column on `Portal_Requirements` for the number of characters a portal needs, where it needs more than one (mostly World 6 to World 7), and the "multiple characters" note on `Worlds` generated from the game instead of hand text. `MapCharacterLockRepo` (W73) reads the locks.
4. **World 1–7 icons in the bonus lists**, upscaled 2x or 3x from the game's icons with nearest-neighbour scaling (sharp pixels, no blur), uploaded through `wiki-files` in the wiki's naming, and the picture index pointed at them.
5. **Divinity's God Ranks sources** generated from the game, kept as a text list (not a table), naming which god's Blessing bonus the Jade Emporium's `{1 + 0.05 per God Rank}x higher Blessing bonus` multiplies.

Every write with a dry run diffed against the live page and the maintainer's go.

## Acceptance

Each item live and checked by a fresh render; its box ticked on issue #8. **CHECK, DON'T RECALL.**

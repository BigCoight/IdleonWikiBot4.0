# Task W90 — Nobisect's Blessing calculator on Divinity

**Model:** Sonnet 5.5 · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts", "Go easy on the wiki's server" and "Design on sandbox copies" sections above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-22: a calculator input on Nobisect's Blessing, so its value follows the character's own stats instead of one fixed multiplier.

## What the game does

`Divinity("BlesssBonus", 2)` (1.23): Blessing level × `GodsInfo[2][14]` × min(1.8, max(0.1, 4 × ((s + 1e4) / max(10s + 10, 1) × 0.01)²)), where s = max(1, `SkillStats("AllEfficiencies")` + ((MinEff + ChopEff bubbles) / 100)² + ((STR + AGI + WIS) / 3)^0.5 / 7). The multiplier runs from 0.1 to 1.8 and falls as s rises. Read the rule again on the newest build before building; this is a pointer, not the source.

## The work

- A rule binding for `BlesssBonus` index 2, so the formula and its inputs come from the game's code into `Module:Divinity/data.json` (through `subjects/divinity.py` and the Divinity repository), never typed.
- A calculator input in the gadget's formula language on the Blessings and divines tables of `Module:Divinity`: a blessing level, and the factor's inputs (or s itself; ask which, shown on real rows). Without the gadget, the table still shows today's value at the factor's low bound with `blessingNote`.
- `Module:Divinity` is widely used: design on a sandbox copy, save the live module once at the end with the maintainer's go.

## Acceptance

The value in the table follows the inputs and matches the game's formula at three checked points (s = 1, a mid value, a high value). Renders clean at 375 px and desktop. **CHECK, DON'T RECALL.**

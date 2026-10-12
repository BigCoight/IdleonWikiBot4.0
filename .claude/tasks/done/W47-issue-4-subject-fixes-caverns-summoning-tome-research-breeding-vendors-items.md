**Merged into W45 on 2026-10-12**; its brief continues there.

# Task W47 — Issue #4 subject fixes: Caverns, Summoning, Tome, Research, Breeding, Vendors and item pages

**Model:** Opus · **Size:** L · **Touches:** the subjects and modules named below, repositories and code facts where none hold the data (the maintainer's go asked at the first stop), the item pages' recipe part, the `Vendors` article

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** Subjects follow W34's form; a new fact is a shape first (`/capture`). **Lean**: fewest calls, short reports.

## Source

GitHub issue #4 (tomxc), items found 2026-10-12, quoted in short:

1. Sentinel Passages: a table of efficiencies for each Trench layer in Cavern 17, like the Evertree efficiencies table.
2. The Caverns, Minau Measurement: a second calculator per card giving the multiplier formula for each measurement type at each quantity (e.g. Ancient Golem kills to multiplier).
3. Summoning upgrades (each colour): a card shows its max level where there is one, and the calculator stops there.
4. The Tome, "Current Leaderboard % Thresholds": the hand-typed intervals become a table of the next 12 dates from today and the 1 before.
5. `{{#invoke:Research|shapes}}`: no `description`; each card reads "Multiplies Grid Bonuses by (multiplier)x", 2 decimals, as the game writes it (`Research[5]`, `NotateNumber(..., "MultiplierInfo")`).
6. Breeding: the group `BRuh` hidden from the Territory Fights and Territory & Spices tables.
7. Items: a Misc effect text with `Xp` writes `XP`.
8. Item pages: an item from a Recipe unlock shows the unlock requirement above its Recipe table, automatically.
9. `Vendors`: every table drawn from the game's code (prices, stock), no hand rows or notes.

## How it runs

1. **Read-only, a stop**: each item's code lines and plan, which need a new repository or fact, drafted in the sandbox at 375 px and desktop.
2. **Build and publish** in batches, with the maintainer's go per change.

## Coordination

W40 (Gaming, bonus lists), W43 (notes), W45 (sections) and W46 (pets) run beside it: agree any shared module first. Messages to the wiki agent only when it must act.

## Acceptance

Each item done as quoted, from the game's code, with no error at 375 px or desktop. **CHECK, DON'T RECALL.**

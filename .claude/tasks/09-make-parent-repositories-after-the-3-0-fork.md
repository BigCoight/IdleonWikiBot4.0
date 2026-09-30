# Task 9 — Make parent repositories after the 3.0 fork, and give loose section entries a home

**Model:** Opus · **Effort:** `medium`, `ultrathink` first · **Size:** L ·
**Touches:** `repos/`, `models/`, `overrides/names/renamed.toml`, imports in
`core/wiki/`

## What and why

The maintainer, 2026-09-29: merge repositories that belong together, or give
them a parent. The newest WikiBot 3.0 fork has done this, and its lead is to be
followed where its reasons hold. It is at
`C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot3.0-work-20260904`, with 189
repository files under `repositories/`. Its maintainer's examples, one per
pattern:

| Pattern | Fork example | What it does |
| --- | --- | --- |
| **Parent over sections** | `misc/world3/WorshipRepo.py` | joins `WorshipInfo`, `WorshipBASEinfos`, `WorshipNODESnETC` per trial; waves nest under their trial, and the three must agree in length or it raises |
| **Parent over one section's entries** | `misc/world7/JellyObstructionRepo.py` | zips `Research[45]`, `[46]`, `[47]` into one row: name, description, bonus |
| **Metadata** | `misc/AchievementMetadataRepo.py` | one row of small tables that belong together as "extra information": `AchieveOrderingz`, `AchSteam2Reg`, `AchBallzBonuses` |
| **Pairs from code** | `misc/FriendBonusRepo.py`, `misc/world2/ShimmerBonusRepo.py` | labels and values from the game's code, joined into rows |

## What to build

1. **Read the fork's 189 repositories** and list every one that is a parent,
   a join, or metadata: what it joins and why. Map each to ours — which of our
   repositories hold the same data, separately or already joined.
2. **Audit all of ours** by the same patterns, and by one of our own: W6 added
   one-row repositories of constants from the game's code
   (`AlchemyRulesRepo`, `CoralRulesRepo`, `MineheadRulesRepo`,
   `SneakingRulesRepo`, `TesseractRulesRepo`, `WindwalkerRulesRepo`,
   `BubbaFillsRepo`, `OrionFillsRepo` and others) — candidates for a system's
   metadata repository. Worship is split across several of ours; the fork
   joins it.
   `TempestDropsRepo`, `ClamworksClassExpRepo` and `ZenithMarketCostRepo` still
   say only "one row": whatever they become, their docstrings say what the
   values are and what the game does with them.
3. **Give loose entries a home.** Several sections are grab-bags of unrelated
   tables under one name. On 1.22: **`RANDOlist` 115 entries, `HolesInfo` 77,
   `Research` 52, `NinjaInfo` 42, `RandoListo2` 15**, and smaller ones
   (`SummonEnemies`, `CogMatrices`, `SkillDescriptions`, `PetStats`) —
   `Research[44..51]` are already done, by Task 1 and W14. For each
   entry: which repository reads it, if any, and which system it belongs to —
   from its name in `overrides/names/section_indexes/`, the rules that read it,
   and the code that draws it. An entry that belongs to a system goes into that
   system's repository, as a field, a child list or its metadata row — the way
   Task 1 put `Research[44]` into `JellyUpgradeRepo` as the buying order. An entry
   whose system cannot be shown stays out and on the developer list, with its
   section. **Re-take `reports/unread-sections.md` and `reports/unknown-indexes.md`
   first**: both were last measured on 1.20c, before Tasks 5 to 8.
4. **Put the full list to the maintainer before building any**: each proposed
   parent, what it absorbs, the reason, and what a consumer of the export sees
   change.
5. **Build what is approved.**

**The rule: the fork's pairing is not evidence; the game's code is.** A join is
built where a rule, the game's drawing code or the data itself proves the rows
belong together, and the fork's code is a place to find that proof, not a
substitute for it. **The worked example is already settled:** Task 1 declined to
pair `Research[46]` with `[47]` on matching width alone (decision 24); W14 then
found the Jelly Operator's bonus page drawing `Research[46][t]` beside
`Research[45][t]` and built `JellyObstructionRepo` on that proof (`84388b7`), and
`Research[45]`, `[46]`, `[48]`, `[49]` and `[51]` are now named. Where the fork
is right and we were cautious, say so and build it — on the same kind of proof.

## What a merge moves

A merge is a rename of many repositories into one, so it carries everything
Task 8's renames did: export files change (list old -> new in the fragment,
`format: true`), `overrides/names/renamed.toml` must keep the changelog reading
a merged repository as unchanged rather than removed and added, the override
files naming repositories keep working, and `core/wiki/` imports are changed
**imports and names only** — tell the maintainer so the wiki agent can be told
before the merge. Keep the export byte-identical wherever nothing merged.

## Already decided

Repositories first; the wiki reads repositories. Task 8's naming rule: a
repository names its game system and its thing. Decision 22 — an admitted gap
beats an invented value.

## Acceptance

- The fork's parents, joins and metadata repositories listed with their
  reasons, each mapped to ours, in `.claude/context/state/parent-repositories.md`.
- Every entry of the grab-bag sections accounted for: read by a named
  repository, given one, or on the developer list with its section.
- The proposed list approved before any change, then built.
- The changelog shows no merged repository as removed and added, 1.21 -> 1.22.
- Tests, `ruff`, `mypy --strict` on what you touch.

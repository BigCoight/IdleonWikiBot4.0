# Typed facts: one declaration type for code facts and rules

The maintainer's answers of 2026-10-06, taken in the question round of the typed
builder (facts become declarations in `facts/`, read typed by repositories).

## Naming by source

- A repository whose rows come from **code facts and rules only** is `…Facts`.
  90 classes on 2026-10-06.
- A repository that reads a fact **and a game table** stays `…Repo` and is
  stamped `derived` (35 classes, e.g. `BoostCogTierRepo`, `sections = (FACTS, KEYS)`).
  A fact plus other repositories (28, e.g. `ScenePictureRepo` naming maps through
  `MapNameRepo`) and all three (17) are `derived` too.
  **Why:** the maintainer's rule already calls mixed sources derived; a "main
  source" test has no measurable answer and would make each rename a judgement.
- Server-backed repositories (`TournamentLevelUpRepo`, `TournamentShopItemRepo`,
  `ServerVarRepo`) stay `…Repo`, stamped `server`, although two also read
  `CompanionDB`. **Why:** their rows are the server payload's; the table names
  them. The stamp says where to look when a value is wrong.

## Where things live

- A model that is **exported** stays in `models/`; a model that only describes a
  record and is never exported sits beside its declaration in `facts/`.
  **Why:** `models/` stays the one place the TypeScript export, the changelog's
  `Meta` and wiki code find a row type.
- Each reader moves into `facts/<system>/<name>.py` beside its declaration: **a new
  fact is one file.** Shared reading helpers (`code_literals`, `rule_expressions`,
  `locate`, `facts`) stay in `core/extract/`.

## Record shape

- Where a one-row fact's record differs from its exported row **in shape**, the
  reader writes the row's shape, and the record changes. Shown on
  `tiny_cog_roll`: `{"startBonuses": {"grid": 69, "jelly": 29}}` becomes
  `{"gridBonus": 69, "jellyBonus": 29}`. Chosen over validation aliases on the
  model (against the style rule) and over a record model plus a copying class
  (two models for seven numbers).
- A difference of **spelling only** (`emperor_hit` against `emperorHit`) needs no
  change: the base model's `populate_by_name` accepts both.
- So `_customblocks.json` is no longer byte-identical across the change: every
  record is equal as parsed JSON **except the reshaped ones**, which are listed
  in the change record.

## The facts file

- `_customblocks.json` is written **sorted by fact name**. With no hand list there
  is no hand order, and `--only` merges one record into a fixed place. The file is
  untracked and every reader parses it.

## The source stamp

- One `exported/<version>/sources.json` maps each repository to its `source`
  (`table`, `code`, `server`, `derived`, `hand`) and `category`. Every repository
  file stays byte-identical, so the export's format does not change.

## Decided in the build (not asked)

- **The facts section is inferred per class**: a repository whose own methods
  name a `Fact` lists `_customblocks`. One that builds without its facts on a
  build extracted before them says `facts_optional = True` (14 do), which keeps
  every repository present on exactly the builds it was before.
- **`source` is worked out from the inputs**: one kind is that kind; a server
  payload named by a game table is `server`; any other mixture, and other
  repositories alone, are `derived`; nothing the game ships is `hand`. A
  repository that reaches others through the loader states `source =
  "derived"` (4 do). Three server-backed repositories that also run code rules
  (`DivinityOfferingCostRepo`, `GamingFertilizerRepo`,
  `MineheadOpponentFightRepo`) are `derived` by this rule.
- **A record's model is named `<Fact>Record`** where it would otherwise share a
  name with a row's model (`CompanionOdds` is both).
- **Models accept a record by attribute** (`from_attributes`), so a repository
  hands a record or part of one to a row's model without unpacking it.
  `as_record` gives the record's keys as a mapping where `**` is wanted.
- **A record keyed by data is a `RootModel`** of a mapping (6 facts).
- **A published fact's repository is reached by its declaration**:
  `source.repo(published(DECLARATION)).row()`; there is no class name to import.
- **The archived-capture readers in `core/store/`** read a record of another
  shape as absent, as they did, rather than refusing the capture.

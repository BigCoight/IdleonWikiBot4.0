# Task 21: One typed builder for tables, facts and rules

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:** `core/extract/`
(the facts pass and every reader), a new `facts/` package, `repos/` (every
repository that reads a fact or a rule), `repos/base.py`, `repos/code_facts.py`,
`repos/code_rules.py`, `overrides/names/renamed.toml`, `docs/adding-a-data-type.md`,
`tests/` · **Absorbs:** Task 19 · **Runs before:** Task 15; don't run them side
by side, because both touch every repository.

The first of five tasks (21–25) the maintainer asked for on 2026-10-06, to make
adding game data easy for whoever maintains the bot next. The other four build on
this one: 22 adds the "Not yet read" pages and the update report, 23 the
table-labelling screen, 24 find-by-value and the data catalogue, and 25 fact
shapes and click-to-capture.

## What and why

Measured on main, 2026-10-06. A table-backed repository is easy to add: the
registry finds it by itself, and `new-repo` drafts it. A **code fact** takes up
to five hand steps:

1. **Register it by hand.** `core/extract/facts_pass.py` imports and lists 133
   facts. It changed **88 times in 10 days** and is the file workers conflict on
   most.
2. **Read it untyped.** `code_fact(self, "name")` returns `Any`. 111 of the 122
   fact-reading repositories pick keys by hand (`fact["startCap"]`), the key
   names are spelled in two files, and a typo fails only at export.
3. **Copy it into a model.** For a one-row fact, the repository only copies dict
   keys into model fields: `TinyCogRollRepo` is 20 lines of that.
4. **Read rules separately.** 47 repositories use `game_rules`, a second
   mechanism for the same job.
5. **Wait 287 s to try one fact.** Only the whole facts pass exists. Task 19's
   residue: 93 facts with `block=None` take 278 s of that, each re-querying the
   whole tree. That task folds into this one.

The doc's fact section is stale: it says "two facts use this today".

The before-and-after for `anvil_point_costs` and `tiny_cog_roll` was shown to
the maintainer and accepted (2026-10-06). It is the target shape below.

## What to build

1. **One declaration type for facts, in a `facts/` package** beside `models/`,
   `repos/` and `subjects/`, found automatically the way repositories are. A
   declaration gives:
   - a name;
   - `about=`;
   - **where** (`at=`): a `_customBlock_` branch by key, a behaviour, the whole
     file, and so on;
   - **how**: a reader or, in Task 25, a shape;
   - **what comes out**: a typed model (`gives=`).

   The reader returns that model. The facts file still records plain JSON, but it
   is validated against the model at extraction.
2. **Rules are declarations too**, so `game_rules` folds into the same builder.
3. **Repositories ask by declaration**: `self.fact(ANVIL_POINT_COSTS)` returns
   the typed model, and `self.rule(ANVIL_RULES, "Costs2")` a runnable rule.
   - The base class records the problem when a fact is missing, with the same
     two cases `code_fact` distinguishes today: a build extracted before the fact
     existed, and code that moved.
   - `sections = (FACTS,)` is inferred, not written.
4. **A one-row fact publishes itself.** `publish=OneRow(key, category=…)` makes
   a repository with no class to write.
5. **Naming by source, the maintainer's rule (2026-10-06):**
   - a repository whose rows come from **code facts and rules only** is named
     `…Facts` (`TinyCogRollFacts`, `AnvilPointCostFacts`);
   - one read from **game tables** stays `…Repo`;
   - a **derived** one, built from other repositories or from mixed sources,
     stays `…Repo` (`StatBonusRepo`).

   The export stamps each one's **source** (`table`, `code`, `server`,
   `derived`, `hand`) in its metadata. Every rename goes in `renamed.toml`, so
   the changelog stays continuous. Wiki code reads both kinds the same way, as
   repositories-first requires.
6. **Fast iteration.**
   - `extract --facts-only --only <fact>` reads one fact and merges it into the
     existing facts file in seconds.
   - Whole-tree queries are shared through the pass-wide `remembered` (Task 17),
     which was Task 19's goal. Measure the pass before and after.
7. **Migrate everything:** all 133 facts and 122 fact-reading repositories, plus
   the 47 rule readers. Delete `facts_pass.py`'s hand list.
8. **Rewrite the doc's fact section** around one worked example, start to finish:
   a 1.22 fact from declaration to export.

## Questions for the round

- A repository that reads a fact and also a game table: `…Facts` or `…Repo`?
  Show the count of each case.
- Server-backed repositories (Tournament): `…Repo`, with the source stamped
  `server`?
- Where does a fact's model live: beside the declaration in `facts/`, or in
  `models/`? Show `TinyCogRoll` both ways.

## Acceptance

- **The 1.22 export is byte-identical** apart from the renames (each in
  `renamed.toml`) and the new source stamp. `_customblocks.json` is identical
  on 1.22 and 1.00.
- `facts_pass.py` has no hand list. A new fact is one declaration, and a test
  proves that registration is automatic.
- No repository calls `code_fact` or `game_rules` with a string. mypy checks
  `self.fact(...)` fields.
- `extract --facts-only` on 1.22 timed before and after; `--only` timed on one
  fact.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.

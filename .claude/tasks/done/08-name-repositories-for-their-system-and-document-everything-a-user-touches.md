# Task 8 — Name every repository for its game system, then document everything a user touches

**Model:** Opus · **Effort:** `medium`, `ultrathink` first · **Size:** L ·
**Touches:** `repos/`, `models/`, the export and changelog paths, `overrides/`,
imports in `core/wiki/`, `README.md`, `docs/`

## What and why

Two asks from the maintainer, 2026-09-29, in one task because the second is
written against the first: **repository names that say what they hold**, and
**user documentation for everything a user interacts with**. Names change first,
so the documentation never teaches a name that is about to go.

## Part 1 — Names

**The rule:** a repository's name says the game system and the thing, and is
unambiguous without its folder. `world7/spelunking/UpgradeRepo` (reads
`SpelunkUpg`) is `SpelunkingUpgradeRepo`; `ChapterRepo` (`SpelunkChapters`) is
`SpelunkingChapterRepo`. A name taken from the game's section rather than its
content — `RandoListRepo`, `RandoListo2Repo` — says the content. Settle the
rule's edge cases in the question round, **then audit all 253 repository
classes** against it and put the full rename list to the maintainer before
changing any.

**What a rename moves — measure each, name none lost:**
- **Export file names are class names** (`repo/Worlds/7/UpgradeRepo.json`), and
  the TypeScript names follow. A consumer reading the export breaks. The rename
  list goes in the change fragment as old -> new, `format: true`.
- **The changelog matches repositories by name** between captures, so a renamed
  one reads as removed and added. It must read as unchanged: an old -> new map
  the diff consults, tested on 1.21 -> 1.22.
- **24 files under `overrides/` name repositories as text**; each keeps working.
- **64 files under `core/wiki/` import or name them.** Those are the wiki
  agent's: **change imports and names only**, and tell the maintainer so the
  wiki agent can be told before the merge.

## Part 2 — Documentation

`README.md` and `docs/` (8 files, 2,980 lines) exist and have drifted: the
README says **165 repositories** where 1.22 exports **250**; `wiki-files`,
`wiki-sailing-map` and `wiki-sandbox` are in no document; **`GameText`,
`extract --facts-only` and the `format` version are nowhere.** Update them so
that everything a user interacts with is explained:

- **The app**: what each view is for and how to use it.
- **Every CLI command, all 35**: what it is for, when to reach for it, its main
  flags, one real invocation.
- **The workflow**: a new Steam build — `update`, what a capture is, labels,
  `changelog`, re-deriving an old build, `--facts-only`.
- **Adding a repository**: `new-repo`, naming by Part 1's rule, overrides,
  tests, the change fragment.
- **The TypeScript export**: its layout (`data/`, `model/`, `enum/`), how to
  consume it, and **what `GameText` is** (`models/types.py:178`,
  `ts_export.py:52`) and why it is not a plain string.
- **The JSON exports** (`repo/`, `list/`), the `format` version, and what a
  consumer does when it changes.
- **Credentials**: wiki uploads, and Task 7's server fetch where it has landed.

**Write for a user, not a maintainer of this repository**: what to do and why,
formal, no history of how a thing came to be. **No hard count that goes stale**
unless a test or a command keeps it true.

## Part 3 — Name every unnamed column

Added by the maintainer, 2026-09-29. The 1.22 export (`generated/exported/1.22/ts/`,
from `0f01fb2`) has **123 placeholder fields** -- `x0`, `x1`, `x2` ... -- across
45 of the 319 TypeScript models, from 123 in the Python models. They reach the
TypeScript because `ts_export.py` writes each field's name or its alias. None
may reach the TypeScript as `x<n>`.

1. **Name every one the evidence supports.** For each field, find the section
   column it reads (its `at(n)` and its repository's sections), then what the
   game's code does with that column -- the deciphered rules and the bundle
   they come from. Code whose arithmetic says what the column does is a proven
   name. Name it in the model, so Python, JSON and TypeScript agree, by Part
   1's rule.
2. **The rest are not named by position, width or guess** (decisions 22, 24).
   They are put to the maintainer with what is known of each, and each stays
   on the developer list with its section.

**What it moves:** renamed fields change the JSON keys and the TypeScript, so
they go in the change fragment old -> new beside Part 1's renames, and the
changelog must not read a renamed field as removed and added -- the same map
Part 1 needs for repositories.

**Acceptance, added:** no `x<n>` field in `generated/exported/1.22/ts/`; each
named field carries the code or data that proves it; the maintainer's answer
applied to every column left unproven; a test that fails when an `x<n>` name
reaches the TypeScript export.

## Already decided

Repositories first; the wiki reads repositories. Documentation is formal, not
narrative.

## Acceptance

- **The rename list approved, applied, and old -> new in the fragment.**
- **1.21 -> 1.22's changelog shows no repository as removed and added** because
  of a rename.
- **1.22's export byte-identical to before** apart from the renamed paths and
  names.
- **A test that fails when a CLI command has no entry in `docs/commands.md`.**
- `GameText`, the TypeScript export, `--facts-only` and the three missing
  commands documented. Tests, `ruff`, `mypy --strict` clean outside Task 3's
  known errors.

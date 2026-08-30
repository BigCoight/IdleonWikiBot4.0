# Task 52 — The archive says which version it holds

The archive cannot reliably say which version any capture is. `manifest.version`
is meant to carry the human label with its hotfix suffix; measured 2026-08-31
across all 50 captures, **48 of them hold the directory hash in that field
instead**. Only `1.20a` and `1.20c` hold a real label. **`1.20b` — the label that
headers changelogs and shows in the app — appears in no manifest at all.**
Separately, the changelog silently attributes our own renderer changes to the
game: on 1.20b→1.20c it reports **247** changed rules by default and **20** with
`--rederive`, because the archive stores rendered text. Both defects make the
archive lie about the one thing it exists to establish — whether the game changed
or the build did.

## What to build

**1. One field, one job, and it is filled.**

- `index.stated` is the bundle's own claim and is correct. It is only ever
  `major.minor` (`1.20`) because that is all the bundle states. **Do not change
  it, and do not synthesise a suffix into it.**
- `manifest.version` is the human label (`1.20c`). Decide with the maintainer
  whether to **backfill it from the archive's version table** or **remove it and
  read the label from one place**. Two fields that can disagree is the defect;
  either answer fixes it, and the choice is the maintainer's.
- Whichever wins, **the 48 captures holding a hash stop holding one**, and
  `1.20b` resolves to a capture or is shown not to exist.

**2. The changelog cannot silently blame the game for our own rendering.**

- `diff/sections.py:135` already defends against a bad label by recording
  `provenance` rather than trusting the manifest. **Extend that stance, do not
  duplicate it:** when a comparison spans a capture rendered by a different
  renderer than the current one, the changelog **must not** quietly produce the
  distorted number.
- Whether it refuses, warns, or re-derives automatically is the maintainer's
  call — **ask before building it.** The measurement that decides it: 247 vs 20.
- **A renderer identity has to exist for this to be detectable at all.** There is
  none today. Propose one and get it agreed before writing it.

**3. Nothing is invented.** A capture whose label cannot be established is
reported as unknown. Decision 22 governs: an admitted gap beats a plausible
label.

## Already decided

Decisions 22, 96, 140 stand and are not reopened. `--rederive` exists and its
help text is correct; this task changes when it is *required*, not what it does.

## Acceptance

- **Every one of the 50 captures resolves to a label, or is listed as unable
  to** — paste the count. No capture reports a directory hash as its version.
- **`1.20b` resolves, or the report says plainly that no capture claims it.**
- A changelog spanning a renderer change **cannot** silently report the distorted
  number. Paste both figures for 1.20b→1.20c under the new behaviour.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.
- The archive is not rewritten in place without the maintainer agreeing to it
  first — `archive/` is tracked, and a rewrite is a commit that touches 48 files.

## If you need more

`context/state/logic.md` — the 247/20 measurement and the label table, under
"Two things found while checking the changelog". `context/decisions/archive.md`
for the archive's rules; `core/diff/sections.py:108-140` for the existing guard
and the comment explaining why it was needed.

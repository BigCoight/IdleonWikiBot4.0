---
task: 32
bump: minor
format: false
---
- **A build nobody can name with certainty is captured under its hash.**
  `capture(label=None)` writes no row in `overrides/versions.toml`, so the table
  keeps meaning "a person has said what this build is called". The reading side
  needed no change: `VersionEntry` already fell back to the short hash, and such
  a capture shows as `25daf0ee63c5` until `archive relabel` names it. Its stated
  version is still read and reported — that is the evidence that decides what to
  relabel it to.
- **The recovery sweep runs oldest to newest, and that order is what names the
  builds.** A build states its release and not its hotfix, so `1.20` and `1.20a`
  both say `v1.20`; in order, the first build stating a release *is* that
  release and the next is its `a`. `within_sweep` sorts rather than trusting its
  caller, because the order decides a name rather than a presentation. A pruned
  build is a gap that would give the next one the missing letter, so a run that
  cannot fetch something says so.
- **A sweep goes back about a year** — older builds are a different game, the
  developer having renumbered after 2.52. `--days` moves it per run.

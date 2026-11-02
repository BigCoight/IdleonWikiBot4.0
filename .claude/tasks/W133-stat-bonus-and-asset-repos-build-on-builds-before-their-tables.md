# Task W133 — Build StatBonusRepo, AssetRepo and TalentLibraryVipRepo on builds older than the tables they read

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** S · **Touches:**
`idleonwikibot/repos/misc/stat_bonus_repo.py`, `repos/misc/asset_repo.py`,
`repos/misc/talent_library_vip_repo.py`, their dependencies

## What was measured (2026-10-02, branch `task-13-archive-old-in-place`)

`export --version <label>` from a worktree, tolerant for a build before the
renumbering. Four repositories raise rather than build or report absent:

| build | repository | error |
|---|---|---|
| 2021-04-02 | `TalentLibraryVipRepo` | `KeyError: RandoListRepo has no entry 'vip_membership_star_talent'` |
| 2021-04-02 | `StatBonusRepo` | the same `KeyError`, through a dependency |
| O1.81 | `AssetRepo` | `SectionNotFound: Section 'TalentEnhDisp' was not found` |
| O1.81 | `StatBonusRepo` | the same `SectionNotFound` |

O2.41 builds every repository it has sections for (279 built, 56 absent).

## What is wrong

A missing row or section in an older build is an absence, not a fault. The
repository that needs `vip_membership_star_talent` or `TalentEnhDisp` should be
absent on that build (`missing_section`), and the repositories that only
*read* it should take it as an optional dependency, as `ItemRepo` does with
its side tables. Instead, two repositories that do not need it at all, `AssetRepo`
and `StatBonusRepo`, are lost.

## Acceptance

`export --version 2021-04-02` and `--version O1.81` report 0 failed. `1.22`
exports identically to `main`.

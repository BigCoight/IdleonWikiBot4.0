---
task: 13
bump: minor
format: false
renderer: false
---
- A worktree reads the main checkout's `archive-old/` in place:
  `OLD_ARCHIVE_ROOT` is found through the worktree's `.git` file and its
  `commondir`, and `IDLEON_OLD_ARCHIVE` overrides it. Nothing is linked or
  copied into a worktree.
- `--version` routes by label: `O1.81` and a date before the renumbering,
  `2021-04-02`, are looked up in `archive-old/` alone, every other label in
  `archive/` alone. `extract` and `export` of an old label write the checkout's
  own `generated/`.
- `extract` reads the capture's archived pak when there is one, for every label.
  `extract --version 1.21` gives 319 sections, not 314: the installed 1.22 pak
  does not match 1.21 and cost `_behaviours`, `_gameattributes`, `_maps`,
  `_resources` and `_scenes`.
- `export` of an old label is tolerant unless `--strict`, and lists what failed.
  2021-04-02 exports 143 repositories, O1.81 207, O2.41 279.
- `sweep` refuses to run from a worktree except as `--dry-run`, naming the main
  checkout.

`format` measured by extracting 1.21 with `main`'s code and this branch's: the
export code is unchanged, and the new sections match the main checkout's
`generated/sections/1.21` file for file except `_manifest.json` and
`_customblocks.json`, which is identical between the two codes. No exported key
changes for a build whose sections came from `update`.

# Task 13 — Let worktrees read `archive-old/` in place, and generate repositories from old builds

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M · **Touches:**
`idleonwikibot/paths.py`, `core/cli/sweep.py`, the label lookup behind
`extract` and `export`, `tests/`

## What and why

The maintainer, 2026-10-02: worktrees should see `archive-old/` without it being
tracked. `archive-old/` (Task 12) holds the 167 builds before 1.00, 6.8 GB, in the
main checkout only, ignored by `.gitignore` line 93. A zip copy is at
`C:\Users\AJZul\Desktop\IdleonWork\archive-old-2026-10-02.zip`.

Today every root in `paths.py` is `REPO_ROOT / ...`, the checkout the code runs
from, so code in a worktree looks for `archive-old/` inside the worktree and
finds nothing. **Two ways to fix that are forbidden:**

- **A junction or symlink.** The archive was destroyed on 2026-08-28 by a
  junction into it followed by `git worktree remove --force`. Nothing in this
  repository links to anything, ever.
- **A copy inside the worktree.** `archive-old/` is ignored, and `git worktree
  remove` deletes ignored files without asking, `--force` or not.

## What to build

1. **`OLD_ARCHIVE_ROOT` resolves to the main checkout's `archive-old/`** wherever
   the code runs. A worktree's `.git` is a file, `gitdir: <main>/.git/worktrees/<name>`;
   the main checkout is found from it in plain Python, no subprocess. An
   environment variable overrides it. In the main checkout nothing changes.
2. **`sweep` refuses to write `archive-old/` when run from a worktree**, naming
   the main checkout to run it from — the same shape as the wiki credentials'
   `check_safe`, which refuses a password file inside a working tree.
3. **A worktree generates repositories from an old build.** The maintainer,
   2026-10-02: worktrees need to export old versions. `archive-old/` captures hold
   the bundle and the capture-time `data.json`, `rules.json` and `assets.json`, but
   **no build before 1.00 has sections in `generated/`** (measured: 0 of 167).
   `extract --version <label>` and `export --version <label>` take an old build's
   label (`O1.81`, `2021-04-02`) as they take `1.22`: the label is looked up in
   `archive-old/`'s own table as well as `versions.toml`, the bundle and pak are
   read from the main checkout's `archive-old/`, and the sections and exports are
   written into **the worktree's own** `generated/`. Those are regenerable, so a
   worktree removal deleting them loses nothing; only `archive-old/` itself must
   never be inside a worktree.
4. **Only `archive-old/` is shared.** `ARCHIVE_ROOT`, `GENERATED_ROOT` and the
   rest stay relative to their checkout: `archive/` is tracked and present in
   every worktree, and pointing a worktree's exports at the main checkout's
   `generated/` would let one branch's code overwrite another's output.

## Already decided

`archive-old/` is never committed (Task 12, the maintainer). Nothing links to
anything. Decision 140: `archive/` is tracked, paks in LFS.

## Acceptance

- From a worktree, `paths.OLD_ARCHIVE_ROOT` is the main checkout's
  `archive-old/`, and `Archive(OLD_ARCHIVE_ROOT)` lists its 167 captures.
- No file or link is created inside any worktree. Removing a test worktree
  leaves `archive-old/` byte-for-byte intact: count its files before and after.
- From a worktree, `extract --version` and `export --version` on an old label
  produce sections and exports in the worktree's `generated/`; measure one build
  from each era (a `Z.js` build of 2021, an `O` build, the last before 1.00) and
  report its repository count and problems.
- `sweep` from a worktree refuses before downloading anything; from the main
  checkout it runs as before.
- Tests for both, using a temporary repository and worktree rather than the real
  `archive-old/`. `ruff`, `mypy --strict` on what you touch.

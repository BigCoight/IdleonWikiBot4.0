---
task: architect
bump: minor
format: false
---
- **Decision 190: a task may have its own worktree.** Measured — a worktree
  checks out its own `archive/`, `exported/latest/`, package and `.claude` in
  **11 seconds**, with the LFS paks materialised for real (1.8 GB of content,
  not pointers). Removal without `--force` took 1.2s and the real archive was
  untouched.
- **`git worktree` never destroyed the archive; a junction did**, and the reason
  that junction existed — `archive/` being gitignored — was removed by decision
  140. There is nothing left to link.
- **The worker cannot merge from a worktree, and git enforces it**: `main` is
  checked out in the primary tree, so `git switch main` refuses. Decision 95's
  queue-of-one stops being a convention and becomes a property.
- Three rules: only where the brief says so, never `--force`, and the worker
  never removes its own worktree. Tasks 48, 50 and 51 are marked eligible;
  anything writing to `archive/` is not.

---
task: 82
bump: patch
format: false
renderer: false
---
- `release` hands its commit message to git on stdin instead of putting it on the
  command line. Windows refuses to start a process whose command line runs past
  32,767 characters -- measured at 32,743 for a single `-m` argument -- and a
  release entry passes that on its own: 4.61.0's is 42,774 characters, and 83,468
  bytes as a commit message. A release that long wrote all three of its files and
  then failed to record any of them.
- A release that cannot commit now leaves nothing applied. Every file it touches
  is read before the first one is written, and any failure between there and the
  commit puts all three back byte for byte, clears the index, and says so -- so
  the same command can simply be run again. Before, it left the version bumped,
  `RELEASES.md` rewritten and the fragments deleted, all staged and uncommitted,
  and said none of it.
- The rollback stops at a commit that has already been made: HEAD is compared
  against what it was, and a release that got as far as recording itself is
  reported rather than undone.

`format` and `renderer` are both false: this touches no model and no exported
artefact, and the only file that changes is `core/store/release.py`.

The commit's bytes are unchanged. `git commit -F -` records the same subject,
blank line and body as `-m subject -m body`, both under git's default
`whitespace` cleanup, and a check compares the two byte for byte.

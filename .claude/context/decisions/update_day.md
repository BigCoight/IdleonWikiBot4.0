# Update day and publishing from the app

Decided with the maintainer, 2026-10-14, on real input (the 1.21 and 1.22
exports in main; `wiki-update`, `wiki-upload` and `wiki-files` at `30965c0e`).

- **The app builds the sandbox pass.** No publish command has a sandbox
  target: each writes the live title with `--upload`. Before a batch is
  offered for a go, the app writes each changed page's new text to
  `User:<account>/sandbox/<build>/<title>` and one
  `User:<account>/sandbox/<build>/Changes` page listing every changed line,
  removed red, added green, context grey. The live write stays the existing
  command's. **Why:** the maintainer reviews sandbox links, not a parse check
  or an in-app diff. Images have no sandbox (`File:` is shared): their batch
  shows a change list of names, thumbnails and new or replaced.
- **Changed wiki subjects are a `wiki-update` dry run against the live wiki**,
  run as a job from the update page. **Why:** its plan is what a publish sends.
  A compare against the previous build's export is wrong: 1.21's export holds
  16 data pages and 1.22's 87, written by different code; 71 show as new and
  13 as changed.
- **The checklist is `generated/updates/<label>.json`** and ticks itself where
  the state is measurable: captured (the archive register), tables labelled or
  set aside (`not_yet_read.json` empty), committed (git clean). Facts captured
  and the three publishes tick when their job succeeds.
- **One confirm is the go for one batch.** The dialog shows the change list and
  the sandbox links; on confirm the app runs the command with `--upload` (and
  `--yes` for `wiki-upload`, whose `input()` prompt has no answer under the
  app). A chain -- changelog, subjects, images -- stops at the first non-zero
  exit.

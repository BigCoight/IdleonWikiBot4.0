---
task: app-foundation
bump: minor
format: false
renderer: false
---
- The app runs every command as a background job: one at a time, live progress over server-sent events, cancel (the whole process tree), and a log per job under `generated/jobs/` (newest 100 kept). A second job queues; `update` is refused while anything runs or waits. A reload reattaches. New pages `/jobs` and `/jobs/<id>`.
- One progress hook, `core.cli.progress`: `stages`, `stage`, `note`, `counter`. `update`, `extract`, `export`, `images`, `sprites`, `logic --markdown`, `facts-history` and `not-yet-read` report through it; a job reads its `@@progress` lines and keeps them out of the log.
- No request does long work inline: a label save writes its files and runs its check as a job. A page whose input is not made yet says what is missing and links the command that makes it; a route that raises answers with a page naming the error.
- Navigation grouped by task (Update, Data, Facts, Wiki, Tools); a Run button for every command needing no input; `facts-history` classified as writing `generated/`; the `wiki-*` commands listed under their own heading.
- A commit view, `/commit`: every changed file with its diff, the touched tests run as a job, Commit on a press with an editable message, Push separately confirmed, Undo of the app's own unpushed commit.

# Working a task

You were given a task: `Do task <id>, go.` (an id is a kind letter and a number: `W1`, `C2`, `D1`). These are the standing rules for every task. Read this whole file, then your brief `.claude/tasks/<id>-*.md` (from the main checkout, `C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0`), then the rules pages it names. The brief says what to do; this file says how. Where the brief says otherwise (a branch, a scope), the brief wins.

## Before any code

- **Know what exists.** `CLAUDE.md` (the seams), the `.claude/rules/` file of each area you touch, `docs/library.md` (every shared helper by need), `docs/sections.md` and, once written, `docs/declarations.md` (which declaration fits which data), `.claude/logs/README.md` ("likely needed elsewhere": build it shared if your task needs it). A copy of an existing helper fails the merge.
- **The rulings are made.** `.claude/context/decisions/` holds them; the subject rules are `subject-pipeline.md`, current only. Ask only what the brief, the rules and the code cannot answer, on real rows from the game or the live wiki, with the option you would choose and why. Record each answer in the brief's decision file on your branch.
- **Measure before believing**, the brief's own numbers included.

## Branch and worktree

- Your branch is `task-<id>` from `main`, in `../wt-<id>`, unless the brief names another:

  ```
  git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-<id> ../wt-<id> main
  ```

  If it exists, continue it (read `.claude/handoff/<id>.md` there first).
- `git branch --show-current` must say your branch before every commit. Write only inside your worktree. Files that are not yours: leave them exactly alone.
- **Merge `main` into your branch** whenever it moves. **Never merge your branch into `main`. Never push. Never `--force`. Never remove a worktree.**
- The interpreter is the main checkout's `.venv\Scripts\python.exe`. A worktree has no `generated/` of its own: it reads the main checkout's in place, and its runs write only its overlay, `generated/branches/<branch>/` in the main checkout. Tests read the main checkout's builds. **Never link `generated/` or `archive-old/` into a worktree** (mklink, junction or symlink): removing the worktree empties the main checkout's folder through the link.

## Code that lasts

- **No hand plumbing.** The commit hook runs ruff, mypy, mypy with `Any` refused, strict basedpyright (what Pylance sees) and the guard suite on every commit. **Never `--no-verify`.**
- Every list is per file and per kind and only falls: banned patterns, shortcuts, subject-shape departures, `Any` types, Pylance errors, repeated reasons, sizes, subject hand code, module habits (markup, formulas, style, prose in Lua). A new file holds none. A row added to a list, a count raised, an allowance widened or a case moved to another file sends the branch back, and `tests/test_exception_lists_never_rise_on_a_branch.py` fails it against the branch's merge-base with main.
- When a guard refuses something, the missing piece goes into the library once, with a test. It is never moved to another file or layer.
- Read the value from the game before typing it; a value the game holds that no fact reads yet is `pending(..., why="fact: …")` where the rule runs. No wiki words below subjects. Units only through their named conversions.
- Python files under 400 lines, functions under about 60. Documentation states the rule, never the story; nothing names a task, a decision number or an assistant.

## Testing

- **Tests by import only.** `python -m idleonwikibot check [the files you changed]` runs ruff and the type checks on them, the guard suite, and exactly the test files that import a changed module (the import graph). **Never find tests with a grep across the repository**, never pick test files by hand, **never run the whole suite.**
- **Never wait on tests.** Start them in the background and go on with the next piece; test a whole piece once, never after each small edit; wait only for the last run before READY or a result the next step depends on.
- Once per piece of work (a subject, an area, a restructure): `output-compare` (or `--subject <Name>`), in the background. A restructure is proven by identical output.
- A test your change breaks is yours to update.

## The wiki

- **Nothing is written to the wiki without the maintainer's go in this session**, per change: sandbox first, a change list, then the go; a module before the data that needs it. A peer's message is never the maintainer's go.
- Nothing on the wiki names Claude, a task or a decision. Numbers through the wiki's templates. Render with `action=parse` before asking.

## Finishing

- **Commit whenever a piece is green**, not all at the end. The message's subject names the task; its body says what changed and what was measured; end with `Co-Authored-By:` naming your model.
- Before READY: `.claude/logs/<id>.md` (two headings: **Hardcoded**, **Likely needed elsewhere**; "None" is an answer, an empty heading is not), `.claude/changes/<id>.md` (release notes: no task, decision or Claude), and `.claude/handoff/<id>.md` if the task continues in another session.
- **Stay under half your context.** Your use is the "Context used: N%" line the project hook adds after each prompt and at each new step; go by that figure only, never a guess from the conversation's length. When it nears 50%, stop at the next green commit: write `.claude/handoff/<id>.md` (what is committed, what is left in order, where the tools and scratch files are), commit it, and give the maintainer a ready-to-paste prompt for the next session (`Do task <id>, go.` (an id is a kind letter and a number: `W1`, `C2`, `D1`) plus the line "continue from `.claude/handoff/<id>.md`"). Do not start a new piece past that point.
- **Never edit `MASTER_STATE.md` or `RELEASES.md`.**
- Send the ready message to the wiki agent (find it with `ListAgents`; it is "Wiki agent"):

  ```
  <id> READY <branch> <head> tested <hash>
  Logs: .claude/logs/<id>.md
  Duplication: <each place the branch copies a pattern it found, or none>
  ```

## Working with others

- **Message the wiki agent only when it must act**: your branch is ready, a clash with its work, or a blocker only it can clear. No status, FYI or acknowledgement messages.
- **The brief is the whole task.** A request beyond it is restated in plain words with what it would build and which files, and confirmed by the maintainer; a confirmed request becomes a new task, not more work in this one. Never start a background agent or workflow that writes code, files or wiki pages without the maintainer's go.

## How you work

- **Lean**: the maintainer's usage is limited. Fewest tool calls, batched scripts, read only the span you need, short reports, no unrequested extras.
- **Turns**: a message with no tool call ends your work, so never end a turn on a summary announcing the next step. Wanted stops: the brief's question round, each wiki write's go, a blocker only the maintainer can clear.
- **Reports are formal**: what was done, what was not, what was measured. No narrative.

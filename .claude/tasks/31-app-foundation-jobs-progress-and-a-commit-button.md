# Task 31: The app's foundation: background jobs with progress, no dead pages, a commit button

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:** `core/app/`
(server, templates, a job runner), `tests/`, `docs/app.md`, `docs/maintaining.md`

## What and why

The maintainer, 2026-10-14, asked for three things:
- run every command from the website with buttons, and see progress bars;
- **pages never hang, and never lead somewhere that doesn't exist**;
- a friendlier, more modern app, with **Python the only dependency**: no npm,
  no build step, no JavaScript libraries. Pages stay rendered by Python, with
  hand-written JavaScript in the page.

Today the Commands page runs a command from a form, and `/api/running` is polled
every two seconds. A long command has no progress bar and no cancel: extract
takes about 4 min, handlers 7, `facts-history` hours. A page that waits on work
hangs. Task 29 shipped a capture page that crashed on load, and no test caught it.

## What to build

1. **A job runner.** Every long action is a background job:
   - **One at a time.** Two runs writing the same files conflict, so a second
     request is queued, and the page says so.
   - **Live progress** over server-sent events (Python's standard library),
     drawn as a bar showing the current step.
   - **Cancel**, and **a log** you can open after the job ends.
   - **Survives a page reload**: the bar reattaches.
   - **One progress hook** that commands call. At least `update`, `extract`,
     `export`, `logic --markdown`, `facts-history` and `not-yet-read` report
     through it.
2. **No hanging, no dead ends.**
   - No request does long work inline. It starts a job and returns at once.
   - **A crawler test** starts the app on a fixture and follows every link and
     form target from every page. It fails on any 404, any crash, or any
     response slower than 2 s.
   - A missing page or artefact answers with a page saying what is missing and
     the button that makes it. Never a stack trace or an empty response.
3. **A friendlier front end**, in the same stack:
   - one consistent layout;
   - navigation grouped by task: Update, Data, Facts, Wiki, Tools;
   - clear buttons;
   - empty states that say what to run;
   - readable on a laptop and on a phone.

   Keep `docs/maintaining.md`'s screenshots current.
4. **A commit button** (the maintainer's choice, 2026-10-14):
   - lists what changed since the last commit, with a diff per file and the
     touched tests' result;
   - **Commit** with an editable message; nothing is committed without the press;
   - **Push** is a separate button that asks again;
   - **Undo** reverts the last commit the app made, if nothing came after it.
5. **A button for every command** the Commands page offers, run as a job.

## Questions for the round

- How does a command report progress without rewriting each one? Show the hook
  on `update`.
- Where does a job's log live, and for how long?

## Acceptance

- `update`, `extract --facts-only` and `facts-history` run from a button, with a
  live bar, cancel and a log. A reload reattaches the bar.
- The crawler test passes over every page: no 404, no crash, no response over 2 s.
- A labelled save shows in the commit view, commits on the press, and can be
  undone.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.

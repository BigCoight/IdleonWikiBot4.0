# Task 32: Update day and publishing, from the app

**Model:** Opus · **Effort:** `medium` · **Size:** L (part 0 first) · **Depends on:** Task 31
(jobs, progress, commit button) · **Touches:** `core/app/`, `core/store/` (the
update report), the app wiring of the wiki publish commands, `core/tools/` (a
`new-fact` draft), `tests/`, `docs/maintaining.md`

## What and why

The maintainer, 2026-10-14, wants a streamlined update day, all in the app:
- update the game, press **Run update**, and see every new repository and
  possible fact;
- see which repositories, facts and wiki subjects changed;
- publish the changelog and the changed subjects to the wiki.

## What to build

0. **No page stalls on real data** (the maintainer, 2026-10-14: "we should never
   have stalls"). `/changelog` builds its whole comparison inside the request:
   **32.8 s** on 1.21 to 1.22 (`views.changelog_context`, which runs
   `build_changelog` and `diff_assets`), recomputed on every visit. Task 31's
   crawler test runs on fixtures, where every page is fast, so it missed this.
   - **Measure every route on the real 1.22 archive** (the crawler, run against
     main's data rather than a fixture), and list each one over 2 s.
   - **Each slow page is computed once, by a job:** the first visit starts a
     Task 31 job with progress and shows the bar; the result is cached on disk,
     keyed by the two captures' hashes and the code's format and renderer
     versions; later visits read the cache in under a second.
   - **A crawler mode against the real archive**, marked `archive`, that fails
     on any page over 2 s once its cache is warm.


1. **An update page per build.** It is the app's front page after a new build.
   - It detects when the installed game is a build not yet captured, and offers
     **Run update** as a Task 31 job. Downloading the game stays the
     maintainer's job, because it needs his Steam login.
   - When the update is done, the page shows:
     - **new** tables and code ("Not yet read", filtered to the build);
     - **changed** repositories, facts (from `facts-history`) and wiki subjects;
     - what **broke**.

     Each entry links to where it is fixed: Label, Capture or `/facts/code`.
   - **A checklist per build that keeps its state:** captured, new tables
     labelled or set aside, facts captured, changelog published, subjects
     published, images uploaded, committed. A half-done update resumes where it
     stopped.
2. **Publishing to the wiki from the app:** the changelog, the changed subjects
   and new images.
   - Every publish follows the maintainer's standing rules:
     - **sandbox first**;
     - a red and green **change list**;
     - **his explicit go for each batch**;
     - a chain that **stops at the first failure**.
   - Each publish button shows exactly what will change, and asks to confirm.
   - Credentials stay in the file beside the checkout. The app never asks for a
     password or shows one.
   - It calls the existing publish commands (`wiki-update`, `wiki-files` and the
     changelog publisher), which the wiki agent owns. Wire them up; don't rewrite
     them. Anything they lack goes to the wiki agent as a brief.
3. **`new-fact`, as a command and a button.** For the facts no shape fits: from a
   string in the code, it drafts a fact declaration, its model, a test and a
   one-row repository, the way `new-repo` drafts a table's.
4. **A question button** that files a column or fact on the developer question
   list.

## Acceptance

- `/changelog` on 1.21 to 1.22: the first visit shows a progress bar and never
  waits inside the request; later visits answer in under a second. Every
  route on the real archive answers in under 2 s with a warm cache.

- On 1.22 against 1.21, the update page lists what's new, changed and broken,
  and every link opens.
- One publish runs end to end into the sandbox: change list, go, publish, and a
  stop on a forced failure. **No live wiki page is written in this task.**
- `new-fact` drafts files that pass `ruff` and `mypy`, and their test passes.
- The checklist survives an app restart.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.

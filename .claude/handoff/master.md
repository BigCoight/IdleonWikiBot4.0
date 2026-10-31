# Master handoff — 2026-10-28

Read this first, then `CLAUDE.md`, `.claude/standards/merge_review.md`, `.claude/context/decisions/manageable-code.md` and `.claude/context/decisions/subject-pipeline.md`. The board is `.claude/MASTER_STATE.md` ("Wiki task board"); finished tasks are in `.claude/archive/finished-tasks.md`. Your memory index (`MEMORY.md` in the session memory folder) holds the standing rules; the ones that matter most are listed below.

## The role

You are the wiki agent / master for IdleonWikiBot 4.0 (main checkout `C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0`, branch `main`, GitHub `BigCoight/IdleonWikiBot4.0`, `gh` at `C:\Program Files\GitHub CLI\gh.exe`). You write briefs and prompts, review and merge workers' branches, push `main`, archive tasks, remove worktrees, keep the docs true, and tick the GitHub issues. Workers do the code in their own worktrees (`../wt-W<n>`); they never push.

## Where the project is: a cleanup, then features

The maintainer stopped feature work on 2026-10-26 for a cleanup ("the job is to get the work done and have it manageable"). The register of findings is `.claude/context/review/register.md` (W97); the rulings are in `context/decisions/manageable-code.md`. No milestones in this project.

| Task | State | Notes |
| --- | --- | --- |
| W102 | **Running**, worktree `wt-W102`, branch 20 commits ahead of main | Every subject rebuilt once (hardcoding, typed rows, joins in Views). Arcade is the approved model (`subjects/world_2/arcade/arcade.py`). Caverns pilot in progress, then a bonus list, then all three shown to the maintainer before rolling out. Spelunking early (for W110). Asked to make model width checks accept missing trailing unread columns (Arcade on O1.89/O2.25). `Module:Arcade` must change before the first Arcade data send (isPercent, func, x1, x2 dropped; reducedCosts → costToMaxReduced): sandbox, change list, go, module then data. |
| W107 | **Continuation pending or running**, `wt-W107`, 52 ahead, last commit "handoff closed" | Every fact declarative; maintainer ruled no exception list. First part merged. Read `.claude/handoff/W107.md` on the branch; merge when READY. |
| W108 | **Probably ready**, `wt-W108`, 2 ahead ("known failures, docs, logs and change note") | Guards that run themselves: guard suite, pre-commit hook, GitHub Actions, `health`, `tests/KNOWN_FAILURES.md` generated, facts-history safe against a mid-run merge. Check its branch and ask the session for its READY message. |
| W109 | After W108 | Split the 22 long test files; W101's split tools as commands. |
| W106 | After W102 and W107 | Core reorganised (core/wiki split by job, page builders to subjects, layer order, core/tools audit, old article pipeline retired), commands to a few verbs, `wiki/` as a mirror by place, the slow app routes. |
| W110 | Follows W102 subject by subject | Subject modules on Module:GameTable; Cargo only where queried; Spelunking first, shown to the maintainer before the second. |
| W96 | Held for the cleanup | Tournament: one reading per build, past seasons kept, the Action's record first, the Raid column back. |
| W94 | **Paused**, `wt-W94` (51 ahead) | Logic on the wiki. Resume after the cleanup; it must pass the new gate. Its Logic sandboxes are kept on the wiki. |

After the cleanup (the maintainer, 2026-10-28: cleanup first), the GitHub issues as five tasks: **small page fixes** (#9: 2, 9, 16, 17, 20, 24, 25, 26; #6 Pet Mart blue gems; Sonnet, M); **changelog and History** (all of #10; #9: 1, 4, 5, 7, 8; Opus, L); **drop tables** (#9: 10 to 15, 22; Sonnet, L); **bonus tables** (#9: 18, 19, 21, 23; #6 Alchemy speed and the unread bonuses; Opus, L; found 2026-10-30, all to include: 62 of 79 bonus-giving pages have no bonuses section (4,107 bonuses; Nametags, Sushi Station, Helmets, Jelly Operation…) and 14 use the old `Skillingbonus` template: one `Module:Bonuses` function for a system's own bonuses, one line per page; the bonus list skips texts that write their number out (Sushi Station's Salmon Uramaki, Hamachi Sashimi, Kraken Roll) without reporting them, and tells same-named bonuses apart by repeating the name (`Eggroll (Eggroll)`); **Palette Luck** is no stat in the bonus data though 14 bonuses raise it (Gaming, its Superbits and Palette, Arcade, Exotic Market, Meritocracy), so the Gaming page cannot list its sources); **research only** (#9: 6; #2 the Green Mushroom sprites; Sonnet, S). #9 item 3 is covered by #6's three. Then W90's wiki side, W96, W94.

## The merge routine (every branch)

1. `git fetch origin`, merge `origin/main` into main, then `git merge --no-ff task-W<n>` with the attribution line.
2. Review against `standards/merge_review.md` (repetition, hardcoding, sizes, place, subject shape, docs follow the code, the worker's two logs). Send back what fails.
3. Run only the touched tests plus the guard tests (`test_banned_patterns`, `test_identical_functions`, `test_package_habits`, `test_library`, `test_file_sizes`, `test_subject_shape`). Never the full suite unasked. A failure listed in `tests/KNOWN_FAILURES.md` is not re-checked on main.
4. If `docs/library.md` is stale after a merge, `python -m idleonwikibot library` and commit.
5. Copy the worker's `.claude/logs/W<n>.md` entries into `.claude/logs/README.md` (strike ones built).
6. If fact files changed, `facts-history` must be re-run on a settled main (about an hour); nothing merges into main while it runs, or its history goes stale (W108 fixes this).
7. Push main. Remove the worktree without `--force` (copy any untracked file worth keeping into main first, then delete it by name) and `git branch -d`. Archive: `python .claude/handoff/master-tools/archive_task.py W<n> "status"`, commit, push.
8. Every ten merges: run `health` (once W108 lands), compare, and file a review-only task if a number rose.

## Standing rules (from memory; the ones that bite)

- Every wiki write needs the maintainer's go, asked after a dry run or change list; a directive is not a go. Widely used pages: sandbox copy, saved once. Cargo tables rebuilt in place, never a staging table (the client refuses `createReplacement`).
- Nothing runs automatically; the maintainer starts runs (extract, update, facts-history, server fetch).
- No Claude, task or decision numbers on the wiki or in shipped text.
- Workers message only when action is needed; message a worker only to act.
- Be lean: fewest calls, batched scripts, short reports. Rate each task's model and effort from the work left, argued.
- Never `--force` past untracked files without asking; never bulk-delete untracked files.

## Loose ends waiting for the maintainer

- **W95's worktree** (`wt-W95`) holds 11 draft copies whose live versions are in main: force-remove? (asked, no answer).
- **W84's upload records** (`generated/exported/latest/uploaded/`, `_uploaded.json`) are copied into main uncommitted: commit into `latest/` or keep local? (asked, no answer).
- **Drafting-page loops on the wiki**: 5 groups (Bonus Layouts, Pack Mule, Pack Mule Guide, Subject Modules, Tab Box) link to each other, so the sandbox delete refuses them; blanking one page per group would free 22 pages and 7 module sandboxes (asked, no answer). 13 drafting pages are used by `User:Wekhter/sandbox` and stay. 4 pages are not in the bot's ledger and need deleting by hand if wanted.
- **The stopgap redirect** `File:Halloween Pumpkin (Premium Helmet).png` is no longer needed (W103 landed); the bot cannot delete a File: page, so the maintainer deletes it by hand if wanted.
- **Cloudflare**: the "More Bot Control" rule blocks the exact Chrome 151 Windows string; advice given: action to Managed Challenge, block scrapers by ASN or rate limit.
- **Uncommitted on main**: `idleonwikibot/reports/maps*` (regenerated by an update run), `wiki/_bot_pages.json` (the sandbox deletions' ledger entries). Look before committing.
- `wt-enemy-history` (2 ahead, 4 days old) and `wt-sources` (another agent's) are not yours to remove without asking.

## Starting the next session

Paste into a fresh session (Opus, `/effort high`):

```
You are the master (wiki agent) for IdleonWikiBot 4.0, taking over. Main checkout C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch main). Read .claude/handoff/master.md first, then CLAUDE.md, .claude/standards/merge_review.md and the two decision files it names. Check git status, the worktrees and branches, and the board; ask the running workers (W102, W107, W108) for their state only if their branches don't say. Reply with a short status and wait for the maintainer.
```

- **The `guards` GitHub workflow runs by hand only** (2026-10-31: it failed on every push and mailed the maintainer). Turn `push:`/`pull_request:` back on in `.github/workflows/guards.yml` once a manual run on main is green; the commit hook runs the same checks meanwhile.

- **Fold the remaining single-module folders** (198 on main on 2026-10-31, across models/repos/subjects/facts) in one restructure after W115, by `move-places`, proven by identical output; W115 folds the ones it touches as it goes.

- **Spelunking floor calculator (started 2026-10-31, not live).** Reader feedback: an infinitely scaling last object's POW lines (100% to 5%) should follow the reader's floor. Sandbox: `Template:SpelunkingTable/Row/sandbox` (for `InfinitePowScaling=1`: a `gtc-container` with a Floor box `{{GameCalculator|type=number|id=floor<Tunnel>x<Ordering>|default=<MinimumDepth>|min=...}}` and six `type=plain|format=game` fields, formula `PowRequirement * share^(5/3) * PowMulti^max(0, floor<T>x<O> - MinimumDepth)`, the page category `Pages using gadget GameCalculator`), `Template:SpelunkingTable/sandbox`, test page `User:BigCoight/sandbox/Spelunking floor`. Renders with 0 errors and the right default values. **Open:** the GameCalculator gadget does not convert the fields on page load (they convert only when `wikipage.content` is fired again by hand), and once converted, changing the floor does not recompute the lines. Next: compare with a page where the gadget works (a GameTable level box), check whether the collapsed table (`mw-collapsible mw-collapsed`) or the container scope is the cause. The formula should later come from the game's rule (the rule machinery), not the template. Fits W110's Spelunking item.


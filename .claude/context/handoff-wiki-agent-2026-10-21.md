# Handoff: the wiki agent, 2026-10-21

For the next session that takes the wiki agent's role on IdleonWikiBot 4.0. Read this, then `.claude/standards/wiki_editing.md` (the guide), then the W board in `.claude/MASTER_STATE.md` ("Wiki task board"). Your memory index (`MEMORY.md`) loads by itself; it holds the standing rules below in detail.

## The role

- Own the W task board: write briefs (`.claude/tasks/`) and dispatch prompts (`.claude/prompts/`), rate each task's model, effort and size **from its own work** (no default; Opus only for open-ended code tracing or design; L only for multi-session work), and argue the rating in the prompt.
- Merge finished W branches into `main`, then **push** (fetch, merge `origin/main` first: the recording workflow commits readings there), archive the task (`.claude/archive/finished-tasks.md`), remove its worktree and branch.
- Check GitHub issues (`BigCoight/IdleonWikiBot4.0`, with `"C:\Program Files\GitHub CLI\gh.exe"`) on every merge: file new items into the task covering the same aspect, comment which task took each, tick boxes only for items verified live.
- Relay between workers and the Master Architect (the bot side). Message peers only when they must act.
- Fix live wiki issues yourself when small, **always with the maintainer's go**.

## Standing rules (the ones that cost the most when broken)

- **Every wiki write needs an asked go.** Show the dry run or change list, ask, wait. An instruction ("do it yourself", "fix this") authorises the work, not the write. Data sends: diff **every table, row and key** against the live page first and stop on anything unintended (a page built where a fact failed once wiped the Coral Kid costs).
- **Never start a run automatically**: no scheduled or triggered update, extract or wiki write.
- **Code that lasts** (guide section): workers use the core library, read from the game instead of typing, no one-off scripts for lasting work, every change makes the next build's update faster. **Review each worker's diff at merge** and send back one-off code, duplicated helpers, hand-kept game data, committed generated data (W62 committed a 75k-line draft data page; removed).
- **Tests check invariants on every build, never one build's values**; no test names a build number. Do **not** re-extract an old build after merges to satisfy pinned tests (W72 removes them). Regenerate the **current** build's facts after a merge that changes facts.
- **Overrides' claims about the game are tested on every build** (the Spelunking chapter 7 "padding" override dropped Chapter 7 on 1.23).
- **Game text against game effect**: show the applied value, keep the game's text, add a generated note; report to issue #2 with a go.
- Don't bundle unrelated work: one task, one deliverable that can ship alone. (W62 held eight jobs and shipped nothing to `main` for days.)
- Lean: few calls, batched scripts. **Write scripts to files** (the Write tool), not bash heredocs: heredocs mangle `\0`, `\\n` and quotes here.

## The board (2026-10-21)

| Task | What | Rating | State |
| --- | --- | --- | --- |
| W69 | `Changelog/<build>`: one nested page per build (area → system → Changed/New → row → field → sub-field), one module call, gameplay only; guards for broken repositories | Opus, high, L | Ready. Holds the 1.23 changelog (see below) |
| W70 | Game text against game effect (shown and found automatically); issue #2's three bugs written up for Lava | Opus, high, M | Ready |
| W71 | Pictures and bonuses left by W62 (hand picture names, shop cuts, SCP 4745, 141 unread bonuses, the animation test) + issue #8's Genie Lamp picture, duplicated More Coral row, Jade Gain list | Sonnet 5.5, medium, M | Ready |
| W72 | Facts that hold across builds (`facts-history` classified, shapes hardened) and tests of invariants; no re-extraction after merges | Opus, high, L | Ready; agree shape/evaluator changes with the Master Architect |
| W73 | Issue #8: Exotic Market limit sources, Summoning doublers, Gambit and Singularity calculators, portal requirements on each world page | Opus, high, L | Ready |
| W61 | How pages look: GameTable table calculator, item pages, infobox, tabber (and a sitewide no-tabs option), DPL tables, `Usedin` rows, Alchemy page speed, Spelunking tunnel padding | Sonnet 5.5, high, L | Parked |

No worktrees are open. Nothing is running.

## Open threads

- **1.23 changelog**: built locally and checked; 41 gameplay pages picked with the maintainer, but the maintainer chose the new nested page instead (W69). Don't upload the per-repository pages. Mock-up: `.claude/context/changelog-mockup-nested.html`.
- **The hotfix build**: Lava fixed the tier-7 artifact bug in a hotfix; issue #8 says the Steam hotfix also removes `Tome Immortal Nametag` from the Slab. The hotfix is **not captured**. When the maintainer has downloaded it: run `update`, then follow `.claude/prompts/standing-update-day.md` (checklist, facts, changed pages only, changelog last). Then issue #8's two Slab items (remove the nametag; the tabber's group numbers follow the total).
- **For the Master Architect** (its session was not open): `.claude/context/for-the-architect-update-speed.md`: the parallel rebuild in `update`, facts re-run only where their code changed, one shared extracted copy for worktrees, fragile facts first, W64's hardening list, W67's three gaps. Send it as one message when its session is open.
- **Issue #6**: open items are the free blue gems (bot side), Alchemy's load time and the tunnel padding (W61), SCP 4745 and the unread bonuses (W71). **Issue #2**: the three bugs (W70). **Issue #8**: W73, W71, the hotfix.
- **Talent attack GIFs** (asked 2026-10-20): a quick check found no clean path from the code (attack numbers are inline in event handlers; targeting reads live state). Not filed; the next step, if wanted, is an Opus trace of two talents.
- **Decisions still waiting on the maintainer** (older): the title-case test's two lowercase titles (`Module:BitDisplay/bits.json`, `Template:CompanionTable/price`); deleting W42's four sandbox pages; re-uploading the Bunny and Trench Fish GIFs.

## How a merge goes

1. The worker reports merge-ready (or the maintainer says it is done; workers often don't message).
2. Read the diff stat and the new code against "Code that lasts". Look for committed generated data and hand-kept tables.
3. `git merge --no-ff <branch>`, check `handover.read()` (the `wiki/` manifest: only handed-over pages; no article or `data.json` copies), regenerate the current build's facts if facts changed, run the touched test files only.
4. `git fetch` + merge `origin/main`, `git push origin main`.
5. Archive the task, tick verified issue boxes, file the residue as small tasks, remove the worktree (`--force` only with the maintainer's say when it holds untracked drafts).

## Useful commands

`update`, `update-checklist --version N`, `extract --version N --facts-only`, `facts-history`, `wiki-update --version N --only <page>` (dry by default) and `--changed-only`, `wiki-data`, `wiki-files --version N --file NAME=ASSET`, `wiki-sandbox --write`, `wiki-purge`, `wiki-check`, `wiki-changes OLD NEW --rebuild` + `wiki-upload --tree changes`, `unread-bonuses`, `sprites`, `wiki-animations`. The wiki client (`core/wiki/client.py`): `revisions`, `rendered`, `rendered_with` (TemplateSandbox render, saves nothing), `edit`, `upload`, `purge`, `embedded_in`; log in with `w.log_in(*upload.credentials(None, None))`, never open the credentials file. Save errors (`DBQueryError`) are transient: check the revision and retry once.

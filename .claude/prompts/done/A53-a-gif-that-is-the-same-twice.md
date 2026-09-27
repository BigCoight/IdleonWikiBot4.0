# Dispatch prompt - Task A53

| | |
| --- | --- |
| **Task** | 53 - A GIF that is the same twice |
| **Brief** | [`.claude/tasks/A53-a-gif-that-is-the-same-twice.md`](../../tasks/done/A53-a-gif-that-is-the-same-twice.md) |
| **Model** | **Opus** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** May take a worktree. |

**Why this model, for a one-line cause.** The diagnosis is done and handed over,
so this is not a search. It is Opus because of what sits around the fix: the file
is **vendored** and its docstring says the algorithm is untouched *deliberately*,
warning that this is exactly the code that is easy to tidy into a subtle colour
shift. A worker that makes the bytes stable and the pixels wrong passes every
check named here except the one that matters, and nobody would notice until a
monster looked off.

**Why S.** One function, and the cause is already measured.

**Why now.** `archive capture` is filing sprite exports into an archive that
cannot be regenerated. Every day this stands, more captures are archived that
can never be reproduced.

**The traps worth naming at dispatch.**

1. **`random.seed()` at module scope is not the fix.** It mutates global state
   for every caller in the process and makes the output depend on import order.
2. **Byte-stable is not the goal; byte-stable *with the same picture* is.** The
   acceptance criterion is deliberately two-part.
3. **The 590 figure is from a full export.** A worker proving it on ten files has
   not proved it.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 53 - A GIF that is the same twice
BRIEF: .claude/tasks/A53-a-gif-that-is-the-same-twice.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/archive.md -- why a capture must be regenerable.
   - core/sprites/transparent_gif.py, whole file. It is 181 lines and you are
     changing its algorithm; read the docstring first, it argues against you.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. REPRODUCE BEFORE YOU FIX. The cause is handed to you; confirm it yourself.
   - Encode the same frames twice and diff. Then seed the RNG and do it again.
   - **Keep a pre-change export of at least 20 GIFs** spanning idle, walking and
     death. It is the only way to prove at the end that the picture did not move.
   - Do not trust the brief's numbers without re-taking them.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **Show the options as diffs, not descriptions.** At minimum: a deterministic
     search for an unused colour, and a `Random` seeded from the frame's content.
     A description of an approach cannot be judged; a diff can.
   - Say which you would choose and why, then let it be overruled.
   - Name what the transparency colour must satisfy, so the choice is judged
     against the real constraint and not against taste.

4. RECORD THE ANSWERS.
   - Decision -> `.claude/context/decisions/archive.md`, with the reasoning.
   - **The module docstring is part of the deliverable.** It currently says the
     algorithm is untouched. After this task that is false. Say what changed and
     why, so the next reader does not restore the bug as a fidelity fix.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-53-<short-slug> ../wt-53 HEAD
         cd ../wt-53
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **The picture does not move.** That is the rule this task is under, the way
     "no byte moves" governed Task A48.
   - Seeding a module-global RNG is not acceptable; it changes behaviour for
     every other caller in the process.
   - This is the only unseeded RNG in the codebase -- every other use is
     `random.Random(20260829)` or seeded by name. **Follow the convention that
     already exists rather than inventing a second one.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Two full sprite runs, 590 of 590 byte-identical.** Paste the count. Not a
     sample -- the whole export, both times, into two different roots.
   - **The picture is unchanged**: for your 20+ kept GIFs, every frame's RGBA
     pixels equal the pre-change output. Paste the comparison.
   - `reports/sprite-grids.md` and the console summary are unchanged. Paste the
     diff proving it.
   - The test count has not fallen, and there is a new test that would have
     caught this: the same frames encoded twice are equal.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - The measurement goes to `.claude/context/state/structural.md`, beside the
     asset-family nondeterminism it is **not** an instance of.

9. FINISH: write `.claude/changes/A53-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format: false`** -- no exported format changed, but say
     plainly in the fragment that **every GIF's bytes move once**, so the next
     comparison across this boundary is expected to show art churn.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```

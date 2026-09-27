# Dispatch prompt - Task A62

| | |
| --- | --- |
| **Task** | 62 - An NPC knows where it stands |
| **Brief** | [`.claude/tasks/A62-an-npc-knows-where-it-stands.md`](../../tasks/done/A62-an-npc-knows-where-it-stands.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Check against Task A61** before starting -- see below. |

**Why this model.** The join is found, measured and handed over, and the design
question the maintainer was unsure about is settled by the data rather than by
taste: eight NPCs stand in more than one map, so the derived field is a list.
What is left is a model field, a repository, and the discipline not to resolve a
disagreement -- which the brief states outright.

**Why S.** One field, one join, both ends already exported.

**Why now.** Task A60 made this checkable for the first time and the check has
never been run in the pipeline. 10 NPCs stand in a named map and carry no
location; 5 more disagree with the map they stand in and nobody sees it.

**Parallel safety.** Task A61 is `core/extract/resources.py`,
`mbs_resources.py`, `mbs_types.py` and `core/store/sprites.py`. This task is
`models/`, `repos/npc/` and whatever reads `_maps.json`. **Likely disjoint, but
61 rewrites how a sprite's animations are read, and this task depends on
`animationFromCode` — which comes from map code, not from the resource table.
Confirm that before assuming.** If 61 is live, say what you checked.

**The traps worth naming at dispatch.**

1. **Do not resolve a disagreement.** `Trappers Folly` against `Trappers
   Folley` is the developer's own inconsistency and nothing here knows which was
   meant. This project has a test named
   `test_a_disagreement_is_kept_rather_than_resolved`; that is the rule.
2. **Do not overwrite the declared field.** It is the game's word, and after
   this it must be byte-identical for all 121 rows.
3. **An empty list is the right answer for 26 NPCs.** Six of them declare a
   location and appear in no map -- seasonal event NPCs. Inventing a placement
   for them is the failure.
4. **`MapSceneRepo` already has a `mainNpc` field.** A third opinion added
   without reading the second is how a repository gains contradictions.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 62 - An NPC knows where it stands
BRIEF: .claude/tasks/A62-an-npc-knows-where-it-stands.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/identification.md -- decisions 22 and 24.
   - core/store/npcs.py -- how Task A60 joined NPC art by the resource table's
     own word, and the standard of proof it held itself to.
   - repos/npc/npc_repo.py and the NPC model -- where the field goes.
   - repo/Misc/MapNameRepo.json and MapSceneRepo.json in an export -- the
     internal-to-display join, and the mainNpc field you must reconcile with.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - `_maps.json` needs a capture extracted by Task A60's code or later. 1.20d's
     sections were re-extracted on 2026-08-31 and have it; an older version does
     not, and re-extracting is 45 seconds.
   - Confirm: 121 NPCs, 95 placed, 8 in more than one map, 26 unplaced of which
     6 declare a location, 80 of 85 agreeing and 5 disagreeing.
   - **Read what `MapSceneRepo.mainNpc` says** before you add anything. If it
     agrees, say so; if it disagrees, that is a finding.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - The maintainer said *"two fields, repo and map if needed, not sure though"*.
     **The brief argues for two and for the derived one being a list** -- bring
     the shape as a rendered row for `Clown` (three maps), `Obol Altar` (a
     comma-joined declaration) and `Game Message` (nothing at all), so the
     decision is made against the awkward cases rather than the easy one.
   - Ask what the field is called, and whether the display name, the internal
     name, or both belong in it.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decision -> `.claude/context/decisions/identification.md`, with reasoning.
   - The five disagreements are a finding about the game's data. They go where a
     reader meets them, and into `.claude/context/state/`.
   - **Task A61 may be running.** Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-62-<short-slug> ../wt-62 HEAD
         cd ../wt-62
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **The declared `location` is not touched.**
   - **A disagreement is recorded, never resolved.** Do not correct spelling in
     either direction.
   - **An NPC in no map gets an empty list**, not a nearest guess.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Counts pasted**: placed, multi-map, unplaced, agreeing, disagreeing.
   - **The 8 multi-map NPCs list every map.** Paste `Clown`.
   - **The 5 disagreements survive**, and are reported somewhere a reader meets
     them. Paste them.
   - **The declared field is byte-identical for all 121 rows.** Paste the check.
   - **A data diff of the export** showing the only change is the new field.
   - The test count has not fallen, and there is a test that an NPC in two maps
     keeps both.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A62-<slug>.md`, then commit and stop.
   - `bump: minor` -- a repository gains a field. **`format: true`** if the
     keyed export's shape changes, which adding a field to a model does; measure
     it and say so rather than guessing. **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know -- including what `MapSceneRepo.mainNpc`
turned out to say.
```

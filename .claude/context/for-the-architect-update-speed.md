# For the Master Architect: update speed (the maintainer, 2026-10-17)

Send this as one message when its session is open. The maintainer agreed all of these; **never automatic**: no update, extract or wiki write starts on its own.

1. **`update` rebuilds the previous build in a second process** alongside the new build's extract; only the final diff waits for both (1.23's run peaked at about 1.8 GB; two at once is about double).
2. **Facts re-run only where their code changed**: each fact reads one region of the bundle; fingerprint the region and re-run a fact only when it changed (a full `--facts-only` is 4 to 5 minutes; a hotfix should take seconds). The same for exporting repositories: only those whose sections changed.
3. **One shared, read-only copy of each build's extracted sections and facts for every worktree**, instead of each worktree extracting again (about 5 minutes each; stale or missing facts in worktrees failed tests and reruns all week).
4. **Fragile facts first**: a list of the facts that break most often (with the hand readers Task 36 migrates), checked first on update day.
5. **From W64's record** (`.claude/context/decisions/fact-breaks-build-1-23.md`): completeness counts on `Each` pieces; `retired_in` for a rule the game removed; holes accepting a bounded expression where a constant was; repositories that build no rows saying so in the update report; the server snapshot taken in `update`, or the report saying the build has none.

The wiki side (checking only changed pages and subjects, the update-day checklist, fact breaks contained) is W66.

## Also, from W67 (2026-10-19)

6. Toilet Paper Postage multiplies each "…Eff" stamp total inside `StampBonusOfTypeX`, which the stat resolver does not descend into.
7. Apocalypse Chow is `TalentCalc(146)` in `SkillStats.CookingEfficiency`, a branch `stat_formulas` does not capture.
8. The `tiny_cog_roll` fact reads only 1.23's loop, so 1.22 has no record (5 tests in `test_wiki_world3_tables.py` fail on 1.22).
9. `clamworks_class_exp` refuses on 1.23 (its piece matches nothing); `test_cost_formula.py::test_every_coral_cost_formula_is_the_games_rule` fails on main.

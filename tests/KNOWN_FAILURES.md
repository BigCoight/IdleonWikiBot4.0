# Known failures on `main`

A worker does not re-run `main` to see whether a failure listed here is its own: it is not. A failure not listed here, in a test the branch touches, is the branch's. The list only shrinks; a new failure on `main` is fixed the same day or becomes the next task ([`standards/merge_review.md`](../.claude/standards/merge_review.md), "Keeping it this way").

Measured by one full run on `main` at `0c512460` (2026-10-27): 491 failed, 8,801 passed, 6 skipped. Since then `6474a94e` fixed the 5 unnamed-capture tests.

| Tests | Count | Cause | Fixed by |
| --- | ---: | --- | --- |
| `test_fact_invariants.py` (history, every later build, newest build, value fits) | 401 | Stale data, not code: facts added or changed since the facts history was last built ("`<fact>` has no history: run `facts-history --only <fact>`"). | Running `facts-history` (about an hour, started by the maintainer); W108 makes the guard tell data from code. |
| `test_export.py::TestRegistry::test_every_registered_repository_builds` | 54 | A repository a fact publishes builds empty on a build and records no problem (`ClamworksClassExpFacts` on 1.24, `EnemyRules` on 1.00, …). | W101 fixed the class on its last merge (`cd83fc4b`); `EnemyRules` on 1.00 still builds empty with no problem: W107 (its fact). |
| `test_wiki_npc_store.py` (npc, quest, dialogue rows) | 3 | Row keys not passed to their store templates. | W102 (row models and their store calls). |
| `test_a_run_says_what_it_has.py` (half-extracted build) | 2 | The conftest's extraction check changed shape. | W108. |
| `test_port_coverage.py` | 2 | The port generator's output and imports after the move. | W101. |
| `test_app_labelling.py` | 2 | The labelling preview. | W106 (core/tools audit). |
| `test_declared_subjects.py[Tournament]` | 1 | Four season fields empty. | W96. |
| `test_cost_formula.py` coral | 1 | A 2021 build lacks `CoralReef`. | W102. |
| `test_app_crawl_archive.py` speed | 1 | Routes slow after the module move rebuilt the page cache. | W106. |
| `test_no_regex_over_source.py` | 1 | `random_event_loot.py`, `shapes/pattern.py` read code with a regex. | W107. |
| `test_repository_layer_holds_no_wiki.py`, `test_wiki_subjects.py::test_no_wiki_module_reads_a_raw_section` | 2 | Layer breaks. | W102 / W106 (the layer order). |
| `test_imports.py[...map_picture.__main__]` | 1 | A `__main__` module that cannot be imported. | W106. |
| `test_wiki_events.py`, `test_wiki_glyphs.py`, `test_wiki_titles.py`, `test_wiki_worlds.py`, `test_named_columns.py`, `test_friend_bonuses.py`, `test_gem_shop_evolving_bundle.py`, `test_item_routes.py`, `test_item_source.py::TestEndToEnd`, `test_labelling_existing.py`, `test_alchemy_rules.py`, `test_run_rule.py`, `test_export_differences.py`, `test_derivation_is_a_pure_function.py`, `test_no_build_named.py` | 15 | One each; cause not yet read. | W108 reads each and assigns it, or fixes it where it is a one-line cause. |

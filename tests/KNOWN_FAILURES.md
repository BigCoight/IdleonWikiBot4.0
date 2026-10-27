# Known failures on main

Written by `python -m idleonwikibot known-failures <junit.xml>` from one full run
(`pytest -q --junitxml=<junit.xml>`). A test listed here is not re-run on `main` by
a worker to compare. The list only shrinks: a new failure is fixed the same day or
becomes the next task.

| Test | Cause | Fixed by |
| --- | --- | --- |
| `tests/test_a_run_says_what_it_has/TestAHalfExtractedBuildSkipsRatherThanFails::test_a_directory_with_no_manifest_is_not_extracted` | Failed: DID NOT RAISE BaseException | unassigned |
| `tests/test_a_run_says_what_it_has/TestAHalfExtractedBuildSkipsRatherThanFails::test_the_skip_names_the_build_and_what_was_missing` | Failed: DID NOT RAISE BaseException | unassigned |
| `tests/test_alchemy_rules::test_a_condition_of_another_kind_is_refused` | Failed: DID NOT RAISE FactNotFound | unassigned |
| `tests/test_app_labelling::test_a_preview_of_undecided_labels_lists_every_reason` | AssertionError: assert {'ok': False,...isting area']} == {'ok': False,...ot exported']} | unassigned |
| `tests/test_app_labelling::test_a_preview_shows_the_files_and_the_rows_and_writes_nothing` | assert False | unassigned |
| `tests/test_cli/TestWithProposalsAndMarkdown::test_a_written_proposal_is_marked_and_warned_about` | AssertionError: assert 2 == 0 | unassigned |
| `tests/test_declared_subjects::test_every_declared_column_has_a_value[Tournament]` | AssertionError: assert ['seasons.maj...s.raid_first'] == [] | unassigned |
| `tests/test_derivation_is_a_pure_function::test_a_re_derivation_is_the_same_re_derivation` | AssertionError:  | unassigned |
| `tests/test_friend_bonuses::test_each_bonus_is_dated_by_the_builds_that_offered_it` | idleonwikibot.core.extract.errors.SectionNotFound: Section '_server_vars_history' was not found in version 1.22. It may  | unassigned |
| `tests/test_gem_shop_evolving_bundle::test_row_0_reads_as_labelled` | AttributeError: 'GemShopEvolvingBundle' object has no attribute 'shop_item' | unassigned |
| `tests/test_imports::test_module_imports[idleonwikibot.core.tools.scenes.map_picture.__main__]` | SystemExit: 0 | unassigned |
| `tests/test_item_routes::test_no_source_is_mined_from_a_repository_that_only_mentions_an_item` | AssertionError: the route package was not read | unassigned |
| `tests/test_item_source/TestEndToEnd::test_a_bundle_read_from_an_archive_extracts` | AssertionError: assert 5 == 1 | unassigned |
| `tests/test_labelling_existing::test_a_new_table_refuses_to_overwrite_its_files` | AssertionError: assert 'idleonwikibot/models/world_5/gaming/gaming_fertilizer/gaming_upgrade.py already exists' in ['mod | unassigned |
| `tests/test_manifest_record/TestAnUnnamedCaptureIsStillInTheRegister::test_a_sweep_can_resume_past_it` | ValueError: capture aaaaaaaaaaaa has no version name in overrides/archive/versions.toml; name it before its history is f | unassigned |
| `tests/test_manifest_record/TestAnUnnamedCaptureIsStillInTheRegister::test_it_gets_a_line_even_with_no_label` | ValueError: capture aaaaaaaaaaaa has no version name in overrides/archive/versions.toml; name it before its history is f | unassigned |
| `tests/test_manifest_record/TestAnUnnamedCaptureIsStillInTheRegister::test_it_is_still_not_named` | ValueError: capture aaaaaaaaaaaa has no version name in overrides/archive/versions.toml; name it before its history is f | unassigned |
| `tests/test_named_columns::test_every_stamp_column_now_says_what_reads_it` | AssertionError: ['bonus_curve'] | unassigned |
| `tests/test_no_build_named::test_no_test_reads_a_build_by_number` | AssertionError: assert ['test_export...orld_maps.py'] == [] | unassigned |
| `tests/test_no_regex_over_source::test_no_fact_reads_the_bundles_source_with_a_regex` | AssertionError: regex where the syntax tree should be walked: [('facts/misc/random_event_loot.py', '<module>'), ('facts/ | unassigned |
| `tests/test_port_coverage::test_generated_files_import_from_the_package` | FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\AJZul\\AppData\\Local\\Temp\\pytest-of-AJZul\\pytest | unassigned |
| `tests/test_port_coverage::test_the_generator_still_writes_the_same_files` | FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\AJZul\\AppData\\Local\\Temp\\pytest-of-AJZul\\pytest | unassigned |
| `tests/test_repository_layer_holds_no_wiki::test_no_repository_or_model_imports_the_wiki` | AssertionError: assert ['repos\\even...elly_repo.py'] == [] | unassigned |
| `tests/test_run_rule::test_an_unbound_term_is_refused_not_read_as_zero` | Failed: DID NOT RAISE RuleRefused | unassigned |
| `tests/test_stated_version/TestACaptureWithNoName::test_a_hash_only_capture_writes_no_row_in_the_version_table` | ValueError: capture aaaaaaaaaaaa has no version name in overrides/archive/versions.toml; name it before its history is f | unassigned |
| `tests/test_stated_version/TestACaptureWithNoName::test_an_unnamed_capture_still_reports_what_the_build_states` | ValueError: capture aaaaaaaaaaaa has no version name in overrides/archive/versions.toml; name it before its history is f | unassigned |
| `tests/test_wiki_events::test_every_edition_names_its_evidence_and_is_listed_once` | AssertionError: assert ['Summer Brea...en 2023', ...] == ['Summer Brea...en 2023', ...] | unassigned |
| `tests/test_wiki_glyphs::test_holds_every_glyph_a_rule_names` | assert ["font 650 ha...'잽' (U+C7BD)"] == [] | unassigned |
| `tests/test_wiki_npc_store::test_every_row_key_is_passed_to_the_store[dialogue_rows-npc_dialogue.py-Module_NPCDialogue.lua-Template_DialogueStore.wiki]` | FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\AJZul\\Desktop\\IdleonWork\\wt-W108\\idleonwikibot\\ | unassigned |
| `tests/test_wiki_npc_store::test_every_row_key_is_passed_to_the_store[npc_rows-npc.py-Module_NPC.lua-Template_NPCStore.wiki]` | FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\AJZul\\Desktop\\IdleonWork\\wt-W108\\idleonwikibot\\ | unassigned |
| `tests/test_wiki_npc_store::test_every_row_key_is_passed_to_the_store[quest_rows-quest.py-Module_Quest.lua-Template_QuestStore.wiki]` | FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\AJZul\\Desktop\\IdleonWork\\wt-W108\\idleonwikibot\\ | unassigned |
| `tests/test_wiki_subjects::test_no_wiki_module_reads_a_raw_section` | AssertionError: raw section reads; read the repository instead: ['core\\wiki\\override_claims.py:41', 'core\\wiki\\overr | unassigned |
| `tests/test_wiki_titles::test_a_new_page_is_named_in_title_case` | AssertionError: named in sentence case: Module:BitDisplay/bits.json, Template:CompanionTable/price, Template:PortalRequi | unassigned |
| `tests/test_wiki_worlds::test_a_feature_carries_the_wiki_s_picture_where_the_rule_names_another` | assert 100 == 130 | unassigned |

Written from one full run in a worktree without its own `generated/` (the suite read the main checkout's builds), 8094 passed, 1137 skipped. Rows whose cause is a missing file, a missing section or a path under a temporary folder may be worktree effects: confirm each on `main` when it is taken up.

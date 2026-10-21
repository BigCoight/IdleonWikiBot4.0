---
task: faster-updates
bump: minor
format: false
renderer: false
---
- **Export in a process pool, with a cache.** `export`, `update` and the previous-build rebuild build repositories in several processes (`--workers`, default: as many as the cores and free memory allow; `1` for one process) and copy a repository from the last export when the content of every section, code fact, repository and source file it read is unchanged (`--no-cache` to skip; `docs/export.md`). The update report lists the repositories it copied. Output is byte-identical to a one-process export of the same build.
- **Extract** runs the resource, map and behaviour pass in a second process beside the rest (`extract --workers`, `update --workers`); the sections written are the same.
- **Update** starts rebuilding the previous build for the comparison when it begins, in a second process, instead of after the new build is archived.
- Measured on 1.23 on a 24-core, 64 GB machine, scratch folder, one stage at a time: extract 475 s in one process and 352 s with the resource pass beside it; export 121 s in one process, 67 s in the pool with an empty cache, 32 s with every repository unchanged. Peak memory: extract 3.6 GB, export 0.8 GB in one process, deciphering 1.4 GB.
- Deciphering was not changed: its time (66 s) is mostly a parse every process would repeat.
- Tests ran in a worktree without `generated/`: `test_export_cache.py::TestWorkers` (pool against one process on 1.22) skipped there; the same comparison was run by hand on the 1.23 export, all 2,174 files identical. `test_derivation_is_a_pure_function.py` and `test_archive_inputs.py` ran here; see the report for the outcome.

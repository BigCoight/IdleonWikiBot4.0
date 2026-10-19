---
task: update-day
bump: minor
format: false
renderer: false
---
- New `update-checklist --version N` (read-only; also at `/update-checklist` in the app and in `.claude/context/updates/N-checklist.md`): what a build gained that no repository reads, sections whose row width changed with the models that read fewer columns, entries marked as padding by hand, facts that read before and fail now with the code nearest each and the pages reading them, repositories that fall to zero or lose half their rows, the data pages that would change table by table, renamed rows with the page moves they need, pictures the wiki lacks matched to the build's sprites with the `wiki-files` call, notes that match no row, and `--patch-notes` lines beside the changelog.
- `wiki-update` checks only the pages a change reaches: the page a changed row names, and the articles that quote a changed row's name or id or name a changed table. No sample of untouched pages is rendered. One changed item on `Module:Item/data.json` is checked against 81 of its 3,241 readers.
- `wiki-update` prints every changed page's diff table by table (rows added, removed and changed) before any go, flags a change nothing the page reads explains and a table that loses half its rows, and holds a page that read a code fact the build lacks, naming the fact (`--accept-missing-facts` sends it).
- `wiki-data` and `wiki-update` build one page at a time: a subject that cannot be built is refused and named while every other page builds, and `--only` builds only the pages it names.
- `--changed-only` builds only the pages that read a repository, section or fact that changed since the previous build, or whose own code differs from the code recorded with them. Reads are traced as pages build and saved as `_reads.json` beside the build's pages.
- `wiki/` refuses an article or a `Module:*/data.json` when it is written (`handover.save_local`), and `wiki-check folder` lists any file that would stop a send.
- Subjects read a missing code fact through one helper (`needs`), never `assert`: the page is refused as `fact missing: <the fact>` and every other page still builds. Atom Collider, Clamworks, Construction, Laboratory and Worship use it.
- The scratch wiki tools are commands: `wiki-purge`, `wiki-check cards|help`, `wiki-help-index` and `wiki-sandbox --write`.
- Measured: a full build of the 99 data pages takes 66 seconds; on 1.23, 98 of 99 pages read something that changed; `ArtifactInfo` (15 to 17 columns) is listed with `SailingArtifactRepo` reading 15. Tests ran in a worktree holding sections for 1.22 and 1.23 only; `test_declared_subjects`, `test_wiki_data_pages`, `test_wiki_titles`, `test_new_subject_and_preview` and `test_repository_layer_holds_no_wiki` fail the same way on `main`.

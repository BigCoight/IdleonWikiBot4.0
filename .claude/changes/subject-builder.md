---
task: subject-builder
bump: minor
format: false
renderer: false
---
- New app page **New subject** (`/subjects/new`, in the Wiki menu): pick repositories and see each field with rows 0 to 4, shape each table (columns, order, headings, every column kind with its options, table options), and preview the tables as idleon.wiki draws them, at phone and desktop width, before anything is written. The preview renders through the wiki's `action=parse` with the draft's data page swapped in and saves nothing on the wiki; it lists render problems and pictures the wiki lacks. **Write the subject** writes exactly what `new-subject --draft` writes, overwriting nothing, and runs the new subject's test as a job.
- `new-subject` opens records: a field holding a record becomes one column per sub-field, a list of records one `list_of` column, and a fact's own repository is written `published(<FACT>)`. Over the 440 repositories no subject reads on 1.22, 438 drafts now write a subject whose data page matches what the draft previews (341 published at all before); 2 are refused by name, with no plain field to key their rows by.
- `new-subject --draft <file>` writes a saved draft; `wiki-preview <Subject> --draft <file> --render <dir>` renders one without logging in or writing to the wiki.
- Measured: on 1.22 a drafted Guild Bonus table (18 rows, 9,334-byte data page) renders through the live `Module:GameTable` with no error, no bad number and no leaked markup. Tests ran in a worktree without `generated/`: two tests that read 1.22 skipped there, and their checks ran against the main checkout's sections instead. `test_app_server.py::test_the_rules_api_returns_what_the_view_built` fails the same way on `main`.

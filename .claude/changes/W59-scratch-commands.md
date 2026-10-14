---
task: scratch-commands
bump: minor
format: false
renderer: false
---
- New `wiki-purge`: purges every page that transcludes a template, or with `--null-edit` saves each page's own text (which stores Cargo rows and a page's search image; a purge stores neither). `--namespace` narrows it, `--missing-rows TABLE` keeps only pages with no row in a Cargo table. It prints the count and sends nothing without `--upload`.
- New `wiki-check cards` and `wiki-check help`: the read-only card check and the `Help:Bot Data` parameter check, with the output they had as scripts.
- New `wiki-help-index`: prints the notes-pages index of `Help:Bot Data/Notes`, and with `--write` rewrites it in `wiki/Help_Bot_Data_Notes.wiki`. It reads every notes page; the script read the first 40 and failed on the 41st.
- `wiki-sandbox --write --page "<sub title>=<file>"` lists each file's page under `User:<account>/sandbox/` with its size and whether it is new or replaces a page, and with `--upload` saves it, reads the revision back, retries once on a database error and enters new pages in the ledger. A title outside the account's sandbox is refused.
- Measured against the live wiki as dry runs: `wiki-purge` counts 2,314 pages carrying `Template:ItemInfobox` and 110 calling `Template:ItemWrittenSourceStore`, 1 of them without a `WrittenSourceData` row; `wiki-sandbox --write` lists four Pet Mart and Tournament drafts, each replacing an existing sandbox page; `wiki-check help` and `wiki-check cards --page Alchemy Pets` print what the scripts printed, byte for byte. Tests ran in a worktree without `generated/`; none of them reads 1.22.

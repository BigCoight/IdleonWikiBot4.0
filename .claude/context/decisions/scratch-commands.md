# Scratch tools made commands

Read for `wiki-sandbox --write`, `wiki-purge`, `wiki-check` and `wiki-help-index`.
Numbers are global across this directory.

---

**778. Seven scratch scripts become commands; the cargo refill folds into `wiki-purge`.**
- `wiki-purge --embedding Template:X [--namespace N] [--null-edit]` replaces
  `purge_embedding.py` and `null_edit_items.py`; `--missing-rows TABLE` keeps only the
  pages that call the template and hold no row in the Cargo table, which is
  `refill_written.py` (`Template:ItemWrittenSourceStore`, `WrittenSourceData`: 110 pages).
  A one-use `wiki-cargo` command was rejected: the refill is a null edit of a filtered list.
- `wiki-check cards|help` replaces `card_check.py` and `w5_check_help.py`;
  `wiki-help-index` replaces `w5_help_index.py`. Output and exit status unchanged.
- The hard-coded template of each script becomes an argument; `--namespace` defaults to
  every namespace. The item search-image refresh is
  `--embedding Template:ItemInfobox --namespace 0 --null-edit` (2,314 pages).

**779. `wiki-sandbox --write` replaces any page under the account's own sandbox.**
- The maintainer chose W54's behaviour over refusing existing titles. The dry run
  prints each title, its size, and `new` or `replaces the page by <user>`.
- `--upload` is the write flag, so `--delete` keeps its meaning. With `--write`,
  `--page` and `--pages-file` take `"<sub title>=<file>"`.
- A title outside `User:<account>/sandbox/` is refused, `Module:` sandboxes included:
  W54's rewrite of `Module:X/data.json` reads is a one-off and is not carried over.
- The ledger records a page the save creates; a page that already existed and is not
  in the ledger stays out of it, because the bot did not make it.

**780. `.claude/scratch/W58/sandbox.py` goes with the seven.** `scan.py` and the four
HTML captures stay: the brief does not name them.

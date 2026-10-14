# Update day and publishing: measurements

Measured 2026-10-14 on 1.22 against 1.21, worktree code over the main checkout's
sections and export.

## Pages on the real archive

- Cold crawl (up to 2 addresses per route shape, 556 requests before it stopped
  on an unquoted non-ASCII address): over 2 s were `/changelog` 18.95 s and
  31.58 s, `/changelog/data/<repo>` 14.63-15.80 s, `/changelog/logic/<fn>`
  15.53-15.57 s, and the first `/capture?handler=...` 7.16 s (during the bundle
  parse; 0.1 s once parsed).
- After the kept comparison, warm (up to 3 per shape): **576 addresses, 0 over
  2 s**, slowest `/facts/code?fact=alchemy_rules` 0.74 s. 3 addresses 404:
  `/label?repo=` links the screen refuses (153 of 237 linked repositories).
- `/changelog?old=1.21&new=1.22` through the app: first visit 0.08 s with the
  bar; the job 24.0 s; later visits 0.20 s and 0.13 s; a repository page 0.12 s.
  The kept file is 2,973,362 bytes and loads in 0.09 s.

## The update page

- `update-report` regenerated into a scratch export in 24 min 35 s (both
  builds re-derived): 60 changed repositories, 23 with new problems.
- `/report?version=1.22`: every section present; 156 of 156 app links open;
  3 wiki links answer 200.
- `wiki-publish --batch changelog,subjects` plan against the live wiki: 1
  changelog page (`Changelog/1.22/Readout`, new) and 3 data pages
  (`FriendBonuses` -44 +6, `Gaming` -2 +2, `Talent` -61 +17). Nothing sent.

## new-fact

On 1.22, `balls..._Come_back_next_week!` drafts a 243-byte reader; the two
files pass `ruff`, `mypy --strict` and their test. `PachiBall0.png` is refused:
held 2 times, both places listed.

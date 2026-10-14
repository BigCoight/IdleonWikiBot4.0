# Subject builder in the app

Decisions for the app's subject builder (W56), from the question round of
2026-10-14. Measured on build 1.22 with the worktree's code at `10a93ee9`.

## Measured

- **Subjects**: 87 declared. 86 are data-only (layout in `Module:<Subject>` on
  the wiki); 1, `Events`, still lays out its tables in Python. All 87 subject
  files hold methods or lambdas.
- **Repositories**: 457; 438 are read by no subject table directly.
- **`new-subject`'s draft over those 438**: 341 publish as drafted; 96 stop
  with `TypeError` because a field holds a record or a list of records
  (`GuildBonusRepo`'s `bonus_curve` and `scaling`, `ArcadeGrantFacts`'s
  `items`); 1 stops on `'float' object is not iterable`.
- **Preview by TemplateSandbox**: a Guild Bonus draft (9 columns, its two
  record fields left out, 18 rows) rendered by `action=parse` with only
  `Module:<Subject>/data.json` swapped: 29,984 bytes, 22 `gt-card`, 0
  `class="error"`, 0 `BAD NUMBER`, 0 leaked `{{`; nothing saved. The render
  carries `Template:GameTable/styles.css` inline (one `<style>`). The skin's
  theme variables (`--base-2`, ...) are defined in `MediaWiki:Timeless.css`
  (61,089 bytes); `MediaWiki:Common.css` is empty; `MediaWiki:Mobile.css` is
  13,823 bytes. The skin's core stylesheet is served only by `load.php`.

## Decisions

1. **New subjects only.** The builder starts a subject, writes it and hands
   it to publishing; it never reopens a written subject. A data-only
   subject's layout is the wiki's module, which the bot never rewrites.
2. **Preview by `action=parse` with TemplateSandbox, no write.** The draft's
   data page is swapped in (`templatesandboxtitle` =
   `Module:<Subject>/data.json`, content model `json`) under a call per
   table, `{{#invoke:GameTable|table|<Subject>|<table>}}`, as `wiki-preview`'s
   sandbox page holds them. Each render is a background job. The frame holds
   the render, `MediaWiki:Timeless.css` and `MediaWiki:Mobile.css`, read
   through `api.php`, at 375 px and desktop width side by side; `load.php` is
   not read (the guide's api.php-only rule). Missing pictures are listed from
   `Wiki.missing_files`. The sandbox page and the data page's publish stay
   Task 32's buttons.
3. **Every column kind the guide documents is offered** (overruling the
   proposed first set of scalar kinds plus records). Each of the 21 kinds in
   `docs/adding-a-wiki-table.md`'s table, with its options; a record field
   opens into its sub-fields, each with a kind, so the 96 drafts that stop
   today can publish. A kind whose option takes a formula or a per-row value
   (`costs`, `tiers`, `choose`, `level_group`, `at_level`) takes field names
   from the row; a value the row does not hold is a subject method written
   by hand after the subject is written. The record handling is shared code
   in `new_subject.py`, so the CLI's draft gains it.
4. **Choices live in a draft file until the subject is written.**
   `generated/subject_drafts/<Subject>.json` (untracked) holds the
   repositories, tables, columns, kinds and options. "Write the subject"
   writes what `new-subject` writes, through its writer, overwriting nothing,
   then removes the draft; from then on the Python module is the subject.

## Sign-off (2026-10-14, after Task 31 merged)

5. **The build, as approved**: `core/wiki/subject_draft.py` holds the draft
   model (JSON), a typed option schema for every kind and the table options,
   the live subject class a draft makes and the Python source written from
   it; `new-subject` writes through it (`--draft <file>`; its own draft opens
   record fields), `wiki-preview --draft <file> --render <dir>` renders with
   no login and no write, and `/subjects/new` in the app's Wiki group runs
   both as jobs, the written subject's test queued after the write.
6. **A record field opens into one column per chosen sub-field**, each with
   `value=lambda row: row.<field>.<sub>` and the id `<field>_<sub>`; no hand
   method is needed. A list of records stays one `list_of` column whose
   `each` reads the record's sub-fields.

## Measured after the build (1.22)

- Drafts over the 440 repositories no subject reads: 438 write a module whose
  data page equals the live class's; 2 (`EnemyRulesFacts`,
  `TalentBookLevelFacts`) are refused, every field a record.
- The app on main's archive and sections: `/subjects/new` 0.16 s; 457
  repositories listed; Guild Bonus 18 rows, 13 drafted columns; the preview
  job 5.3 s, 0 problems, 0 missing pictures, 22 cards drawn.
- Not measured: the frames in a browser at 375 px and desktop. The browser
  pane shows a local file only as a static snapshot, and the app runs from a
  worktree only through a launcher the launch configuration does not hold.

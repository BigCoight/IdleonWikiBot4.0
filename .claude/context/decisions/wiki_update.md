# The wiki update command and the data notice

Read for task W23. Numbers are global across this directory; this file starts
at 600 to stay clear of the numbers open on other branches. Measured on the live
wiki, 2026-10-02.

---

## The command

**600. A new `wiki-update`; `wiki-data` stops uploading.** One write path, the
guarded one. `wiki-data` builds the pages into `generated/exported/<build>/wiki/`
and sends nothing.

**601. A page is compared by parsed value, build label excluded.** The wiki
re-lays out JSON on save (tabs, `-1.0` as `-1`), and writes a number beyond a
double's range as its shortest round-trip digits (`47439925651208490` for
`47439925651208488`). A page differing only in `_generated.from` has the same
rows and is not sent, so its Cargo tables are not re-stored.

**602. An editor's revision stops the run, before anything is sent.**
- The test is that the live page's newest revision is by the logged-in account.
  A null edit makes no revision and does not count.
- Every such page is named. `--skip` leaves pages out, `--take-over` overwrites
  them. A page whose live rows already equal the build is not called edited.
- Measured: 63 of 65 live data pages are the bot's. `Module:Companion/data.json`
  was last saved by Eleven (2 revisions after the bot's); `Module:Bribes/data.json`
  by an editor in 2024 and has no builder.
- A dry run logs in when credentials exist and says when it did not, because
  the check needs the account.

**603. A page on another build is left alone.** The live `_generated.from`
differs from the one the build would write. Events carry a label per edition,
so only an edition both pages hold under different labels counts. Measured:
`TalentTab`, `Tome`, `Spelunking`, `ItemUses`. `--include` sends one.

**604. A page that would lose a key is left alone.** Measured with the 1.22
build: eight live pages hold top-level keys `main`'s builder does not produce
(`Arcade.buckets`, `Bubba.megaflesh`, `Minehead.lowers`/`opponents`,
`CoralReef.corals`, `Clamworks.upgrades`, `WeeklyBattles.bosses`/`shop`,
`Guilds.tasks`, `UpgradeVault.glimbo`): they were published from worktrees not
yet merged. Sending from `main` would delete that data. `--include` sends one.

**605. After sending: re-store, purge, scan.**
- Only the sent pages' storing `Data:` pages are null-edited
  (`Wiki.stored_by`).
- Readers are followed: embeddedin through Module, Template and Data pages to
  articles, plus any module or template whose text queries a Cargo table the
  page fills (`update_checks.readers_of`). A Cargo reader is not a transclusion
  of the data page.
- Every reader is purged. Every reader carrying `Template:TableNotes`, and 50
  others evenly spaced, are parsed for `class="error"`, `Lua error`,
  `<BAD NUMBER>` and `1 in INF`; `--scan-all` parses all. A problem exits 1.

**606. The publishing guide's table is every builder's page (57), kept so by a
test.** Pages that fill no Cargo table say "none: drawn from the JSON". The page
titles are read from the `title="Module:X/data.json"` literal of each subject
module and compared with `len(data_pages.BUILDERS)`.

## The notice

**610. The full form and the compact form use their own markup, in
`Template:TableNotes` with TemplateStyles.** `.messagebox` is `width: 60%` in
`MediaWiki:Timeless.css` for every message box on the wiki, 225 px of text at
375 px. One template keeps its 63 callers; `form=compact` is the short form.

**611. The compact form is a bar at the top of the page, drawn by the infobox
template before the infobox.** (The maintainer chose this over a row inside the
infobox.) `ItemInfobox`
(2,273 articles), `NPCInfobox` (116), `EnemyInfobox` (141). Three edits; the
bar sits above the floated infobox, full width.

**612. Pages that only call `{{Area}}` get no notice.** It is a link with a
tooltip, not a table. 321 articles call it; 114 are NPC pages and 121 enemy
pages and are covered by the infobox; 68 more are neither.

**613. The notice names the Discord, links `Help:Bot Data`, names `{{Outdated}}`.**
No Discord link is known to the bot; the wording says "tell us on Discord".

**614. The notice is inline-styled, not TemplateStyles, and the infobox row is a
`<data>` row.**
- A TemplateStyles sheet is not enabled for the `User:` namespace, so a sandbox
  could not test one. `flex-wrap` gives the stacked form without a media query,
  and `var(--accent-0)` and the other theme variables survive the sanitiser.
- This wiki's PortableInfobox has no `<footer>` tag ("Unimplemented infobox
  tag"); the row is `<data><default>{{TableNotes|form=compact|note=…}}</default></data>`.
- The item and enemy infoboxes are Lua (`Module:ItemBox`, `Module:Enemy`); the
  draft adds the row to the string they return. NPC is a template.
- `{{#switch:}}` cannot carry the full form as its default: its `style="…"`
  reads as a case. The template uses `{{#ifeq:}}`.

**615. One form for every page.** (The maintainer's choice.) `TableNotes` draws
the narrow bar everywhere: system articles name their notes page(s) by position,
entity pages name the template that holds the page's note with `note=`. There is
no full form and no `form=` parameter, and the 63 existing callers are unchanged.

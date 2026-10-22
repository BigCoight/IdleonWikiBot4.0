---
task: W88
bump: minor
format: false
renderer: false
---
- **Every tab set draws with the wiki's own tabs.** A table split into tabs
  (`tabs=`), the Arcade, Bonuses, Bosses, Farming, Leaderboards, Tournament and
  Weekly Battles modules, the wave tables of the Worship pages, the two Main
  Page boxes and 21 articles move from `<tabber>` to `T.tabs` / `{{Tab Box}}`;
  no `<tabber>` is left in a bot module or template. A tab name used twice on a
  page takes `-2`.
- **Old links keep working.** `MediaWiki:Gadget-GameTabs.js` opens the tab named
  by `#tabber-<Name>` and `#tabber-tabpanel-<Name>-<N>`; the links in articles,
  `Module:Anvil` and the item prose now name the tab's own anchor
  (`#<Name>`).
- **Show all acts on its own set of tabs**, and a set inside another keeps its
  own clicks.
- Main Page World tabs stay pictures (`mainpage-tabs` in `MediaWiki:Timeless.css`).
- Tests run: `test_app_subjects`, `test_subject_draft`, `test_wiki_anvil`,
  `test_wiki_prose`, `test_wiki_upload`; the whole suite was not run.

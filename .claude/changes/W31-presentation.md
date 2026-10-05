---
task: W31
bump: minor
format: false
renderer: false
---
- **One Data notice per page.** The notice at the top of a page is drawn by
  `Module:TableNotes`. The first call names every notes page and note template
  the page reads (found in the page's own wikitext and in the NPC infobox); a
  later call whose notes are already named draws nothing. Measured on all 2,623
  articles that use the notice: Dancing Coral, Coral Kid and Jelly drew two and
  Dungeons five; every page now draws exactly one. A call that names only a note
  template (an infobox's) names nothing for later calls, so the article's own
  call goes first on the page.
- **Wide card pictures.** `Module:GameTable` takes `wide = true`: each card's
  picture is drawn at its own proportions above the text, capped to the card
  width, instead of in a square box. The Bell Actions cards use it, so the
  full label shows.
- **Three cards to a row.** `Module:GameTable` takes `across = 3`: three equal
  columns on a screen wider than 850 px, the usual grid on a narrow one. The
  Gold Ball Shop rotations use it (nine bonuses, 3 x 3).
- **Bubble chart levels.** Every Alchemy bubble card shows its bonus at Lv 25,
  50, 100, 200, 500, 1,000, 2,000, 5,000, 10,000, 20,000, 50,000 and 100,000
  (`levels=` overrides the list). Past 50,000 an additive bubble follows the
  game's slowing curve, not a straight line.
- Checked by rendering the affected pages through the wiki's API: no
  `class="error"`, no leaked `{{`, no `<BAD NUMBER>`. Not checked: the look at
  375 px and on desktop, because the wiki is not opened in a browser here.
  No Python code changed, so no test file applies; the Lua modules load in the
  Scribunto console.

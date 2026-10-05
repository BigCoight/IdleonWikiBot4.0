# One Data notice, wide card pictures, three-column boards, bubble chip levels

Answered by the maintainer, 2026-10-05, on measurements of the live wiki.

1. **One Data notice per page.** 2,619 of 2,623 articles that transclude
   `Template:TableNotes` draw one notice; Dancing Coral, Coral Kid and Jelly
   draw two (the article's call plus the NPC infobox's `note=NPCNote`), and
   Dungeons draws five identical ones. Chosen: merge into one box at the first
   notice's position, naming every notes page and template note the page
   reads; later notices draw nothing. Why: the reader sees one statement of
   where editors add notes. Not chosen: dropping later notices only (loses the
   template-note hint); editing articles (does not detect the case).
2. **Wide card pictures.** The Bell Actions pictures are 133x26 banners that
   the card's 48 px box shrinks to about 48x9. Chosen: a general card option
   that draws the picture at its own aspect above the text, capped to the
   card; other boards may use it.
3. **Three-column boards.** Chosen: a `columns = 3` spec option on `T.draw`
   giving three equal columns on desktop, the normal board rule at 850 px or
   less. Not chosen: three columns on a phone (cards about 110 px wide).
4. **Bubble chips.** Levels 25, 50, 100, 200, 500, 1000, 2000, 5000, 10,000,
   20,000, 50,000, 100,000, labelled `Lv 100,000` throughout. The default list
   lives in `Module:Alchemy`; `levels=` overrides it; no page edits.

---
task: W29
bump: minor
format: true
renderer: false
---
- **The game's picture glyphs are drawn as the game draws them.** Characters
  the game's text writes as icons, labels or layout (`识` is a flame in font
  109) are replaced on the wiki by the glyph's picture or its letter, keyed by
  font and character: the same character is another picture in another font.
- **Extract.** `font_pass` writes the section `_fonts` from every `.fnt` in the
  pak (93 fonts on 1.22). The code fact `language_fonts` reads the numbers
  `LANGUAGEfont` asks `getFont` for (616, 621, 622 on 1.22).
- **`FontGlyphRepo`** (model `FontGlyph`): every glyph keyed
  `<font>:<code point>`, the language fonts left out. 8,432 glyphs on 1.22.
- **Wiki side.** `overrides/wiki/glyphs.toml` holds each screen's font (11
  screens) and each glyph's text or file (13 glyphs, one whole text).
  `subjects/glyphs.py` builds `Module:Glyphs/data.json`. `wiki-data` names any
  CJK character no rule covers. `wiki-glyphs` cuts the six pictures; their
  SHA-1s equal the cuts measured in Part 1.
- **Lua.** `Module:GameTable` gains `glyphs(text, screen)` and `text`'s third
  argument; SushiStation, RoyalArmory, Classes, CoralReef, JellyOperator,
  Spelunking and Caverns draw their glyph fields through it. Caverns' own
  `GLYPHS` table (which dropped `√`) and Classes' own replacement are gone.
- **Published** with the maintainer's go: six files, `Module:Glyphs/data.json`,
  the eight modules (revids 100980-100987), Strange Gold Piece (100988). The
  local `wiki/Module_*.lua` copies are the saved texts.

`format: true`: exporting 1.22 with `--only FontGlyphRepo` writes
`list/Misc/FontGlyphRepo.json` and `repo/Misc/FontGlyphRepo.json` (2,066,840
bytes each) with this branch; `main`'s code refuses the name ("No repository
named 'FontGlyphRepo'"). No existing repository's keys changed.
`renderer: false`: no rendered logic text moved.

**`main` needs `_fonts` and the fact before the 1.22 tests run:**
`extract --version 1.22 --facts-only` and the font pass (a full
`extract --version 1.22`). In the worktree, which has no `generated/`, the two
1.22 tests of this task skip. Their assertions were checked by script
against a scratch copy of 1.22's sections with `_fonts` written: `109:35782`
is (138, 433, 12, 13), `622:35782` is absent, and no rule names a glyph the
fonts lack.

**After publishing.** 2,827 pages transclude the eight modules or Bubba, plus
Strange Gold Piece; all 2,827 purged (logged in; an anonymous first pass was
rate-limited at 600). Every one parsed: 0 errors, 17 uses of the new files,
and one page still showing a CJK character: `User:BigCoight/sandbox/Royal
Armory`, an older static draft, not a bot table.

**Suite.** Run in the worktree `wt-W29`, which has no `generated/`: 4,665
passed, 513 skipped, 3 failed. Two were this task's lists
(`test_cli.py::test_the_stated_commands_are_all_of_them`,
`test_wiki_data_pages.py::test_the_documented_pages_are_every_page_the_bot_builds`),
fixed and re-run green with the touched test files (43 passed, 3 skipped). The
third, `test_wiki_titles.py::test_a_new_page_is_named_in_title_case` on
`Template:CompanionTable/price`, fails on `main` too. `ruff check idleonwikibot
tests`: clean. `mypy`: 87 errors in 9 files, none in a file this task touched.

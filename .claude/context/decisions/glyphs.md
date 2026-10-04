# Font glyphs in the game's text

Read for task W29: the game's text writes some icons, labels and layout as
characters of its bitmap fonts. The wiki draws each as the game does. Numbers
are global across this directory; 700 onward is taken here because open
branches already reach 679. Measured on build 1.22.

---

**700. The picture belongs to the font, not to the character.**
- The pak holds 94 BMFont pairs, `assets/graphics/1x/font-<n>.fnt` and
  `font-<n>.png`. A `.fnt` maps a code point to a rectangle on its page.
- One character is drawn differently in each font that holds it: `千` is the
  word "MISC" in font 109 and an `x` in fonts 33, 74 and 151; `由` is a
  197×83 picture in font 109 and a 13×12 cell of glitched letters in font 360.
  Each of the 15 characters the bot's data uses sits in 2 to 15 fonts.
- Fonts 616, 621 and 622 are the language fonts (`LANGUAGEfont`): there the
  characters are ordinary Chinese and Japanese. They are never a screen's
  glyph font.
- So the glyph map is keyed by font and character, and every text that carries
  glyphs is drawn with the font its screen sets before `drawString`.

**701. The screens' fonts, read from the code.**

| Screen | Field | Font | Glyphs |
| --- | --- | ---: | --- |
| Sushi Station | upgrade description | 109 | 识 flame, 蒲 purple fire |
| Caverns, Gambit | bonus text | 652 | 梦 yellow `?` button, 而 `x` |
| Caverns, Fountain | upgrade description | 109 | 鉢 `√` |
| Caverns, Schematics | description | 109 | 尬 the label "BESTS:" |
| Caverns, Measurements | bonus | 319 (324 on the second panel) | 访 `&` |
| Classes, Family | bonus text | 33 (74 when highlighted) | 千 `x` |
| Coral Reef, Dancing Coral | bonus text | 109 | 潤 `&` |
| Jelly Operator, cell | special | 472 | 狙 sparkle |
| Royal Armory | description | 109 | 膛 round `?` button |
| Bubba, gifts | text | 109 | 貴貯 a divider, never drawn |
| Spelunking, shop | upgrade name | 360 | the whole name, glitch text |

- Bubba's screen replaces `_@_貴貯_@_` with a split and draws the gift as two
  lines with no divider. `GameTable`'s `p.text` already drops a line with no
  Latin letter, so these 12 uses need nothing.
- None of the 15 cuts matched a wiki file by SHA-1.

**702. The map is a repository, built by W29.** (The maintainer's choice.)
- An extract pass writes the section `_fonts` from every `.fnt` in the pak:
  each glyph above ASCII with its font, code point, rectangle, offsets and
  advance. It is re-read each build, so a new glyph needs no hand work.
- `FontGlyphRepo` reads it; game data only, no wiki names.

**703. Letter glyphs are written as text; icons are pictures.** (The
maintainer's choice.)
- A glyph that draws an ordinary character is written as that character:
  `而` and `千` → `x`, `潤` and `访` → `&`, `鉢` → `√`, `尬` → `Bests:`.
  Font 109's light `&` all but vanishes on a white page, and text is
  searchable.
- Every other glyph is drawn as its picture. A glyph is a letter glyph only by
  an entry in `overrides/wiki/glyphs.toml`.
- Font 652's `梦` replaces the Caverns module's empty string and `鉢`'s `√`
  replaces its empty string: dropping `√` changed the sentence's meaning
  ("but only get (Total Currency Multi)").

**704. A text written wholly in glyphs is one picture.** (The maintainer's
choice.)
- The Spelunking name `由[申由?-由申~[申` is drawn in font 360, whose `[`, `?`,
  `-` and `~` are glitch pieces too. The name is composed as the screen draws
  it, from the `.fnt` advances, into one file; its alt text is the raw name.
- `nameKey` keeps the raw string; only the drawing changes.

**705. Icons at native size.** (The maintainer's choice.)
- Each picture at its own pixel size (11 to 16 px), no scaling, centred on the
  line. Scaling to the text height gives uneven pixels.

**706. Files carry descriptive names.** (The maintainer's choice.)
- The name comes from the glyph's entry in `glyphs.toml` (`Sushi Fuel Text
  Icon.png`).
- A glyph in a declared font with no entry has no file to draw. It is left as
  its character and named in the run's problems, so the CJK scan finds it
  rather than a wrong picture being published.

**707. Lua draws the glyphs; `data.json` keeps what the game says.** (The
maintainer's choice.)
- `Module:Glyphs/data.json`, built by `subjects/glyphs.py`, holds each
  screen's font and, per font, each glyph's file and alt text or its text.
- `Module:GameTable`'s `T.glyphs(text, screen)` replaces the characters. It
  runs last, on a helper's finished wikitext: it changes no ASCII, so the
  marks and line breaks are done first, and they cannot reach into the
  `[[File:]]` links it writes (`p.text` fills `]` as a mark; Caverns' helper
  makes `|` a space).
- `T.text(text, fill, screen)` calls it, and so does every module helper that
  writes these fields, with its screen's name, so a row read from Cargo is
  drawn the same way. The Caverns module's own `GLYPHS` table and the Classes
  module's own `千` replacement go.
- An icon is `[[File:<file>|middle|link=|alt=<alt>]]`: its own size, centred
  on the line, no link.
- Scribunto's JSON decoding makes an integer-like key (`"109"`) a number, so
  the font is looked up by number first.
- The Caverns Schematics tally `Beginner:!, ... Mage:%` reads the player's
  save and the module drops it; the `尬` label in front of it goes with it,
  or "Bests:" would stand alone.

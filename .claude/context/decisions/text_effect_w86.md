# Game text against effect: Dreamcatcher, Pit O' Pages, Nobisect, Killroy (2026-10-22)

Answers of the maintainer's question round, with the reasoning.

1. **Nobisect's blessing is drawn at 5 a level** (the table's 50 times the
   factor's low bound, 0.1), with a generated note naming the table value and
   the bounds. Reason: `BlesssBonus` scales god 2 by
   `min(1.8, max(0.1, 4·(0.01·(B+1e4)/max(10B+10,1))²))`, B the character's
   own efficiency; the factor is 0.1 from B of about 63, which is what a grown
   character sees and what was read in game.
2. **Dreamcatcher keeps the game's text and its forms' text**, with a
   generated note: the code adds at most 4 (`MaxChests` reads
   `min(4, ArtifactBonus(19, 0))`). The Verisimilitude multiplier (the game
   tests column 13 for "seventupled", so ×7 never applies, on 31 artifacts) is
   left out of this task by the maintainer's word.
3. **The detector learns the kinds generically, backed by code facts.**
   "All characters" read per character is read from the bonus flow
   (`GetTalentNumber` against `getbonus2(..., -1)`); a capped main bonus and a
   scaled blessing from repositories, which read the `sailing_artifact_caps`
   and `divinity_blessing_scale` facts. Each case is judged `shown` in
   `text_effect.toml`.
4. **Killroy**: offers 16 and 17 are the only reduced ones (already shown with
   a generated note). Offer 19 ("boosts something...") is read by no code
   (slot 471 is written on purchase and read only by `KillroyBonuses` index 7,
   whose one caller is the shop's text); no note is added. The page's three
   tables are already drawn from game data by `Module:Killroy`.
5. **Talent notes ride `enhancementNote`**, as the kill-time notes do, so
   `Module:Talent` is not edited. Sailing and Divinity draw the note with a
   GameTable `under` part on the bonus column, one line in each module.

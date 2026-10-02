# Killroy's Slaughterhouse and the Lore Journal

Read for task W22. Numbers are global across this directory; W22 takes 560
onward because W20 holds 530 to 540. Measured on build 1.22 (`N.js` sha
`49a106e5ea60`) and the live wiki, 2026-10-02; the code behind each rule is in
`context/state/killroy.md`. Answered by the maintainer 2026-10-02.

---

**560. A bonus's readers are a list, each with how it reads the value.** A
Skull Shop row carries `readers`: per call site, the function, the term the
game writes around `RandomEvent("KillroyBonuses", t)` (`max(1, v)`,
`1 + v/100`, a percent sum, `min(2, v)`) taken from the code, and whether
that reading agrees with what the shop shows. The row is marked as
disagreeing when any reader does. Rows 13, 15 and 17 have two readers each,
and agreement belongs to the reader, not the row.
- **Rejected:** one field per reader (`appliedResearchExp`, …): a new reader
  would be a new key, and a row without that reader carries nulls.

**561. The room upgrades are their own repository**, `KillroyRoomUpgradeRepo`:
six rows from a code fact, each with its slot, the runs that unlock it, its
effect, its cap and its picture.
- **Rejected:** joining `KillroyPrimeRepo`, a curve table of another shape.

**562. Rows 16 and 17 state both values on their card.** The card shows the
game's text with its range (1.00x → 2.30x), then an "Applied" line with the
game's reading (`× (1 + v/100)`, up to ×1.023) and a note naming the bug
with the 100-purchase pair (shown 1.44x, applied ×1.0143). Only the rows
that disagree get the line.
- **Rejected:** a shown and an applied line on all 20 cards.

**563. Killroy Prime is drawn first, as the page's grid, expanded.** Five
kills-and-multiplier pairs a row, collapsible and starting expanded; a note
says damage takes at most 3.00x, from 200 % (565,686 kills) on, while the
Rift shows the uncapped figure (3.51x at 998,124 kills).
- **Rejected:** starting collapsed, as the live page does.

**564. A placeholder is filled with the bonus's range.** "Current bonus is
{x" reads "Current bonus is 1.00x → 2.00x", and the curve
(`1 + L/(300+L)`) is a line of its own on the card.
- **Rejected:** dropping the placeholder and adding a separate effect line.

**565. A room upgrade's name comes from code, and a note may override it.**
The bundle names none of the six (the names are drawn on the pictures), so
the repository names each by what its code does; the notes page can replace
the shown name, and the wiki's names ("+1 Second Timer" …) are carried there
word for word.
- **Rejected:** the wiki's names as the only names.

**566. The Lore Journal shows its chances by stack size.** One row per bonus,
one column per threshold the chapter's bonuses set ("stack ≥ 100", "≥ 2,000",
"≥ 25,000"), each cell the chance a read of such a stack raises that bonus;
a bonus a stack cannot reach shows a dash.
- **Rejected:** the chance with a full stack only (wrong for smaller stacks);
  the per-try chance (12.5 %, 37.5 %, 50 %), which is not the chance of the
  bonus.

**567. The chapter table is fixed in place and moved under "Lore Journal".**
`Module:Spelunking`'s `p.chapters` reads `Module:Spelunking/data.json` with
`mw.loadJsonData` instead of Cargo, which ends the empty render without a
Recreate data, and gains the chance columns. A first bonus shows the
minimum the game enforces, 100 pages, with a note where the game's list
says otherwise (Chapter 6, 5,000).
- **Rejected:** a second table beside the broken one.

**568. Names and export shape.** `SkullShopItemRepo` becomes
`KillroySkullShopRepo`, model `KillroySkullShopOffer`, kept continuous in
`overrides/names/renamed.toml`. `cost_inc` becomes `drops_item`;
`reward_id` is null on a row that drops nothing (the `Timecandy1` there is
filler). The Lore chances are fields of `SpelunkingChapterRepo`, run from a
`lore_page_read` code fact. The export's keys change: `format: true`.

**569. Counts through `{{Numdisplay}}`; decimal bonuses as the game prints
them.** Prices, purchases, runs, kills and page counts are drawn with
`{{Numdisplay}}`. A multiplier the game prints to two decimals (1.44x, the
Rift's 3.51x) is written to two decimals, and a multiplier a reader applies
to four (×1.0143): three significant figures would write 1.10x as 1.1x and
×1.0143 as ×1.01, which hides the bug the page states. Answered 2026-10-02,
with the go for step 1 of the wiki writes.
- **Rejected:** separators for the counts; Numdisplay for the multipliers.

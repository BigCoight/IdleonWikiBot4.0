# Daily Gifts, the Resource Fund and Ore Munch: decisions

Answered by the maintainer, 2026-12-14.

- **Pages.** Three new articles: Daily Gifts, Resource Fund and Ore Munch, each with its own module and data page, linked from Post Office (the screen the Resource Fund opens in) and Research (the Ore Munchers' screen).
- **Gift codes.** The Daily Gifts page shows all five codes the `GiftCodes` section holds, each with its text; the fifth grants nothing (the code screen rewards codes 0 to 3 only) and its text is a note to whoever reads the codes.
- **Calendar.** `Module:Daily Gifts` computes the calendar in Lua at parse time and reads the date through `mw.language:formatDate`, so MediaWiki keeps the parse at most an hour; the game's day turns at 08:00 UTC.

## Measured

- **The calendar's draw in Lua.** The wiki's Lua (`math.sin`, run through the Scribunto console) and the game's `Math.sin` (node 22) give the same set and box for every day 19000 to 23000 with 1 to 4 sets open: the largest difference in a day's fraction is 7.3e-12, and the nearest a fraction comes to a boundary is 4.2e-5 (day 20773, 3 sets). The week of 2026-12-08 (day 20800) draws .266 .295 .978 .705 .289 .535 .068 .380 .981 .033 .719 .280 .910 .125, every day the Mining set while one set is open, as the in-game calendar shows.

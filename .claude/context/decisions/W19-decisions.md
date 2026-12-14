# Daily Gifts, the Resource Fund and Ore Munch: decisions

Answered by the maintainer, 2026-12-14.

- **Pages.** Three new articles: Daily Gifts, Resource Fund and Ore Munch, each with its own module and data page, linked from Post Office (the screen the Resource Fund opens in) and Research (the Ore Munchers' screen).
- **Gift codes.** The Daily Gifts page shows all five codes the `GiftCodes` section holds, each with its text; the fifth grants nothing (the code screen rewards codes 0 to 3 only) and its text is a note to whoever reads the codes.
- **Calendar.** `Module:Daily Gifts` computes the calendar in Lua at parse time and reads the date through `mw.language:formatDate`, so MediaWiki keeps the parse at most an hour; the game's day turns at 08:00 UTC.

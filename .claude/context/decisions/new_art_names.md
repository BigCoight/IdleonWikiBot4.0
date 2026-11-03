# New art: names by kind, and what is not sent

The maintainer's answers, 2026-11-03, with the measurement they rest on (SHA-1 of each build's new pictures against `list=allimages`).

- **Scene and interface art the wiki holds none of** (`CapeVine*`, `MenaJellyBG*`, `TournyMatchBG*`, `LumiJel*`, `CogSm*`, `Plat204`): not sent; listed as "the wiki holds none of its family".
- **Font sheets, letter glyphs, popup digits, nametag pieces, animation frames**: not sent, each listed with what it is (`overrides/wiki/row_pictures.toml` `[[new_art.part]]`).
- **Art ahead of its rows** (`PachiShopICON75-86`, `EventShopBuy68-71`, `MenaIconY33-34`, `NjJupg51-57`): wait for the row; the row's rule names it in the build that adds the row.
- **Gem shop pack banners** (`ban_k`-`ban_o`): hand-kept pack names in `row_pictures.toml` `[new_art.names]`; the game holds no pack name and the wiki's Gem Shop page lists none past `ban_d` (The Spooky Pack).
- **Numbering**: the game counts most families from 0 and the wiki from 1 (`Ribbon20` is `Ribbon21.png`). A family named by the game's file name is matched both ways against the files the wiki holds, and the shift most of them follow is used; a family matching neither is held back as "no rule names it".

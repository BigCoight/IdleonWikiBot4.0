# Item pictures from the picture index

- `Picture` is the full wiki file name, extension included, published only where it is not `<Name>.png`; the infobox draws `File:<Picture>` else `File:<Name>.png`. Reason: one rule, and a `.gif` file needs no special case (the maintainer, 2026-10-27).
- Every item whose index file differs is published as the index says, placeholders (`Filler.png`) and shared-name rows included; a wrong file is corrected in the picture index, the one place (the maintainer, 2026-10-27).
- Measured on the newest build: 20 of 2,464 items differ, 97 have no index file (their infobox keeps drawing `File:<Name>.png`).
- Placeholders carry no picture (the maintainer, 2026-10-27): a name held by several items (`Strung Jewels` on 23 ids, `Marvelous Obol Stack` on 6, `Nine Dart Finish` on 3) and an item whose name is its id (`Filler.png` rows) are fillers; the index's sprite match for them belongs to no page. Measured on 1.24: 10 rows publish `picture`, ten are held back.
- Only `.png` files are published (the maintainer, 2026-10-27: Coins is not a wiki item and item pictures are always png); `Coins.gif` is dropped, 9 rows publish.

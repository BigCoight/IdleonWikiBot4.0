# Events: the data page, the box tables, the editions

Read for task W3. Numbers are global across this directory; this file starts at
450 to stay clear of the numbers open on other branches. Measured on builds
1.00, 1.02, 1.04c, 1.07, 1.09a, 1.14a, 1.19b and 1.22 and on the live wiki,
2026-09-29. The finding they rest on is `context/state/events.md`.

---

## Rulings of 2026-09-28 (the brief)

**450. An edition the archive ran is generated from the build it ran in.**
Cropfall 2025 to Cropfall 2026, the **Read** column of `events.md` §3. Every
earlier edition's wiki text moves word for word to its subpage, Summer Break
2025 included. Summer Break 2025's Buried Treasure odds and prizes, held in
1.00 and absent from the wiki, are added to `Events/Summer Break/2025`.

**451. `Events/<Event>` becomes an overview**: what the event is, the
mechanics its editions share, and the editions table linking every subpage. It
keeps no edition's table.

**452. `Events/Valenslimes Day` stays and its subpages go under it.**
`Events/Valentslimes Day` stays a redirect; the page's `Sources/datarow` links
point at the edition subpages.

## Rulings of 2026-09-29 (the question round)

**453. One data page, editions keyed.** `Module:Events/data.json`, built by
`core/wiki/subjects/events.py`. The subject holds the edition list (event,
year, build label) and opens each build itself; `_generated.from` is a map from
edition to build. A new build leaves past editions unchanged; a new edition is
one line in the list once its build is archived. Chosen over one data page per
edition, which would make one Python module write eight pages.

**454. A box table has one row per draw range, for an ordinary box.** A
quantity that depends on boxes opened is written in the Amount cell as bands,
as the wiki's Giftmas Gift table writes Gem. A once-only milestone prize (the
400th Cropfall Basket's Falloween Nametag) is one line above the table. Chosen
over a row per branch with a Condition column, which gives the Cropfall Basket's
first draw range six rows.

**455. A box condition is read from a structured repository field, built in
this task.** The repository gives each condition as the code writes it
(`400<=c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[25])`). The
maintainer's answer: the W3 worker adds the structured field to the repository
and the page reads that field; W3 may add repositories. Chosen over the subject
parsing code text, and over waiting for the architect.

**456. Events that ran once before the archive stay one page.** Spring
Splendor 2023, iOS Release 2022 and Idle Skilling Crossover 2022 get no
subpage; their pages and their datarows are unchanged.

## Stated in the question round and not overruled

**457. The jackpot line is the wiki's.** A generated minigame table prints no
pity count: the code's start value (`OptionsListAccount[344]`, 59 on 1.22) is
unlabelled and is on the developer list. Where the wiki writes "Jackpot
Guaranteed in 50 Tries", the line is carried word for word under the table.

**458. Shop prices are written in full** (`plain`). The page split is the
game's, four upgrades to a page. The dividers are the wiki's words ("regular
shop", "Blackmarket", "Forbidden Aisle").

**459. Where a generated edition and the wiki differ, the game's value is
published** and the difference is listed in the report: Higgs Boson 150 on
1.07 (wiki 200); Goldrush tier 2 Gold Balls 12,500 (wiki 12000); Valenslimes
Day tier 2 `EquipmentNametag32` "Sweet Chocolate Nametag" (wiki "Choco
Nametag").

**460. Prize currencies are named in the game's words**: Event Points
(`Get_Event_Points_by_playing_High_Low!`), Cosmic Balls (the Skeleton Key's
`You_got_a_Cosmic_Ball!`), Gold Balls, Arcade Balls, Prisma Bubbles.

**461. Minigame tier row colours are the wiki's**, kept in `Module:Events`.

**462. Every `Sources/datarow` moves with its edition**: `Link=` points at the
subpage, `Source=` unchanged. The rows are re-stored when the new pages are
saved.

**463. `Events/Shop` is not changed** by this task.

**464. Order of work.** The sandbox first (`User:<account>/sandbox/Events/…`):
the module, the data page, and the Cropfall hub with its two subpages; then
Giftmas migrated in the sandbox; then the articles, one event at a time, each
with its own go.

## Written

**465. Stage 1 is live (the maintainer's go, 2026-09-30).** Five new pages:
`Module:Events/data.json` (revision 98646, 71,262 bytes, 8 editions),
`Module:Events` (98647), and the sandbox pages
`User:BigCoight/sandbox/Events/Cropfall` (98648), `/Cropfall/2025` (98649)
and `/Cropfall/2026` (98650). Each read back equal to what was sent. The three
sandbox pages render with no error, `<BAD NUMBER>` or `1 in INF`; include size
at most 209,019 of 2,097,152. Red links left, none from the module: the two
edition subpages (not created yet), the item page and picture of "Funny 2hr
Feather", `File:Valenslime Card.png` (the wiki's picture is
`Valentslime_Card.png`), and eight missing pictures (Bejeweled Ladle, Boat
Discount, Dough Roller, Elegant Ribbons, Fishmaxxing, Fudd Hat, Singed Nametag,
Skeleton Key) plus `File:Storage Chest.png`. No article was edited.

**466. The event pages are migrated (the maintainer's go, 2026-09-30: "update
all live event pages").** Cropfall created: `Events/Cropfall` (revision 98786),
`/2025` (98785), `/2026` (98784). Seven events split by
`.claude/scratch/w3_migrate.py`, each edition's section moved word for word to
`Events/<Event>/<Year>`, subpages written before the hub, the hub guarded by
the revision read (Giftmas 92042, Anniversary 93121, Summer Break 89008,
Valenslimes Day 92614, Goldrush 92812, Easter 81474, Falloween 81475):
28 subpages and 7 hubs, revisions 98787 to 98814. `Events` (83102 -> new)
gains a Cropfall link. Every page read back equal and renders with no error,
`<BAD NUMBER>` or `1 in INF`; 988 table rows drawn. Spring Splendor, iOS
Release, Idle Skilling Crossover and `Events/Shop` are unchanged (456, 463).

**467. A datarow goes to the edition it names, and stays on the hub
otherwise.** Its `Source=` names the edition (`Giftmas 2025`, `Valentslimes Day
2023`, `4th Anniversary Event`), or else its link text (`3rd Anniversary Event
Boxes`); its `Link=` then points at the subpage. A datarow naming no edition
(`Summer Break Event` 52, `Easter Event` 13, `Falloween Event` 28,
`Valentslimes Day` 12) stays on the hub with its link on the hub's title,
rather than be assigned to an edition by guess; the Valenslimes ones move off
the redirect onto `Events/Valenslimes Day`. 345 datarows before and after.
Stored: 371 `ExtraSourceData` rows on `Events` pages; two datarow lines are
exact duplicates on the wiki (Farmer Brimest, Anniversary 2025; Summer Shell,
Summer Break) and are stored once. `Events/Spring Splendor`, not edited, stores
3 of its 35 calls (last saved 2025-02-12); a null edit would re-store them.

**468. Generated tables added where the page had none**: the Anniversary Box
(2026), the Choco Box (Valenslimes Day 2026) and the Edible Coin (Goldrush
2026) after the shop; Summer Break 2025's Buried Treasure prizes, labelled as
drawn from version 1.00; and a new `Events/Summer Break/2026` with the v1.19
changelog's event lines quoted, its prizes, shop, cooler, Golden Oyster and
Skeleton Key. Each toggle opens expanded on its subpage (`collapsed=`).

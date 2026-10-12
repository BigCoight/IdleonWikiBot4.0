# Masterclass drops, Friend Bonuses, droptables and event pets

Rulings of 2026-10-12 (the question round). Code read on 1.22 (`49a106e5ea60`)
and every archived build.

**752. The two masterclass drops pages take Wind Walker's layout.** A new
subject `MasterclassDrops` and `Module:MasterclassDrops` `p.drops|class=|world=`:
one `{{Special/FeaturesBox}}` per world, one tile per monster with its bone or
tachyon, amount, chance and most per kill. The rules are `ClassDropsFacts`'
(`facts/enemy/class_drops.py`), already published per monster; no new fact.
Chosen over GameTable cards, which would not match `Wind Walker/Enemies Drops`,
the page the request names as the model.

**753. A friend bonus is dated by the builds that offered it.** 1.00 to 1.18
write the offered set in the code (`"0,1,2,3,4,5"`: Coins, no Extra Kills);
from 1.19 it is the server variable `A_friendBons`, read once on 2026-09-28 as
`0,1,2,3,4,6`. Coins reads 6 November 2025 to 21 June 2026, with a line that
the server chooses from 1.19 and Coins was off at the 28 September 2026 read;
Extra Kills reads 21 June 2026 to current. Days are the builds' Steam manifest
dates (rule 530). The day the server dropped Coins is a developer question.
Chosen over build labels alone. No build before 1.00 has friend bonuses.

**754. The Friend Bonuses calculator uses the current formula, with the old
one beside it.** A level box from 1 to 30,000 (the formula's cap) on
`base × min(1.5, 0.25 + 1.5·L/(L+12000))`, and a line per bonus with the 1.00
to 1.18 value, `base × min(1, 0.2 + L/(L+3000))` capped at 12,000. The
companion multiplier (`FriendBonusXtraMulti`) is listed from data, outside the
box. Chosen over the current formula alone.

**755. `Friend Bonuses` is created unlinked.** No page writes up the friend
screen; the wiki adds links.

**756. The Verminous parchments are master-class drops.** Two rows join
Verminous's `classDrops`, drawn by `Module:Enemy`'s drop cards: Parchment of
Enchantment for the Royal Guardian (class 16), `ParchmentDrop` chance (0.001
before bonuses), `1 + ⌊ParchmentDouble⌋` each; Parchment of Cease and Desist
for every other class, on every kill. The item sources give Verminous on both
items' pages. Chosen over a separate special-drops list.

**757. The Birthday talent's gift is a second table on `BirthdayCard`.** A new
code fact and repository for the `"Gift" == _Ani` roll; `{{#invoke:BirthdayCard|talent}}`
draws it, the 20% double drop as data. The hand-typed rows leave
`ability_drops.toml`. Chosen over a subject of its own.

**758. The Skeleton Key's gold balls are ten rows.** `ItemUseOutcomeRepo`'s
`125 × 2^⌊9.65·r⁵⌋` expands to 125 … 64,000 with each tier's chance; the
prize names are the game's own dialogue text. Chosen over one ranged row.

**759. Talent Book Library's figures come from the repositories.** The two
totals and each source's "+N ×M" are drawn from the repositories holding each
source's maximum (`minBookLv`, `maxBookLv`); the wording stays, each figure a
module call. Chosen over drawing the totals only.

**760. The Event Pet sections go on the five event pages.** The pages are the
editions' (`event_editions.toml`, by the event shop's server key at the
gamble's first build): RIP Tide's wish (1.04) on `Events/Giftmas/2025`; Glunko
(1.09) on `Events/Goldrush/2026`; Poppy (1.13) on `Events/Anniversary/2026`;
Bin Goosey (1.19) on `Events/Summer Break/2026`; Verminous (1.20c) on
`Events/Cropfall/2026`. Pots o' Gold, Birthday Ticket, Buried Treasure and
Singed Cards are those editions' minigames. The wish's prize is the server's
to choose; RIP Tide is named on `Data:Event Pets Notes`. From 1.09 the gamble screen opens above 2,999 Pet Crystals, so
the least owned is 3,000; RIP Tide's needs only its 275 a try. Pity: 80 tries
on RIP Tide's own counter; 60 from 1.09 on one counter that carries to the
next event.

**761. Tournaments, Raids and the Pet Mart bundles leave this task.** The
divisions, rewards and raid lineups are in the server's `_TOURNAMENT` document,
never captured; matches are decided by the server, so the client holds no
combat formula; the Pet Mart bundles are store ids `pet_a` to `pet_d`, their
contents in a picture. Reported to the architect: Tournaments and Raids become
a task once a server read is allowed; the combat formula is a developer
question.

## Rulings of the build (2026-10-12)

**762. A gamble or friend bonus is dated from the committed history.** Two
files join `generated/exported/history/`: `friend_bonuses.json` and
`event_pets.json`, one record per capture (220), written as `fill` writes them.
A capture before 1.00 holds neither code (its bundle has neither anchor) and
records none. `archive capture` files each new build's record.

**763. The server's friend-bonus list as last read stands for every build
that reads it.** No older read is held, so a bonus the 2026-09-28 read leaves
out (Coins) was last offered by the builds that listed it in their code, and
one it holds (Extra Kills) from the first build that read the list.

**764. The Skeleton Key's prizes are named by the event pages' currency table**
(`event_editions.toml` `[[currency]]`), which quotes the game's word for each
account slot; the gold balls' ten amounts are read from the code's
`125 * 2^⌊9.65·r⁵⌋`.

**765. Talent Book Library draws every figure from data** (the maintainer,
2026-10-12: build the multipliers here). The Summoning winner bonus is 3.5
times its battles' sum (4 on 1.22, the rifts left out), alone (14) and with
each multiplier at its most (89.271); Oxygen's most level is the Atom
Collider's (70). The page's totals move from 155 and 396 to 195 and 409.

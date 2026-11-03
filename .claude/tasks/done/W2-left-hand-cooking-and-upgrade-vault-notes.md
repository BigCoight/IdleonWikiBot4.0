# Task W2 — Left Hand of Learning without Cooking, and the Upgrade Vault's generated notes

**Model:** Opus · **Effort:** `high` · **Size:** M — two findings from issue #9 (Part 7), each a bot-layer reading and its page effect, sandboxed and sent with a go.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

Issue #9, the comment "Left Hand of Learning does not raise Cooking EXP (1.25)" and "Upgrade Vault upgrades whose description does not match the code (1.25)"; Eleven asked (2026-11-03) for both to be fixed on the wiki as the comments propose. Read both comments in full: `gh issue view 9 --comments`.

## The work

1. **Left Hand of Learning (talent 42) feeds no Cooking EXP.** The talent's computed list `CalcTalentMAP[42]` is filled for nine slots (Mining to Worship, `for (s = 0; 9 > s;)`); `CookingEXPmulti` reads slot `[9]`, past its end, which is 0. Today the bonus index lists the talent under **Cooking EXP** (`Bonuses-data.json`, the Cooking EXP list) and in the talent's `feeds` (`Talent-data.json`). Drop Cooking from both, by a rule read from the code: a read of a computed list at a slot the code never fills is not a source (the fill length read from the talent's code, through `code_literals`/a shape, never typed). No note explaining it on the page (Eleven: "simply just drop Cooking EXP from the text").
2. **Upgrade Vault notes for upgrades 19, 0, 10, 39 and 46**, generated (the game-text-vs-effect rule: the game's text kept, the applied effect shown, a generated note on the mismatch; never hand-written on `Data:Upgrade Vault Notes`):
   - 19 Happy Doggy: nothing reads `VaultUpgBonus(19)`; no effect.
   - 0 Bigger Damage: each level past 25, 50 and 100 adds 1 more (`max(0,LV-25)+max(0,LV-50)+max(0,LV-100)`).
   - 10 Weapon Craft: added as `.4*VB(10)` to the damage percent sum; 40% of the shown value, not tied to crafted weapons.
   - 39 Active Learning: added to a percent sum (`1+(Fam[40]+Card20+VB39)/100`), not a separate multiplier.
   - 46 All Armoured Up: added to the DEF percent sum, not a multiplier on equipment DEF.
   Each read from the code where the bonus flow allows (who reads `VaultUpgBonus(n)` and how), through `core/wiki/effect_notes.py`; a finding the flow cannot yet derive is stated as a rules fact with its check, not a string.
3. Sandbox pass and a red/green change list for the Upgrade Vault page and the Cooking/talent lists, then the maintainer's go; tick the items on issue #9 after the send.

## Added 2026-11-03: Royal Armory's State-Wide Propoganda (the maintainer, from Eleven)

Upgrade 77 (shelf 60, "Boost EXP/hr of your chosen Rank Type") does nothing on 1.25. No code calls `RoyalG("ArmoryUpgBonus", 77)`. The rank EXP base (`RoyalG("BarExpRate_Base")`) applies the chosen-type boost (`t == RoyalG[3][7]`) through `Spelunk("ShopUpgBonus", 77)`, the Spelunking shop's list, which holds 68 upgrades (0-67), so it reads 0. Same rule as vault upgrade 19: the bonus is judged by where the code reads it. A generated note on the Royal Armory row says the game's code never applies it. The rule notices the misrouted read rather than naming 77, and stops firing on a build that fixes it.

## Acceptance

Cooking EXP absent from Left Hand of Learning's lists on 1.25, present again on any build whose list reaches slot 9; the five vault notes generated and shown; nothing typed without its check. **CHECK, DON'T RECALL.**

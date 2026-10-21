# Costs drawn from the game's own rules

Answered by the maintainer, 2026-10-21, on real 1.23 rows.

1. **A cost formula is written from the extracted rule, never typed.** One
   library piece turns a rules-fact branch into the calculator gadget's
   formula: the subject names its level term (`ArcadeUpg[t]`), which becomes
   `L`; the row index and row lookups fold to the build's numbers; every
   bonus or discount term takes the value the subject binds, and unbound it
   is "no bonus" (the "before discounts" the pages already publish). A
   level-equality branch (`L == 100`) is a flat step, not part of the formula.
   A term or construct the piece cannot read refuses the page (`needs`).
2. **Arcade levels 101–102 are one shared table**, "Beyond level 100": level,
   price, currency, bonus multiplier, two rows. Each card's max bonus is shown
   at the top level. Cost to max and `costFormula` stay gold balls only
   (levels 0–99), so the calculator never sums two currencies.
   *Why:* the step is the same for all 74 bonuses; repeating it per card adds
   148 lines that say one thing.
3. **The Arcade's top level is the highest level `ArcadeBonus` names** (102
   on 1.23), and `update-checklist` reports it when that differs from the cost
   rule's last flat step + 1. *Why:* both are read from rules; neither is
   inferred alone.
4. **`OptionsListAccount[324]` is named "Cosmic Ball" by an override with a
   check** that refuses when the Skeleton Key's description stops holding
   `Cosmic_Balls`; `[625]` is read from the `ArcBallOmega` item (Omega Arcade
   Ball). The name goes to the developer question list. *Why:* no item holds
   it; pattern-matching prose breaks across builds.
5. **Every subject moves before any send**: one batch of data sends at the
   end, each changed table diffed against the live page, with a go.
6. **Spelunking's unlock price is the rule's**: its price at the locked level
   `-1`, 9 × the base, where the hand table used 10 × (the maintainer,
   2026-10-21). *Why:* the bot publishes what the game charges.
7. **Caverns, Grimoire, Tesseract, Orion and Poppy move to 1.23** in this
   send (the maintainer, 2026-10-21), each full diff shown before the go.
8. **A page carrying main's float-for-integer change is sent with it**
   (Sneaking, Breeding, Wind Walker): the value is the same within the last digit.

# Task 35 — What a real save can name that the code cannot

**Status: proposed, 2026-08-29.** Raised from a question by the maintainer:
*"if I get you a cloud save, can we make the tester more explicit and cover
more? would it help find what each index is?"*

**This reopens the ceiling Task 24 declared, on the one ground that reopens
it.** That task's brief says it outright:

> There is **no save file** — the save is in the cloud and nothing local holds
> a sample — so real values are not available. Everything below is read off the
> code.

Every number in `docs/save-slots.md` is a consequence of that sentence. A save
does not make the inference cleverer; it supplies the thing the inference never
had.

## What the ceiling actually is

From `docs/save-slots.md`, on the current build:

| | Slots |
| --- | ---: |
| Distinct slots seen at all | 2,268 |
| Written somewhere in the bundle | 1,420 |
| — proposed from what is written | 813 |
| — written only with constants, unnameable this way | 623 |
| —— of those, only ever 0 or 1, so flags | 493 |
| **Read but never written — untouchable by this method** | **848** |

And `docs/unknown-indexes.md` holds **34 ragged indexes** a repository needs
and nothing in the game names.

The 848 are the point. They are read by the game and written by the server, so
no amount of reading the bundle will ever say what they hold. A save holds
their values.

## What a value is evidence of, and what it is not

Four signals, strongest first. Each is a **proposal**, never a binding — the
existing rule holds: a proposal is printed in the deciphered logic only once
somebody sets `verdict = "confirmed"`.

1. **A list's length against a shipped table.** A slot holding 68 entries where
   `CustomLists.SpelunkUpg` has 68 is almost certainly indexed by spelunk
   upgrade. This is the strongest signal a save carries and it is the one that
   speaks directly to `docs/unknown-indexes.md`, which is a question about
   *what indexes a row*, not about what the row holds.
2. **Shape.** A slot that is always 0 or 1 is a flag; one that only rises is a
   counter; one holding a string that matches a known item id is an item
   reference. This mostly *refutes*: a proposal saying slot 42 is a purchase
   count, against a save holding `"Blank"` there, is wrong and cheap to
   discard. **Refutation is worth more than confirmation here** — it is the
   half that cannot be a confident wrong name.
3. **Agreement across the account's characters.** A per-character slot that
   differs between characters is per-character; one that is identical in all of
   them is account-wide. That distinction is currently guessed.
4. **Change over time.** A slot that moves when the player does a known thing
   is that thing. Needs two saves.

## The trap, stated before the work starts

**One save is one account.** A slot that is 0 in it is not thereby a flag — it
may be content this player has not reached, a feature not yet unlocked, or a
list the server has not grown. Naming from a single observation is exactly the
confidently-wrong failure decision 22 exists to stop, and it will look more
convincing than anything the code-reading method produced, because it will have
a real number behind it.

The rule this task should hold: **a value can refute a proposal on its own; it
can support one only alongside something the code already said.** Evidence kind
`save` ranks below `rule` and `function`, and a slot whose *only* evidence is a
save value goes to the report, not to a name.

## Deliverables

1. A loader for the save, reading it from a path **outside the repository**.
   The save carries the account's usernames (`save.GetPlayersUsernames` is read
   by 25 rules), so it must not be committed, and the tool should take a path
   rather than assume one.
2. A save-evidence pass in `tools/save_slots.py`: length correlation against
   the shipped sections, shape classification, per-character versus account-wide.
3. Refutations reported separately and first, because they are the sound half.
4. `docs/unknown-indexes.md` gaining a length-correlation column where a save
   offers one.
5. No entry promoted to `confirmed`. That stays the maintainer's edit.

## Open questions for the round

- **How many saves, and can they be taken twice?** One save gives shape; two
  taken a week apart give change, which is the only signal that identifies a
  counter by what it counts. Worth asking before the method is fixed around one.
- **What form does the save arrive in** — the raw cloud JSON, or something
  already decoded? This decides whether step 1 is a loader or a decoder.
- **Does a save value ever get to promote a proposal on its own?** The brief
  above says no. That is a recommendation, not a decision, and it is the one
  the maintainer should overrule if they disagree.
- **Do the 493 constant-written flags get a save column at all,** or is
  "0 for this account" so weak it should not be printed next to real evidence?

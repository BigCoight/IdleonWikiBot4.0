# Task W117 — Research answers for the issues

**Model:** Opus · **Effort:** low · **Size:** M — reading the game's code and answering; no page or module work. Opus for reading minified rule code; low because each answer is a trace, not a design.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

Issue #9 (To-Do Part 7) and #2 (Bugs for Lava). Read each item on GitHub (`gh issue view <n> --repo BigCoight/IdleonWikiBot4.0`) before answering.

## The work

Answer each from the newest build's code (1.25), showing the code that decides it, in the house style of #2's comments (What the game says / What it does / The fix, where it is a bug):

1. #9: Is Cooking EXP raised by Voidwalker's Left Hand of Learning when Voidwalker's Cooking level is the highest? Show the code. (Marked Important.)
2. #9: Which bosses or enemies count toward the daily 150 gem drops limit from bosses.
3. #9: Atom Collider: is the stated unlock order true (Compass Magnesium, Compass Aluminium, Jelly Operation, Minehead, Sushi Station, Luminous Menagerie)?
4. #9: Upgrade Vault: every upgrade whose description does not match what the code does.
5. #2: Why small stacked Green Mushroom sprites jiggle on the TV Outpost map.
6. #2: Is Gud EXP Stamp applying the class EXP multiplier?
7. #2: What makes Bubba's dice rolls go down after Sooshi Megaflesh, which says worse rolls are ignored.

## Output

One file, `.claude/research/W117-answers.md`, an answer per item, each ready to post as a GitHub comment. **Do not post**: the master posts them and ticks the boxes. Where an answer shows a page is wrong (Atom Collider's sentence, an Upgrade Vault text), say which page and line; the page fix is another task's.

## Acceptance

Every answer cites the code it read on 1.25. **CHECK, DON'T RECALL.**

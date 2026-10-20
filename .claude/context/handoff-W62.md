# Handoff: branch task-W62-issue-6b

**State:** merge-ready. Main was merged in at cc961936; nothing is pushed. Worktree: `wt-W62`.

## On the wiki (sent and verified)

| Page | Change |
| --- | --- |
| Module:Bonuses/data.json | Daily Ribbons, Ribbon Rank Up Chance and Ribbon Bonus Ranks, with their 20 bonus rows; the Arcane Crystal Bonus on Drop Rate, Class EXP and nine AFK Gains |
| Module:ItemSource/data.json | Star sign drops from the game (Blue Hedgehog's ring added); candy sources named by the game's rows |
| Module:Talent/data.json | Ribbon Winning feeds Daily Ribbons; Unending Loot Search feeds Loot Value |
| Module:Worlds/data.json | Both dog features show Pet Dog.gif; the World 7 placeholder picture dropped |
| Module:AtomCollider/data.json | The max-level box names the super bit page |
| Cooking | The Ribbon Sources lists are three BonusModifiers tables |
| GitHub issue #2 | Comment on Tobiko Maki's fixed 10% chance (text shows 20%) |

Earlier sends in this branch: listed in `.claude/changes/W62-issue-6b.md`.

## Held, not sent

| Page | Why |
| --- | --- |
| Module:Minehead/data.json | 31 opponents gain hit points and depth charges, from main's change; for its owner to send |
| Module:Divinity/data.json | Two offerings' costs written as whole numbers; not this branch's change |
| Module:Caverns/data.json | The live page is on 1.22; the bell's titles and texts now come from the game, but a send carries every 1.23 change of the page |
| Nine vendor shop GIFs | Parked by the maintainer: some backgrounds are wrong |

## Tests

The touched tests pass, except two in `tests/test_overrides_store.py` that fail the same way on main:

- `not_data.toml` is not declared in `FOLDER_OF`;
- `wiki_bonus_tabs` is declared, but it has no file.

ruff and mypy are clean on every changed file.

## Open

- **Proposed session:** "Alchemy pay-to-win levels named in the bonus lists". `save.CauldronP2W` needs a repository built from the game's code before the bonus flow can name it.
- **Proposed session:** "Bonus matching by position reads the ordered list".
- **`unread-bonuses`** lists 141 rows on 1.23. The real cases among them still need a person to sort them from the placeholder rows:
  - Clamworks reward 2;
  - Breeding arena bonuses 16 to 31, which nothing asks for;
  - companion `w6a2`.
- **Kept as they are:**
  - the placeholder-names list is a vocabulary other checks use, not a claim about a row;
  - the section-index names are written by code.

# Task T4: cut player, weapon, helmet and skill sprites into named animations

**Model:** Opus · **Effort:** `medium` · **Size:** M.
- The cutter exists for monsters, NPCs and scenery. The work left is reading how the game divides and names the player's sheets, then naming each frame set from the game's own data.
- Mostly tracing game code and the pak's sprite records, then one shared cutting path with a test.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Why

`sprites` (`core/cli/sprites.py`) cuts monster, NPC and scenery sheets into animations. The player character's sheets are exported only as raw numbered sheets under `generated/exported/<v>/images/_other/sprite/`, uncut and unnamed. On 1.26 these are:

| Game sprite (`_resources.json`) | Raw folder | Sheets |
| --- | --- | --- |
| Player (21) | `sprite-21-` | 15 |
| Weapon (25) | `sprite-25-` | 12 |
| Helmet (32) | `sprite-32-` | 2 |
| WeaponCape (574) | `sprite-574-` | 26 |
| WeaponShirt (684) | `sprite-684-` | 11 |

The maintainer wants all of them: every player animation, every helmet, every weapon (and cape and shirt) animation, and the skill and attack animations if the game has them.

## The work

1. **Find every sheet.**
   - Start from the five sprites above. Then trace the bundle for every other sprite the player actor draws: attack and skill effects, skilling tools, pets on the player, and so on.
   - `Bullet`, `BulletM`, `Bullet2` and `Buff` are candidates for skill effects. Confirm each from the code that spawns it.
2. **Read the game's division and names.**
   - Read each sheet's frames and animations from the pak's sprite records (`MbsSprite` animations: names, frame counts, sizes, durations), as `store.npcs` does for NPCs.
   - Name each animation from what the game calls it. Name each equipment frame set after the item it shows, by joining the item's sprite index in the item table to its name.
   - Never name anything by a guessed position. An animation or frame set the game gives no name stays under its number and is listed.
3. **Cut into the shared path.**
   - Extend the existing cutter (`store` and `sprites`), not a copy of it.
   - Write GIFs, plus a single PNG where an animation is one frame, under `images/Player/Sprites/<kind>/` (Player, Weapons, Helmets, Capes, Shirts, Skills).
   - Add the new outputs to `_index.json`, so every frame is written, excluded or skipped, and named.
4. **Check.**
   - A test with a cut kept with it: one player animation, one weapon and one helmet, exact frame counts.
   - An invariant on the newest build: every frame of the listed sprites is written exactly once.
   - Update `docs/commands.md` for `sprites`.

## Out of scope

- Uploading to the wiki: a later go, through `wiki-files` or `wiki-animations`.
- Composing a full dressed character (body plus gear) into one picture. Note how the game layers the parts, for a later task.

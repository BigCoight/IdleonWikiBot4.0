# The findings, tried on the game's own code: the trial

Build 1.27a, 2026-12-23. Seven findings and four Max Charge texts known to be right, each run in the game's own code with the bonus off and on, and
judged by a rule taken from its text alone. All seven were confirmed, and all four right texts passed.

## The runner

`core/harness/loaded.py` starts the game in Node from an archived bundle and a save file. The game's own start-up scene, cloud-save reader and map
scripts run, so every cache a formula reads was filled by the game. Nothing is sent anywhere, and saving is switched off. A read that nothing
supplies is named beside the answer.

**Against the running game** (`python -m idleonwikibot.core.tools.checks.harness_oracle`, build 1.20b): 353 of the 431 recorded answers are calls to a
named function. 335 are reproduced, with none thrown and no read unsupplied. The earlier harness reproduced 130.

The save was written some hours after the recording. Four of its values are set back for the comparison
(`tests/fixtures/outside_data/recording_moment.json`), each found because it makes recorded answers exact. Without them 325 still match, or 326 with the one recorded as empty where the game gives not-a-number.

The 18 that differ:

| Answers | Why |
| --- | --- |
| 11: the Construction mastery bonus and ten build speeds | One step of the mastery (1415 recorded, 1420 here), which the levels gained since the recording moved. With 1415 set, the two build speeds tried (players 0 and 3) are exact |
| 1: the ribbon of meal 11 | The recorded call holds an expression, not a number, which the reader does not work out |
| 1: the Equinox bar rate | Recorded rounded: 68507 against 68507.488 |
| 5: three character stats, all-skill efficiency, Worship efficiency | **Not explained.** They are within 1.6%, and no single saved value makes them exact. The trial does not judge any of the five |

## The trial

Every number is the game's own, on the bare account (35 systems of the save emptied) and on the full one.

| Bonus | The text | Bare account | Full account | Result |
| --- | --- | --- | --- | --- |
| Arena rank 19 | 1.30x Spelunking POW | 2,261 to 70,102: 31x | 31x | confirmed |
| Arena rank 24 | 1.50x Spelunking POW | 70,102 to 183,168: 2.61x | 2.61x | confirmed; rank 19 is always owned first |
| Arena rank 25 | +35% Research EXP | 7.215 to 7.215 | 656.2 to 656.2 | confirmed: reaching it adds nothing |
| Grand Captain | +20% Captain EXP | 1.919 to 1.956 | 21.04 to 21.21 | confirmed: 0.15 of what True Naval Captain adds with the same words (3 points, not 20) |
| Mallay, upgraded | 1.50x Drop Rate | 23.04 to 29.95: 1.30x | 1.30x | confirmed; the plain 1.30x is right |
| Spirit Reindeer, upgraded | 2.50x Gold Ball Shop bonuses | 50 to 50: 1.00x | 1.00x | confirmed; the plain 2.00x is right |
| Demonicle | the first 5 Armory upgrades 50% cheaper | places 2, 3 and 5 unchanged | the same | confirmed; places 6 to 9 cost half and place 10 a third less. Places 1 and 4 are free |
| Prayday Stamp, GOSPEL LEADER, Frigid Soul Card, Charge Syphon | +N% Max Charge | N points | N points | the texts are right |

POW is the last formula (`Spelunk("POW")`), not only the function that holds the bonus. Max Charge is the player-info screen's own line, which the
game prints with a percent sign (`18551]18801%` with the stamp at level 100, a stamp the account raises to 250%).

## The property rules

`core/bonuses/text_properties.py` turns a wording into what must hold; `core/bonuses/property_run.py` holds it against accounts that keep none, a few
or all of the save's systems, and gives the smallest account that breaks it. `python -m idleonwikibot.core.tools.checks.property_trial` is the trial.

Six accounts were used: none of the 35 systems kept, 6 drawn at random (twice), 18 drawn at random (twice), and all. Each of the seven findings broke its rule on
every one of the six, so the bare account is the smallest example of each. The four Max Charge texts, the plain Mallay and the plain Spirit Reindeer held on all six,
and no run failed.

What the trial taught, for the wider run:

- **`+N%` on a plain number cannot be judged from the two numbers alone.** It joins a sum with other bonuses, so its share is small on a real account
  even when it is right. It is judged against another bonus with the same words; without one, only no rise at all, or too large a rise, is a fault.
- **The figure must be the one the game shows on that account.** Other bonuses raise a stamp, a bubble or a talent level; the text's bare figure
  called three right texts wrong.
- **Where the character stands matters.** In the Glunko cave the game puts a fixed drop rate in place of the account's, and Mallay did nothing there.
  The trial uses the second character.
- **Which saved slot turns a bonus on is set by hand.** For the full list, a table of slots by repository is the work left.

Not done: the kinds "all skills", "X% chance", "the next level is never worse" and "nothing else changes"; the proposed fixes, which the approved steps
put after the trial.

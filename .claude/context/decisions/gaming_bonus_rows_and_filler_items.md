# Gaming bonus rows without text, and items named by filler

Answers of the question round, 2026-11-21.

1. **A value no curve kind writes is a `formula` curve.** A new PerLevel kind whose notation is the readable formula (`{1 + high score^0.5 ÷ 100}`) and whose value the calculator gadget computes from `formula`. Added to `core/wiki/curves.py`, `Module:PerLevel` and the gadget together; the module and the gadget are each published with their own go.
2. **The bot's wording is labelled.** Where the game draws no text for a bonus, the wording is the wiki's, kept in `overrides/wiki/bonus_systems.toml` by the row's shop. The row carries `wording: "bot"`; Module:Bonuses draws it in italics with a tooltip saying the game shows no text for it.
3. **An MSA bonus reads its gating Superbit's words with the amount as the fill**: `+{% bonus Class EXP`, the fill counting total waves. A Jade-gated bonus, whose words hold no amount, takes the same shape in the bot's wording, labelled.
4. **This task may build repositories and facts**: the facts naming filler-named items from where the game counts them, the `DisplayNameRepo` pass that applies them, and the filler check.

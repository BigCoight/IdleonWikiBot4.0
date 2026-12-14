# Guild texts, Gaming screen lines, card drop calculator

## Answers

1. Guild Bonuses: the two screen lines as one text, no `...`; a space where the first line breaks on a word that carries on, a full stop otherwise (`core/text.py` `continued`).
2. Gaming Bonuses: the screen's own line, its drawn count named by the `[[wording]]` counter in brackets. Nugget and POiNG take their import's effect line plus "x{" once the import can be joined declaratively; Palette keeps the wiki's label (pictures only). The wiki's words stay in `[[wording]]` as the labelled fallback for a build whose code draws no line.
3. Coral Kid: the published formula stays (it is the game's: `getLOG` divides by 2.30259); one line under Transmute says where each kills step lands.
4. Megalodon: the sentence read from the code, as drafted.
5. Card drop calculator on Cards: one box per term of the card drop multiplier (the Card Stamp its own box), with the card's table chance, Drop Rate and each skill's AFK rates; outputs the multiplier, the table chance found and not found, a kill's chance of each, and each AFK screen's hours per card. Every formula is a rules fact (`card_chance_rules`, `card_drop_sites`).

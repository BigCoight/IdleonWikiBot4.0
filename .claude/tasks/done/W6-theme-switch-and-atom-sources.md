# Task W6 — Pinned columns follow the theme switch; the atom sources in order, named as the game names them

**Model:** Opus · **Effort:** `medium` · **Size:** M — one gadget fix, measured and reproduced; one subject fix read from the game. Both sandboxed and sent with a go.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

Eleven, via the maintainer (2026-11-03), with a screenshot of Atom Collider. Many layouts break when switching from dark mode to light, and the other way. The atom listing is still wrong: it should read "Compass (Magnesium Atom), Compass (Aluminium Atom), Minehead, Sushi Station, Jelly Operator, and Luminous Menagerie". Jelly comes after Sushi Station, and it is **Operator**, not Operation.

## What was measured

- **The theme switch** (`MediaWiki:Gadget-theme-selector.js`) swaps `theme-dark` and `theme-light` on `<body>`, and the site's `--base-*` and `--contrast-*` variables follow it. Swapping the class by hand recolours every GameTable cell correctly, except the pinned ones.
- **Why the pinned columns break:** `MediaWiki:Gadget-GameTableLayout.js` `pin()` writes each pinned cell's computed background into its inline style (`cell.style.backgroundColor = backgroundOf(cell)`). The colour of the theme the page loaded in is frozen there.
- **Reproduced on Atom Collider, table view:** after switching dark to light, the Name column stayed `rgb(34, 34, 48)`. After a repaint it was white, but the names were white text on white, which still leaves them unreadable.
- **The atom sources** come from `subjects/world_3/atom_collider/atom_collider.py`. `FEATURES` maps `JellyOperation` to "Jelly Operation", but the game's text says "Jelly Operator" ("Jelly_Operator_Bloodcell_gain", "World 7's Jelly Operator"). The heading lists `AtomRulesFacts.opens` in code order: Compass, Compass, JellyOperation, Minehead, SushiStuff, MenagerieStuff.

## The work

1. **Gadget:** a pinned cell takes its background from the stylesheet, not a frozen inline colour. For example, a `gt-stick` rule using the same variables (`var(--base-2)`), and the row's stripe through a class or `inherit`. Its text colour must also follow the theme. Check every GameTable page with pinned columns, in both themes, switched both ways, at 375 px and on desktop. Build on the gadget as W4 left it (live revid 107520, `cellAt` for colspans); edit main's gadget copy (`.claude/context/state/mediawiki/Gadget-GameTableLayout.js`) and publish it with a go.
2. **The name:** the source's name is read as the game words it, not typed. "Jelly Operator" comes from the game's text or the place's own name; the wiki page it links to is checked to exist.
3. **The order:** list each opening source in the order of the atom it goes with. Each new atom's text names its source: Silicon names Minehead, Phosphorus Sushi Station, Sulfur Jelly Operator and Chlorine Luminous Menagerie; the Compass upgrades name Magnesium and Aluminium. The match is read from the data; a source that matches no atom is reported, not dropped.
4. Sandbox pass, a red/green change list, and the maintainer's go for the gadget and the Atom Collider data.

## Acceptance

On every GameTable page, switching themes either way recolours every cell with no reload. The Atom Collider heading reads Compass (Magnesium Atom), Compass (Aluminium Atom), Minehead, Sushi Station, Jelly Operator, and Luminous Menagerie, all drawn from the game. **CHECK, DON'T RECALL.**

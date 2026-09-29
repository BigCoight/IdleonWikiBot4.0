# W6: Data:Autolink terms for the links the swap no longer carries

Source: `.claude/scratch/autolink_candidates.py` over the live tables of every W6
subject. A link in a game column is not carried as a note any more; a term here
puts it back wherever the game's text says the words. 154 distinct links, 169
uses; the terms below are the page and feature names. Left out: common words
(items, cards, monsters, sample, nugget, bubbles), sentence-long links, and the
prayers (Module:Worship links each prayer itself).

Terms match whole words, case and all, first time in a cell; the longest wins.

```
{{AutolinkTerm|Laboratory}}
{{AutolinkTerm|Construction}}
{{AutolinkTerm|Trapping}}
{{AutolinkTerm|Refinery}}
{{AutolinkTerm|Sneaking}}
{{AutolinkTerm|Stamps}}
{{AutolinkTerm|Exalted Stamps|target=Stamps}}
{{AutolinkTerm|Statues}}
{{AutolinkTerm|Statue|target=Statues}}
{{AutolinkTerm|Shrines|target=Construction#Shrines}}
{{AutolinkTerm|Vials}}
{{AutolinkTerm|Quests}}
{{AutolinkTerm|Talents}}
{{AutolinkTerm|Masterclasses|target=Classes}}
{{AutolinkTerm|Deathnote}}
{{AutolinkTerm|Death Note|target=Deathnote}}
{{AutolinkTerm|Crystal Mobs}}
{{AutolinkTerm|Ribbons|target=Cooking#Ribbons}}
{{AutolinkTerm|Meals|target=Cooking#Meals}}
{{AutolinkTerm|Gold Food|target=Food#Golden Food}}
{{AutolinkTerm|Killroy|target=Killroy's Slaughterhouse}}
{{AutolinkTerm|Orion|target=Orion the Great Horned Owl's Feather Enterprise}}
{{AutolinkTerm|Poppy|target=Poppy the Kangaroo Mouse's Fish Pond}}
{{AutolinkTerm|Bubba|target=Bubba the Chonky Seal's Arctic Market of Meats}}
{{AutolinkTerm|Tachyons|target=Arcane Cultist}}
{{AutolinkTerm|Prisma Bubbles|target=Arcane Cultist}}
{{AutolinkTerm|The Slab}}
{{AutolinkTerm|Tower Defence}}
{{AutolinkTerm|Monument}}
{{AutolinkTerm|Jade Emporium|target=Sneaking#Jade_Emporium}}
{{AutolinkTerm|Pet Arena|target=Breeding#Pet_Arena}}
{{AutolinkTerm|Sushi Station}}
{{AutolinkTerm|The Clamworks}}
{{AutolinkTerm|Weekly Battles}}
{{AutolinkTerm|Bonus Ballot}}
{{AutolinkTerm|Multi Meritocracy}}
{{AutolinkTerm|Legumulyte}}
{{AutolinkTerm|Voidwalker}}
{{AutolinkTerm|Gallery|target=The Gallery}}
{{AutolinkTerm|Equinox}}
{{AutolinkTerm|Summoning}}
{{AutolinkTerm|Breeding}}
{{AutolinkTerm|Divinity}}
{{AutolinkTerm|Minehead}}
{{AutolinkTerm|Star Signs}}
{{AutolinkTerm|Shiny Critters|target=Trapping#Shiny Critters}}
```

To check before the go: that each target page or section exists (the tool reads
them with action=query), and that no term is a word the game uses in another
sense on the pages Autolink already serves (Spelunking, Tasks).

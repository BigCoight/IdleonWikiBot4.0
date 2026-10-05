"""Gives each bonus model its curve from its own columns: the class's base
becomes `BonusCurved`, and an `own_curve` is added. Prints what it changed."""
import ast, pathlib, re, sys

ROOT = pathlib.Path(__file__).parents[3] / "idleonwikibot" / "models"

# class -> (file, body of own_curve, docstring: the game's rule)
PER = "the bonus is the level times this"
CLASSES = {
    "CookingMeal": ("world4/cooking_meal.py", "LevelCurve.per_level(self.bonus_qty)",
                    "``level × MealINFO[r][2]`` (``TalentCalc(-6)``)"),
    "ResearchGridBonus": ("world7/research_grid_bonus.py", "LevelCurve.per_level(self.bonus_per_level)", PER),
    "SummoningUpgrade": ("world6/summoning_upgrade.py", "LevelCurve.per_level(self.bonus_quantity)",
                         "``level × SummonUPG[t][6]`` (``Summoning(\"SummUpgBonus\")``)"),
    "FountainUpgrade": ("world5/hole/fountain_upgrade.py", "LevelCurve.per_level(self.bonus_per_level)", PER),
    "SpelunkingUpgrade": ("world7/spelunking/upgrade.py", "LevelCurve.per_level(self.bonus_per_level)",
                          "``SpelunkUpg[t][4] × level`` (``Spelunk(\"ShopUpgBonus\")``)"),
    "JarCollectible": ("world5/hole/jar_collectible.py", "LevelCurve.per_level(self.bonus_per_level)",
                       "``level × HolesInfo[67][t]``'s second field (``Holes2(\"JarCollectibleBonus\")``)"),
    "SushiStationUpgrade": ("world7/sushi.py", "LevelCurve.per_level(self.bonus_per_level)", PER),
    "LegendTalent": ("world7/legend_talent.py", "LevelCurve.per_level(self.bonus_value)", PER),
    "SneakingUpgrade": ("world6/sneaking_upgrade.py", "LevelCurve.per_level(self.bonus_per_level)",
                        "``level × NinjaUpg[t][5]``"),
    "CosmoUpgrade": ("world5/hole/cosmo_upgrade.py", "LevelCurve.per_level(self.bonus_per_level)", PER),
    "CoveUpgrade": ("world5/hole/cove_upgrade.py", "LevelCurve.per_level(self.bonus_per_level)", PER),
    "ZenithMarketUpgrade": ("world7/zenith_market_upgrade.py", "LevelCurve.per_level(self.bonus_per_level)",
                            "``floor(ZenithMarket[t][4] × level)`` (``Spelunk(\"ZenithMarketBonus\")``)"),
    "FarmingMarketUpgrade": ("world6/farming_market_upgrade.py", "LevelCurve.per_level(self.bonus_per_level)", PER),
    "OrbletMarketUpgrade": ("world6/exotic_market.py", "LevelCurve.per_level(self.bonus_per_level)", PER),
    "DancingCoralUpgrade": ("world7/dancing_coral_upgrade.py", "LevelCurve.per_level(self.bonus_per_level)", PER),
    "TieredUpgrade": ("misc/tiered_upgrade.py", "LevelCurve.per_level(self.value)",
                      "``level × <list>[t][5]`` (``GrimoireUpgBonus``, ``ArcaneUpgBonus``, ``ArmoryUpgBonus``)"),
    "Card": ("card/card.py", "LevelCurve.per_level(self.bonus)", "the bonus is the tier times this"),
    "AtomCollider": ("world3/atom_collider.py", "LevelCurve.per_level(self.bonus_per_lv)",
                     "``Atoms[t] × AtomInfo[t][4]`` (``AtomCollider(\"AtomBonuses\")``)"),
    "EmperorBonus": ("world6/emperor_bonus.py", "LevelCurve.per_level(self.value)",
                     "this much each time the bonus is awarded (``Thingies(\"EmperorBon\")``)"),
    "FarmingSticker": ("world6/farming_sticker.py", "LevelCurve.per_level(self.value_per_sticker)",
                       "this much a sticker"),
    "BellBonus": ("world5/hole/bell.py", "LevelCurve.per_level(self.value)",
                  "``level × HolesInfo[59][2t+1]`` (``Holes(\"BellBonuss\")``)"),
    "PoppyBonus": ("world7/poppy_bonus.py", "LevelCurve.per_level(self.amount)", PER),
    "OrionBonus": ("world7/orion_bonus.py", "LevelCurve.per_level(self.amount)", PER),
    "SaltLick": ("world3/salt_lick.py", "LevelCurve.per_level(self.base_bonus)",
                 "``level × SaltLicks[e][3]`` (``SaltLick``)"),
    "BreedingShinyBonus": ("world4/breeding_pet.py", "LevelCurve.per_level(self.per_level)", PER),
    "DungeonItem": ("dungeons/dungeon_item.py", "LevelCurve.per_level(self.increment, self.base_value)",
                    "``DungItems[6] + DungItems[2] × level`` (``DungeonCalc(\"BonusCalcs\", 1)``)"),
    "StampData": ("item/specific/stamp_item.py", "LevelCurve.of(self.scaling)", "the stamp's scaling"),
    "AlchemyBubble": ("world2/alchemy_bubble.py", "LevelCurve.of(self.scaling)", "the bubble's scaling"),
    "ArcadeBonus": ("arcade/arcade_bonus.py", "LevelCurve.of(self.scaling)", "the bonus's scaling"),
    "GuildBonus": ("misc/guild_bonus.py", "LevelCurve.of(self.scaling)", "the bonus's scaling"),
    "DungeonPassive": ("dungeons/dungeon_passive.py", "LevelCurve.of(self.scaling)", "the passive's scaling"),
    "PostOfficeUpgrade": ("world2/post_office_upgrade.py", "LevelCurve.of(self.scaling)", "the bonus's scaling"),
    "SpelunkingChapterBonus": ("world7/spelunking/chapter.py", "LevelCurve.of(self.scaling)", "the bonus's scaling"),
}

IMPORT = "from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve\n"
for name, (relative, body, rule) in CLASSES.items():
    path = ROOT / relative
    text = path.read_text(encoding="utf-8")
    tree = ast.parse(text)
    node = next((one for one in tree.body if isinstance(one, ast.ClassDef) and one.name == name), None)
    if node is None:
        sys.exit(f"{name}: no class in {relative}")
    bases = [ast.unparse(one) for one in node.bases]
    if "BonusCurved" in bases:
        print("already", name)
        continue
    if bases != ["Model"]:
        sys.exit(f"{name}: bases {bases}")
    fields = {target.id for item in node.body if isinstance(item, ast.AnnAssign)
              for target in [item.target] if isinstance(target, ast.Name)}
    for used in re.findall(r"self\.([a-z_]+)", body):
        if used not in fields:
            sys.exit(f"{name}: no field {used} (fields {sorted(fields)})")
    lines = text.split("\n")
    end = node.end_lineno  # 1-based, last line of the class
    method = ["", "    def own_curve(self) -> LevelCurve | None:",
              f'        """{rule[0].upper() + rule[1:]}."""', f"        return {body}"]
    lines[end:end] = method
    start = node.lineno - 1
    lines[start] = lines[start].replace(f"class {name}(Model):", f"class {name}(BonusCurved):", 1)
    text = "\n".join(lines)
    if IMPORT not in text:
        text = re.sub(r"(from idleonwikibot\.models\.base import [^\n]+\n)", r"\1" + IMPORT, text, count=1)
    if IMPORT not in text:
        sys.exit(f"{name}: no models.base import to follow in {relative}")
    path.write_text(text, encoding="utf-8")
    print("curved", name, relative)

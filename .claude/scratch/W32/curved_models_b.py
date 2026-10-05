"""Batch B: models whose curve is a game rule over their own columns, or who
carry a second curve. Each class's base becomes `BonusCurved`; `own_curve`, and
`other_curves` with its fields where it has more than one. Prints what changed."""
import ast, pathlib, re, sys

ROOT = pathlib.Path(__file__).parents[3] / "idleonwikibot" / "models"

# class -> (file, own_curve body or None, {extra field: (body, doc)}, own doc, constants)
CLASSES = {
    "TalentDetail": ("talent/talent_detail.py", "LevelCurve.of(self.first)",
                     {"second_curve": ("LevelCurve.of(self.second)", "What the text's ``}`` is at each level: the second scaling.")},
                     "the first scaling, what the text's ``{`` is", {}),
    "GameClass": ("misc/game_class.py", "LevelCurve.of(self.family_scaling)",
                  {"second_curve": ("LevelCurve.of(self.second_family_scaling)", "What the family bonus's ``}`` is at each level.")},
                  "``FormatBonuses(level, func, x1, x2)`` over the family scaling", {}),
    "ConstructionShrine": ("world3/construction_shrine.py",
                           "LevelCurve.per_level(self.increment, self.base_bonus - self.increment)",
                           {}, "``(level − 1) × ShrineInfo[t][3] + ShrineInfo[t][2]`` (``Shrine``)", {}),
    "RoyalStatue": ("world7/royal_statue.py",
                    "LevelCurve.per_level(self.bonus_per_level, self.base_bonus - self.bonus_per_level)",
                    {}, "``base + per × (level − 1)``; its ``}`` is one plus that over 100", {}),
    "FarmingLandRankUpgrade": ("world6/farming_land_rank_upgrade.py",
                               "LevelCurve.per_level(self.value) if self.curve_most is None or self.curve_half is None "
                               "else LevelCurve.decayed(self.curve_most * self.value, self.curve_half)",
                               {}, "the value a level, or ``most × value × level ÷ (half + level)``", {}),
    "ExoticMarketUpgrade": ("world6/exotic_market.py",
                            "LevelCurve.decayed(self.bonus_value, self.DIMINISHING_HALF) if self.diminishing == 1 "
                            "else LevelCurve.per_level(self.bonus_value)",
                            {}, "``bonusValue`` a level, or ``value × level ÷ (1000 + level)`` where it diminishes",
                            {"DIMINISHING_HALF": ("1000", "The level a diminishing bonus is half grown at: the game's ``value * level / (1000 + level)``.")}),
    "HoleMeasurement": ("world5/hole/hole_measurement.py",
                        "LevelCurve.decayed(self.base_bonus, self.CAP_HALF) if self.approaches_cap "
                        "else LevelCurve.per_level(self.base_bonus)",
                        {}, "``base × level ÷ (100 + level)`` where it approaches its cap, else ``base`` a level "
                            "(``Holes(\"MeasurementBaseBonus\")``)",
                        {"CAP_HALF": ("100", "The level a capped measurement is half grown at (``100 + level``).")}),
    "MonumentReward": ("world5/hole/monument_reward.py",
                       "LevelCurve.decayed(self.value, self.DECAY_HALF) if self.value >= self.DECAYS_FROM "
                       "else LevelCurve.per_level(self.value)",
                       {}, "its value a level below 30, else ``0.1 × ceil(level ÷ (250 + level) × 10 × value)`` "
                           "(``MonumentROGbonuses``), drawn without the tenth's rounding",
                       {"DECAYS_FROM": ("30", "A value at or above this decays toward it rather than adding per level."),
                        "DECAY_HALF": ("250", "The level a decaying reward is half grown at (``250 + level``).")}),
    "BigFishBonus": ("world7/big_fish_bonus.py", "LevelCurve.decayed(self.max_bonus, self.HALF)",
                     {}, "``max × level ÷ (100 + level)`` (``Spelunk(\"BigFishBonuses\")``)",
                     {"HALF": ("100", "The level a piece of advice gives half its max at (``100 + level``).")}),
    "KidBonus": ("world7/coral_rules.py",
                 "LevelCurve.per_level(self.per) if self.kind == \"linear\" else LevelCurve.decayed(self.most, self.half or 0)",
                 {}, "``per`` a level, or ``most × level ÷ (half + level)``", {}),
    "WorshipPrayer": ("world3/worship_prayer.py",
                      "LevelCurve.per_level(self.base_quantity / 10, self.base_quantity * 0.9)",
                      {"curse_curve": ("LevelCurve.per_level(self.curse_quantity_per_level / 10, self.curse_quantity_per_level * 0.9)",
                                       "The curse at each level, grown the same way over its own base.")},
                      "``round(PrayerInfo[i][3] × max(1, 1 + (level − 1)/10))`` (``prayersReal``)", {}),
    "DivinityGod": ("world5/divinity_god.py", None,
                    {"passive_curve": ("LevelCurve.decayed(self.passive_max, self.PASSIVE_HALF)",
                                       "The passive at each divinity level: ``passiveMax × level ÷ (60 + level)`` (``DivMinorBonus``)."),
                     "blessing_curve": ("LevelCurve.per_level(self.blessing_per_level)",
                                        "The blessing at each blessing level: ``blessingPerLevel`` a level (``BlesssBonus``).")},
                    "", {"PASSIVE_HALF": ("60", "The divinity level a passive is half grown at (``60 + level``).")}),
}

IMPORT = "from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve\n"
for name, (relative, body, extras, rule, constants) in CLASSES.items():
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
    fields = {item.target.id for item in node.body if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name)}
    used = set(re.findall(r"self\.([a-z_]+)", " ".join([body or "", *[b for b, _ in extras.values()]])))
    missing = used - fields
    if missing:
        sys.exit(f"{name}: no fields {sorted(missing)} (has {sorted(fields)})")
    lines = text.split("\n")
    end = node.end_lineno
    block = [""]
    for key, (value, doc) in constants.items():
        block += [f"    #: {doc}", f"    {key}: ClassVar[int] = {value}", ""]
    for key, (_, doc) in extras.items():
        block += [f"    #: {doc}", f"    {key}: LevelCurve | None = None", ""]
    if body:
        block += ["    def own_curve(self) -> LevelCurve | None:",
                  f'        """{rule[0].upper() + rule[1:]}."""', f"        return {body}"]
    if extras:
        if body:
            block.append("")
        block += ["    def other_curves(self) -> dict[str, LevelCurve | None]:",
                  '        """The curves of the row\'s other marks, by field."""',
                  "        return {"]
        block += [f'            "{key}": {value},' for key, (value, _) in extras.items()]
        block += ["        }"]
    lines[end:end] = block
    start = node.lineno - 1
    lines[start] = lines[start].replace(f"class {name}(Model):", f"class {name}(BonusCurved):", 1)
    text = "\n".join(lines)
    if IMPORT not in text:
        text = re.sub(r"(from idleonwikibot\.models\.base import [^\n]+\n)", r"\1" + IMPORT, text, count=1)
    if constants and "ClassVar" not in text.split("class ")[0]:
        text = text.replace("from __future__ import annotations\n", "from __future__ import annotations\n\nfrom typing import ClassVar\n", 1)
    path.write_text(text, encoding="utf-8")
    print("curved", name, relative)

# BonusCurved: the other marks' curves, set once the row is made
mix = pathlib.Path(__file__).parents[3] / "idleonwikibot/models/common/level_curve.py"
m = mix.read_text(encoding="utf-8")
old = '''    def model_post_init(self, context: Any, /) -> None:
        super().model_post_init(context)
        if self.bonus_curve is None:
            self.bonus_curve = self.own_curve()

    def own_curve(self) -> LevelCurve | None:
        """The curve the row's own columns give; None where they give none."""
        return None'''
new = '''    def model_post_init(self, context: Any, /) -> None:
        super().model_post_init(context)
        if self.bonus_curve is None:
            self.bonus_curve = self.own_curve()
        for key, made in self.other_curves().items():
            if getattr(self, key) is None:
                setattr(self, key, made)

    def own_curve(self) -> LevelCurve | None:
        """The curve the row's own columns give; None where they give none."""
        return None

    def other_curves(self) -> dict[str, LevelCurve | None]:
        """The curves of the row's other marks (a talent's ``}``, a prayer's
        curse), by the field each is held in."""
        return {}'''
if old in m:
    mix.write_text(m.replace(old, new, 1), encoding="utf-8")
    print("mixin extended")

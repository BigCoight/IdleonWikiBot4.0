import { MarkVerdictEnum } from '../enum/markVerdictEnum';
import { TextMarkReadingModel } from '../model/textMarkReadingModel';
import { TextMarkReadoutModel } from '../model/textMarkReadoutModel';

export class TextMarkReadoutBase { constructor(public index: number, public data: TextMarkReadoutModel) { } }



export const initTextMarkReadoutRepo = () => {
    return [    
        new TextMarkReadoutBase(0, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[6][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "6",
            "named": "Overstim Meter",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Says,
                    "value": "(30 + {)",
                    "source": "Spelunk(\"OverstimBonus_PerLV\") = 30 + Spelunk(\"ShopUpgBonus\", 6, 0)",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(1, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[19][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "19",
            "named": "Less Taxes",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Says,
                    "value": "max(10, 50 - {)",
                    "source": "ShopUpgBonus: TOT[19] = max(10, 50 - TOT[19]) · Spelunk(\"TollExitTax\") = 1 - Spelunk(\"ShopUpgBonus\", 19, 0) / 100",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(2, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[25][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "25",
            "named": "Duplicate Elixirs",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Says,
                    "value": "min(5, 1 + {)",
                    "source": "ShopUpgBonus: TOT[25] = 1 + TOT[25] · the game reads it as round(min(5, Spelunk(\"ShopUpgBonus\", 25, 0)))",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(3, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[38][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "38",
            "named": "Nova Blast",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Says,
                    "value": "(20 + {)",
                    "source": "ShopUpgBonus: TOT[38] = 20 + TOT[38] · Spelunk(\"NovaBlastHitChance\") = Spelunk(\"ShopUpgBonus\", 38, 0) / 100",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(4, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[49][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "49",
            "named": "Turquoise Hardhat",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Says,
                    "value": "(1 + {%)",
                    "source": "Summoning(\"AllMasterclassDropz\"): ... * (1 + Spelunk(\"ShopUpgBonus\", 49, 0) / 100)",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(5, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[65][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "65",
            "named": "Striped Hardhat",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Says,
                    "value": "(1 + {%)",
                    "source": "RoyalG(\"BarExpRate_Base\"): cache.DNSM.rBarXPdn *= (1 + Spelunk(\"ShopUpgBonus\", 65, 0) / 100)",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(6, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[5][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "5",
            "named": "Stamina Resurgence",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the regen rate is a rate per hour built from every player's own stamina and levels",
                    "source": "Spelunk(\"StaminaRegenRate\") adds Spelunk(\"ShopUpgBonus\", 5, 0) to four other terms and reads save.PlayerDATABASE",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(7, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[7][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "7",
            "named": "Amber on the Rocks",
            "readings": [
                {
                    "mark": "~",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the chance is this upgrade's total plus two other upgrades' levels, and those are the reader's own",
                    "source": "Spelunk(\"AmberDropChance\") = min(0.8, 1 / (1 + 9 * ShopUpgBonus(67, 0)) * ((ShopUpgBonus(7, 0) + ShopUpgBonus(52, 0)) / 100))",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(8, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[18][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "18",
            "named": "Uncanny Ability to Find Narrow Passages",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "it is not a multiplier: the game adds this total to an alchemy bubble inside a floor(), and the sentence's 'x' is the game's own word rather than a factor it computes",
                    "source": "Spelunk(\"HolesToNextFloor\") = floor(min(3, 1 + (randomFloat() + (Spelunk(\"ShopUpgBonus\", 18, 0) + cache.DNSM.AlchBubbles.M11) / 100)))",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(9, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[21][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "21",
            "named": "Deep Pockets",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the example reads the depth you are on, which is an unnamed live value; the sentence's own 'Depth 7' cannot be reproduced from the expression",
                    "source": "Spelunk(\"AmberGain\"): ... * (1 + Spelunk(\"ShopUpgBonus\", 21, 0) * (save.PixelHelperActor[26].ActorEvents_713._GenINFO[70] + 1) / 150)",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(10, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[22][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "22",
            "named": "Rope Subsidy",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "no rule reads upgrade 22 anywhere in the extracted logic, so there is nothing to say it with; the other `}` rows of this section are not evidence for this one",
                    "source": "searched every rule in generated/exported/latest/logic/ for Spelunk(\"ShopUpgBonus\", 22 -- there is none",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(11, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[27][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "27",
            "named": "A Truly Exalted Find",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the chance divides by a power of the reader's own Exalted count",
                    "source": "Spelunk(\"ExaltDropChance\") = 1 / (60 * pow(8, save.Spelunk[4][3] + ...)) * (1 + Spelunk(\"ShopUpgBonus\", 27, 0) / 100)",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(12, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[28][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "28",
            "named": "A Scintillatingly Prismatic Find",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the chance divides by a power of the reader's own Prisma count",
                    "source": "Spelunk(\"PrismaDropChance\") = 1 / (100 * pow(1.5, save.Spelunk[4][4] + ...)) * (1 + Spelunk(\"ShopUpgBonus\", 28, 0) / 100)",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(13, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[40][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "40",
            "named": "Min-Maxed Nova Blasts",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "it is the name of the best tool the reader has unlocked, not a number",
                    "source": "the sentence reads \"the $ that does #x Damage\"; the tool is whichever of the ones the reader has unlocked is furthest along",
                    "occurrence": 1,
                    "covers": 0
                },
                {
                    "mark": "#",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the damage of the best tool the reader has unlocked",
                    "source": "the sentence reads \"the $ that does #x Damage\"; the tool is whichever of the ones the reader has unlocked is furthest along",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(14, <TextMarkReadoutModel>{
            "at": "SpelunkUpg[43][12]",
            "section": "SpelunkUpg",
            "column": 12,
            "row": "43",
            "named": "Grand Discoveries",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the chance halves for each Grand Discovery already made in that tunnel, and reads the reader's own level",
                    "source": "Spelunk(\"GrandDiscoveries_FindChance\") = 0.00004 * (1 + Spelunk(\"ShopUpgBonus\", 43, 0) / 100) * ... * (1 / pow(2, save.Spelunk[44][t])) * (1 + save.Lv0[19] * ...)",
                    "occurrence": 1,
                    "covers": 0
                }
            ]
        }),
        new TextMarkReadoutBase(15, <TextMarkReadoutModel>{
            "at": "SpelunkChapters[0]",
            "section": "SpelunkChapters",
            "column": 0,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Presentation,
                    "value": "the bonus's own curve, columns 3/1/2, written as a multiplier",
                    "source": "Spelunk(\"ChapterBonus\", t, i) = chapterMulti * ArbitraryCode5Inputs(SpelunkChapters[t][i][3], [1], [2], save.Spelunk[8][4t+i]) · read back as max(1, ChapterBonus(5, 1)) in AmberGain",
                    "occurrence": 0,
                    "covers": 8
                }
            ]
        }),
        new TextMarkReadoutBase(16, <TextMarkReadoutModel>{
            "at": "SummonUPG[11]",
            "section": "SummonUPG",
            "column": 11,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the upgrade's running total: its own coefficient times a level only the save holds",
                    "source": "Summoning(\"SummUpgBonus\", t) = multiplier * save.Summon[0][t] * CustomLists.SummonUPG[t][6]",
                    "occurrence": 0,
                    "covers": 26
                }
            ]
        }),
        new TextMarkReadoutBase(17, <TextMarkReadoutModel>{
            "at": "UpgradeVault[9]",
            "section": "UpgradeVault",
            "column": 9,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the vault upgrade's running total, which reads the level out of the save",
                    "source": "Summoning(\"VaultUpgBonus\", t) = save.UpgVault[t] * CustomLists.UpgradeVault[t][5]",
                    "occurrence": 0,
                    "covers": 14
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total, written as a discount rather than a bonus",
                    "source": "Summoning(\"VaultUpgBonus\", t) = save.UpgVault[t] * CustomLists.UpgradeVault[t][5]",
                    "occurrence": 0,
                    "covers": 1
                },
                {
                    "mark": "^",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a total of the ores the reader has mined",
                    "source": "the sentence reads \"Boosts Coins based on total ores mined (Total:+^%)\"",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(18, <TextMarkReadoutModel>{
            "at": "ArmoryUpg[9]",
            "section": "ArmoryUpg",
            "column": 9,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the armoury upgrade's running total, which reads the level out of the save",
                    "source": "RoyalG(\"ArmoryUpgBonus\", t) = save.RoyalG[2][t] * CustomLists.ArmoryUpg[t][5]",
                    "occurrence": 0,
                    "covers": 4
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total; this table writes most of its bonuses with `$` and four with `}`",
                    "source": "RoyalG(\"ArmoryUpgBonus\", t) = save.RoyalG[2][t] * CustomLists.ArmoryUpg[t][5]",
                    "occurrence": 0,
                    "covers": 32
                }
            ]
        }),
        new TextMarkReadoutBase(19, <TextMarkReadoutModel>{
            "at": "ArcaneUpg[9]",
            "section": "ArcaneUpg",
            "column": 9,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the tesseract upgrade's running total, which reads the level out of the save",
                    "source": "ArcaneType(\"ArcaneUpgBonus\", t) = save.Arcane[t] * CustomLists.ArcaneUpg[t][5], nineteen indices then multiplied by upgrade 39",
                    "occurrence": 0,
                    "covers": 5
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "ArcaneType(\"ArcaneUpgBonus\", t) = save.Arcane[t] * CustomLists.ArcaneUpg[t][5]",
                    "occurrence": 0,
                    "covers": 6
                }
            ]
        }),
        new TextMarkReadoutBase(20, <TextMarkReadoutModel>{
            "at": "CompassUpg[11]",
            "section": "CompassUpg",
            "column": 11,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the compass upgrade's running total, which reads the level out of the save",
                    "source": "Windwalker(\"CompassBonus\", t) = save.Compass[0][t] * the row coefficient, some indices then multiplied by upgrades 39 and 80",
                    "occurrence": 0,
                    "covers": 7
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "Windwalker(\"CompassBonus\", t) reads save.Compass[0][t]",
                    "occurrence": 0,
                    "covers": 12
                }
            ]
        }),
        new TextMarkReadoutBase(21, <TextMarkReadoutModel>{
            "at": "GrimoireUpg[9]",
            "section": "GrimoireUpg",
            "column": 9,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the grimoire upgrade's running total, which reads the level out of the save",
                    "source": "Summoning reads CustomLists.GrimoireUpg beside save.Grimoire, the shape every upgrade table in this file has",
                    "occurrence": 0,
                    "covers": 5
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "Summoning reads CustomLists.GrimoireUpg beside save.Grimoire",
                    "occurrence": 0,
                    "covers": 3
                }
            ]
        }),
        new TextMarkReadoutBase(22, <TextMarkReadoutModel>{
            "at": "MineheadUPG[5]",
            "section": "MineheadUPG",
            "column": 5,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the minehead upgrade's running total, which reads the level out of the save",
                    "source": "Minehead(\"UpgradeQTY\", t) = CustomLists.MineheadUPG[t][3] * save.Research[8][t]",
                    "occurrence": 0,
                    "covers": 5
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "Minehead(\"UpgradeQTY\", t) = CustomLists.MineheadUPG[t][3] * save.Research[8][t]",
                    "occurrence": 0,
                    "covers": 9
                }
            ]
        }),
        new TextMarkReadoutBase(23, <TextMarkReadoutModel>{
            "at": "BubbaUpg[7]",
            "section": "BubbaUpg",
            "column": 7,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the upgrade's running total, which reads Bubba's own level out of the save",
                    "source": "Bubbastuff(\"TotUpgBonus\", t) = Bubbastuff(\"RealLV\", t, 0) * CustomLists.BubbaUpg[t][3]",
                    "occurrence": 0,
                    "covers": 3
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "Bubbastuff(\"TotUpgBonus\", t) = Bubbastuff(\"RealLV\", t, 0) * CustomLists.BubbaUpg[t][3]",
                    "occurrence": 0,
                    "covers": 6
                },
                {
                    "mark": "~",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a third running total on the same row, where the sentence already spends `{` and `$`",
                    "source": "Bubbastuff(\"TotUpgBonus\", t) = Bubbastuff(\"RealLV\", t, 0) * CustomLists.BubbaUpg[t][3]",
                    "occurrence": 0,
                    "covers": 3
                }
            ]
        }),
        new TextMarkReadoutBase(24, <TextMarkReadoutModel>{
            "at": "NinjaUpg[6]",
            "section": "NinjaUpg",
            "column": 6,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the knowledge upgrade's running total, which reads the level out of the save",
                    "source": "Ninja(\"NLbonuses\", t) = save.Ninja[103][t] * CustomLists.NinjaUpg[t][5]",
                    "occurrence": 0,
                    "covers": 14
                }
            ]
        }),
        new TextMarkReadoutBase(25, <TextMarkReadoutModel>{
            "at": "GamingPalette[10]",
            "section": "GamingPalette",
            "column": 10,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the palette's running total, which reads how many of it the reader has out of the save",
                    "source": "GamingStatType(\"PaletteBonus\", t): save.Spelunk[9][i] * CustomLists.GamingPalette[i][4], or the same decayed by i/(i+25)",
                    "occurrence": 0,
                    "covers": 12
                },
                {
                    "mark": "#",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a count of the reader's own",
                    "source": "GamingStatType(\"PaletteBonus\") reads save.Spelunk[9][i], which is how many of that palette the reader holds",
                    "occurrence": 0,
                    "covers": 8
                }
            ]
        }),
        new TextMarkReadoutBase(26, <TextMarkReadoutModel>{
            "at": "ZenithMarket[6]",
            "section": "ZenithMarket",
            "column": 6,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the market upgrade's running total, which reads the level out of the save",
                    "source": "Thingies(\"ZenithMarketBonus\", t) = floor(CustomLists.ZenithMarket[t][4] * save.Spelunk[45][t])",
                    "occurrence": 0,
                    "covers": 6
                }
            ]
        }),
        new TextMarkReadoutBase(27, <TextMarkReadoutModel>{
            "at": "OrbletMarket[6]",
            "section": "OrbletMarket",
            "column": 6,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the market upgrade's running total, which reads the level out of the save",
                    "source": "Thingies(\"OrbletMarketBonus\", t) = floor(CustomLists.OrbletMarket[t][4] * save.RoyalG[23][t])",
                    "occurrence": 0,
                    "covers": 1
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "Thingies(\"OrbletMarketBonus\", t) = floor(CustomLists.OrbletMarket[t][4] * save.RoyalG[23][t])",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(28, <TextMarkReadoutModel>{
            "at": "MarketExoticInfo[1]",
            "section": "MarketExoticInfo",
            "column": 1,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the market upgrade's running total, which reads the level out of the save",
                    "source": "FarmingStuffs(\"ExoticBonusQTY\"): CustomLists.MarketExoticInfo[i][3] * save.FarmUpg[20+i], or the same decayed by lvl/(1000+lvl)",
                    "occurrence": 0,
                    "covers": 17
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "FarmingStuffs(\"ExoticBonusQTY\") reads save.FarmUpg[20+i]",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(29, <TextMarkReadoutModel>{
            "at": "LegendTalents[4]",
            "section": "LegendTalents",
            "column": 4,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the legend talent's running total, which reads its level out of the save",
                    "source": "Thingies(\"LegendPTS_bonus\", t) = round(save.Spelunk[18][t] * CustomLists.LegendTalents[t][2])",
                    "occurrence": 0,
                    "covers": 19
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "Thingies(\"LegendPTS_bonus\", t) = round(save.Spelunk[18][t] * CustomLists.LegendTalents[t][2])",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(30, <TextMarkReadoutModel>{
            "at": "LegendTalents[5]",
            "section": "LegendTalents",
            "column": 5,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same bonus in the fuller of the row's two wordings",
                    "source": "Thingies(\"LegendPTS_bonus\", t) = round(save.Spelunk[18][t] * CustomLists.LegendTalents[t][2])",
                    "occurrence": 0,
                    "covers": 19
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "Thingies(\"LegendPTS_bonus\", t) = round(save.Spelunk[18][t] * CustomLists.LegendTalents[t][2])",
                    "occurrence": 0,
                    "covers": 4
                }
            ]
        }),
        new TextMarkReadoutBase(31, <TextMarkReadoutModel>{
            "at": "SushiUPG[5]",
            "section": "SushiUPG",
            "column": 5,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the sushi upgrade's running total, which reads the level out of the save",
                    "source": "SushiStuff(\"UpgradeQTY\", t) = CustomLists.SushiUPG[t][3] * save.Sushi[2][t]",
                    "occurrence": 0,
                    "covers": 1
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "SushiStuff(\"UpgradeQTY\", t) = CustomLists.SushiUPG[t][3] * save.Sushi[2][t]",
                    "occurrence": 0,
                    "covers": 21
                }
            ]
        }),
        new TextMarkReadoutBase(32, <TextMarkReadoutModel>{
            "at": "ResGridSquares[5]",
            "section": "ResGridSquares",
            "column": 5,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the grid bonus's running total, which reads the square's level out of the save",
                    "source": "ResearchStuff(\"Grid_Bonus\", t) = CustomLists.ResGridSquares[t][2] * save.Research[0][t] * ..., with eight indices adjusted further -- 31, 67, 68, 94, 107, 112, 151, 168. On 1.22, rows 185 Cellular_Warfare and 187 Jelly_Operator_Linguistics carry it too: JellyOperation CellDMG and CurrencyMulti read them as 1 + Grid_Bonus(t) / 100",
                    "occurrence": 0,
                    "covers": 21
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "ResearchStuff(\"Grid_Bonus\", t) reads save.Research[0][t]",
                    "occurrence": 0,
                    "covers": 5
                },
                {
                    "mark": "^",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a count of the reader's own, and on three rows the total the grid bonus multiplies",
                    "source": "ResearchStuff(\"Grid_Bonus\", t, 2) multiplies by len(save.Research[11]), TotalObsLVs or TotalOccurrencesFound at indices 67, 68, 94, 107, 112 and 168",
                    "occurrence": 0,
                    "covers": 3
                }
            ]
        }),
        new TextMarkReadoutBase(33, <TextMarkReadoutModel>{
            "at": "ArtifactInfo[4]",
            "section": "ArtifactInfo",
            "column": 4,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the artifact's running total, which reads the tier the reader has it at out of the save",
                    "source": "Sailing(\"ArtifactBonus\", t, 1) picks a column of CustomLists.ArtifactInfo[t] by save.Sailing[3][t]",
                    "occurrence": 0,
                    "covers": 13
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "Sailing(\"ArtifactBonus\", t, 1) reads save.Sailing[3][t]",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(34, <TextMarkReadoutModel>{
            "at": "JewelDesc[3]",
            "section": "JewelDesc",
            "column": 3,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the jewel's bonus once the lab is drawn: it depends on which jewels are active and on the chips the reader owns, neither of which a page has",
                    "source": "Labb(\"ChipRepoJEWEL\", \"QTYowned\", i, s) reads save.PixelHelperActor[5]._ItemsAndStorageOWNED, and the jewel only counts while it is placed",
                    "occurrence": 0,
                    "covers": 24
                }
            ]
        }),
        new TextMarkReadoutBase(35, <TextMarkReadoutModel>{
            "at": "DreamUpg[1]",
            "section": "DreamUpg",
            "column": 1,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the sentence calls Total Bonus, which needs the upgrade's level",
                    "source": "Dreamstuff reads CustomLists.DreamUpg[t][2] beside save.Dream, and every one of these sentences writes the mark after the words Total Bonus",
                    "occurrence": 0,
                    "covers": 9
                }
            ]
        }),
        new TextMarkReadoutBase(36, <TextMarkReadoutModel>{
            "at": "PetUpgradeINFO[10]",
            "section": "PetUpgradeINFO",
            "column": 10,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the breeding upgrade's running total, which reads its level out of the save",
                    "source": "Breeding reads CustomLists.PetUpgradeINFO[i][4 + 2*s] and [8] beside the save, the shape every upgrade table has",
                    "occurrence": 0,
                    "covers": 12
                }
            ]
        }),
        new TextMarkReadoutBase(37, <TextMarkReadoutModel>{
            "at": "CosmoUpgrades[3]",
            "section": "CosmoUpgrades",
            "column": 3,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the monument upgrade's running total, which reads the opals invested out of the save",
                    "source": "Holes(\"CosmoBonusQTY\", t, i) = floor(CustomLists.CosmoUpgrades[t][i][0] * save.Holes[4+t][i])",
                    "occurrence": 0,
                    "covers": 2
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total",
                    "source": "Holes(\"CosmoBonusQTY\", t, i) = floor(CustomLists.CosmoUpgrades[t][i][0] * save.Holes[4+t][i])",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(38, <TextMarkReadoutModel>{
            "at": "TowerInfo[1]",
            "section": "TowerInfo",
            "column": 1,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the tower's running total, which reads the tower's own level out of the save",
                    "source": "TowerStats(\"damage\", t) reads save.TowerInfo[9+t] beside CustomLists.TowerInfo[9+t][2]",
                    "occurrence": 0,
                    "covers": 9
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a count of what the reader has unlocked -- player slots, available upgrades",
                    "source": "the sentences read \"$ Player Slots Unlocked\" and \"$ Available Upgrades\"",
                    "occurrence": 0,
                    "covers": 2
                }
            ]
        }),
        new TextMarkReadoutBase(39, <TextMarkReadoutModel>{
            "at": "ShrineInfo[1]",
            "section": "ShrineInfo",
            "column": 1,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the AFK time to the shrine's next level, which is a clock reading and not a fact about the shrine",
                    "source": "every one of the nine sentences reads \"AFK Time to next Lv: @ }\"; no rule reads CustomLists.ShrineInfo",
                    "occurrence": 0,
                    "covers": 9
                }
            ]
        }),
        new TextMarkReadoutBase(40, <TextMarkReadoutModel>{
            "at": "AtomInfo[5]",
            "section": "AtomInfo",
            "column": 5,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the sentence calls Total bonus, which counts the reader's own wizard towers",
                    "source": "the sentence reads \"+2% damage for each wizard tower level above 50 in construction. Total bonus: }% wizard dmg\"",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(41, <TextMarkReadoutModel>{
            "at": "CoralReef[0]",
            "section": "CoralReef",
            "column": 0,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a second value on a row that already spends `{`, and nothing in the bundle says which of the row's columns it is",
                    "source": "no rule reads CustomLists.CoralReef[...][slots]; the row holds ten unnamed numbers and more than one could be a slot count",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(42, <TextMarkReadoutModel>{
            "at": "GuildBonuses[3]",
            "section": "GuildBonuses",
            "column": 3,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the guild bonus's running total, which reads the bonus's level out of the save",
                    "source": "no rule reads CustomLists.GuildBonuses; the row carries a decay curve at columns 5/7/6, and a curve needs a level",
                    "occurrence": 0,
                    "covers": 1
                },
                {
                    "mark": "]",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the guild size the bonus stops at, and nothing says which column it is -- the row holds both 200 and 50 and either reads as a guild",
                    "source": "no rule reads CustomLists.GuildBonuses; the row is [name, 194, 335, text, 200, 50, decay, 50, 0, 2, 10, 10]",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(43, <TextMarkReadoutModel>{
            "at": "MarketInfo[1]",
            "section": "MarketInfo",
            "column": 1,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the market upgrade's running total, which reads the level out of the save",
                    "source": "FarmingStuffs reads CustomLists.MarketInfo beside save.FarmUpg, as it does the exotic market",
                    "occurrence": 0,
                    "covers": 2
                },
                {
                    "mark": "~",
                    "verdict": MarkVerdictEnum.NotAMark,
                    "value": "the word *and*: the sentence reads Each OG doubles crop value ~ EXP",
                    "source": "CustomLists.MarketInfo[...] = \"Unlocks Overgrowth (OG). Each OG doubles crop value ~ EXP\" -- no number fits between two nouns",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(44, <TextMarkReadoutModel>{
            "at": "TraitDescriptions[0]",
            "section": "TraitDescriptions",
            "column": 0,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "~",
                    "verdict": MarkVerdictEnum.NotAMark,
                    "value": "the word *and*, as in `MarketInfo`: weapons drop instead of armor ~ jewelry",
                    "source": "CustomLists.TraitDescriptions holds \"Weapons_drop_instead_of_armor_~_jewelry_25%_more_often\" and its mirror; the percentage is written out beside it",
                    "occurrence": 0,
                    "covers": 2
                }
            ]
        }),
        new TextMarkReadoutBase(45, <TextMarkReadoutModel>{
            "at": "HolesBuildings[0]",
            "section": "HolesBuildings",
            "column": 0,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "~",
                    "verdict": MarkVerdictEnum.NotAMark,
                    "value": "part of the building's name",
                    "source": "the names are the game’s own words and hold no substitution; the descriptions are column 5",
                    "occurrence": 0,
                    "covers": 4
                }
            ]
        }),
        new TextMarkReadoutBase(46, <TextMarkReadoutModel>{
            "at": "HolesBuildings[5]",
            "section": "HolesBuildings",
            "column": 5,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the sentence calls Total bonus, which needs every Improvement Method level",
                    "source": "the sentence reads \"For every 25 LVs across all Improvement Methods upgrades at the Bell ... @ Total bonus: }x\"",
                    "occurrence": 0,
                    "covers": 1
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a count of the reader's own -- strings on their harp, opals invested",
                    "source": "the sentence reads \"I see you currently have $ different strings on your harp\"",
                    "occurrence": 0,
                    "covers": 2
                },
                {
                    "mark": "#",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a count of the reader's own",
                    "source": "the sentence reads \"You have mined # so far!\"",
                    "occurrence": 0,
                    "covers": 3
                }
            ]
        }),
        new TextMarkReadoutBase(47, <TextMarkReadoutModel>{
            "at": "LampWishes[4]",
            "section": "LampWishes",
            "column": 4,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the second of the wish's three bonuses, each of which needs the lamp's level",
                    "source": "Holes(\"LampWishCost\") is the only rule reading CustomLists.LampWishes; the sentence lists three bonuses marked `{`, `}` and `~`",
                    "occurrence": 0,
                    "covers": 3
                },
                {
                    "mark": "~",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the third of the same three bonuses",
                    "source": "the sentence reads \"+{% Cooking Speed @ +}% Shiny Mob LV Up & Breedability Rate @ +~% Lab EXP gain\"",
                    "occurrence": 0,
                    "covers": 3
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a second multiplier on the one wish that grants two",
                    "source": "the sentence reads \"a #x bonus to Well and Harp resource gain! Oh, and $x for Jar Rupie gain\"",
                    "occurrence": 0,
                    "covers": 1
                },
                {
                    "mark": "#",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the first of that wish’s two multipliers",
                    "source": "the sentence reads \"a #x bonus to Well and Harp resource gain! Oh, and $x for Jar Rupie gain\"",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(48, <TextMarkReadoutModel>{
            "at": "Owlz[5]",
            "section": "Owlz",
            "column": 5,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the owl upgrade's running total, which reads its level out of the save",
                    "source": "Summoning and Summoning2 read CustomLists.Owlz beside the save, the shape every upgrade table has",
                    "occurrence": 0,
                    "covers": 5
                },
                {
                    "mark": "]",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total, on the three rows that write it with a bracket instead",
                    "source": "the sentences read \"Bluefin fishing speed is ]x Faster\" and \"Shiny fishing speed is ]x faster\"",
                    "occurrence": 0,
                    "covers": 3
                },
                {
                    "mark": "~",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the same running total again, on the two rows that write it with a tilde",
                    "source": "the sentence reads \"All fish upgrades are ~% cheaper\"",
                    "occurrence": 0,
                    "covers": 2
                }
            ]
        }),
        new TextMarkReadoutBase(49, <TextMarkReadoutModel>{
            "at": "GodsInfo[1]",
            "section": "GodsInfo",
            "column": 1,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a level granted per day played, which is a clock reading",
                    "source": "the sentence reads \"Every day you play, you get +$ LV for these Alchemy Bubbles\"",
                    "occurrence": 0,
                    "covers": 1
                },
                {
                    "mark": "#",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "which bubbles the god links to, listed by the running game",
                    "source": "the sentence reads \"you get +$ LV for these Alchemy Bubbles: @ # @\"",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(50, <TextMarkReadoutModel>{
            "at": "GamingUpg[0]",
            "section": "GamingUpg",
            "column": 0,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a count of the achievements the reader has unlocked",
                    "source": "the sentence reads \"x1.03 per Achievement you have unlocked (}). Total bonus: x{\"",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(51, <TextMarkReadoutModel>{
            "at": "AlchemyDescription[9]",
            "section": "AlchemyDescription",
            "column": 9,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the bubble's second value, which needs the reader's own stat above a threshold",
                    "source": "CauldronStats reads CustomLists.AlchemyDescription beside the save; the sentences read \"Increases base damage by +$. This bonus increases based on how much Max HP you have above 250\"",
                    "occurrence": 0,
                    "covers": 8
                }
            ]
        }),
        new TextMarkReadoutBase(52, <TextMarkReadoutModel>{
            "at": "TalentDescriptions[0]",
            "section": "TalentDescriptions",
            "column": 0,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Presentation,
                    "value": "the talent's second growth table, which the wiki writes as (Table 2)",
                    "source": "a talent carries two curves -- CustomLists.TalentDescriptions[t][1] holds both, and Template:TalentStore publishes them as Form1/X1/X2 and Form2/Y1/Y2 -- and Module:Talent already writes `{` as (Table 1) and `}` as (Table 2)",
                    "occurrence": 0,
                    "covers": 176
                }
            ]
        }),
        new TextMarkReadoutBase(53, <TextMarkReadoutModel>{
            "at": "StarQuests[7]",
            "section": "StarQuests",
            "column": 7,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Presentation,
                    "value": "the target of Progress:{/}, which is the row's own column 5",
                    "source": "no rule reads CustomLists.StarQuests. Column 5 is the count the sentence asks for: it agrees on all 44 rows whose sentence names one -- \"on four players\" with 4, \"on 3 players\" with 3 -- and disagrees on none. The `{` beside it is progress the reader has made, which no page holds.",
                    "occurrence": 0,
                    "covers": 49
                }
            ]
        }),
        new TextMarkReadoutBase(54, <TextMarkReadoutModel>{
            "at": "TaskShopDesc[0]",
            "section": "TaskShopDesc",
            "column": 0,
            "row": "",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Presentation,
                    "value": "a name, not a number: the next entry of the row's own `|`-separated list at column 9",
                    "source": "CustomLists.TaskShopDesc[0][0] is \"Inventory_Bag_}_is_applied_to_everyone,\" with column 9 \"B|C|E|F|H|...\" and [0][5] is \"Unlocks_recipe_to_craft_Amarok_}.\" with column 9 \"Shoes|Pants|Torso|Helmet|Pendant|SoldOut\" -- the mark steps through that list as the shop level rises",
                    "occurrence": 0,
                    "covers": 8
                }
            ]
        }),
        new TextMarkReadoutBase(55, <TextMarkReadoutModel>{
            "at": "NinjaInfo[31]",
            "section": "NinjaInfo",
            "column": 0,
            "row": "31",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule in the rendered logic reads CustomLists.NinjaInfo[31], and overrides/names/section_indexes/NinjaInfo.toml does not name it. Ten short bonus labels -- +{%_DMG, }x_Gaming_Evo -- with nothing saying whose",
                    "occurrence": 0,
                    "covers": 2
                }
            ]
        }),
        new TextMarkReadoutBase(56, <TextMarkReadoutModel>{
            "at": "NinjaInfo[38]",
            "section": "NinjaInfo",
            "column": 0,
            "row": "38",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the game shows while you play, which reads a level or a count out of the save. The row is the sentence and there is no column beside it holding the number",
                    "source": "Summoning(\"VotingBonusz\", t) = CustomLists.NinjaInfo[38][round(1 + 3 * t)] * Summoning(\"VotingBonuszMulti\", 0, 0), gated on save.PixelHelperActor[25].ActorEvents_670._GenINFO[36] -- so which bonus applies and how much it is multiplied by are both the save's",
                    "occurrence": 0,
                    "covers": 14
                }
            ]
        }),
        new TextMarkReadoutBase(57, <TextMarkReadoutModel>{
            "at": "NinjaInfo[41]",
            "section": "NinjaInfo",
            "column": 0,
            "row": "41",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the game shows while you play, which reads a level or a count out of the save. The row is the sentence and there is no column beside it holding the number",
                    "source": "Summoning(\"MeritocBonusz\", t) = CustomLists.NinjaInfo[41 = MeritocBonusz][round(1 + 3 * t)] * Summoning(\"MeritocBonuszMulti\", 0, 0), gated on t == save.OptionsListAccount[453]",
                    "occurrence": 0,
                    "covers": 27
                }
            ]
        }),
        new TextMarkReadoutBase(58, <TextMarkReadoutModel>{
            "at": "Research[4]",
            "section": "Research",
            "column": 0,
            "row": "4",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Research[4] and section_indexes does not name it. Ten sentences, eight of them Multiplies_highlighted_bonuses_by_}x",
                    "occurrence": 0,
                    "covers": 8
                }
            ]
        }),
        new TextMarkReadoutBase(59, <TextMarkReadoutModel>{
            "at": "Research[19]",
            "section": "Research",
            "column": 0,
            "row": "19",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Research[19] and section_indexes does not name it. 32 sentences, of which nine read Nothing..._yet...",
                    "occurrence": 0,
                    "covers": 8
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "the same purpose, whose $ runs are written Current_Research_Rate:$ and you're_getting_$x_Damage -- a running total of a table nobody has identified",
                    "occurrence": 0,
                    "covers": 3
                }
            ]
        }),
        new TextMarkReadoutBase(60, <TextMarkReadoutModel>{
            "at": "Research[24]",
            "section": "Research",
            "column": 0,
            "row": "24",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Research[24] and section_indexes does not name it. Twelve sentences, the last five of which are jokes -- Infinite_Gems, 200%_Character_Size",
                    "occurrence": 0,
                    "covers": 5
                }
            ]
        }),
        new TextMarkReadoutBase(61, <TextMarkReadoutModel>{
            "at": "Research[34]",
            "section": "Research",
            "column": 0,
            "row": "34",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the game shows while you play, which reads a level or a count out of the save. The row is the sentence and there is no column beside it holding the number",
                    "source": "Research[34] is named KnowledgeBonusTOT in section_indexes, from the rule that reads it. TOT is the running total itself, and }x_higher_Fuel_Capacity is that total written as a multiplier",
                    "occurrence": 0,
                    "covers": 3
                },
                {
                    "mark": "^",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a count of the reader's own, which no page holds",
                    "source": "+^%_chance_for_+1_Tier_for_cooked_sushi. ^ is always a tally of the reader's own, which core/bonuses/marks.py records for every section at once",
                    "occurrence": 0,
                    "covers": 4
                }
            ]
        }),
        new TextMarkReadoutBase(62, <TextMarkReadoutModel>{
            "at": "Research[36]",
            "section": "Research",
            "column": 0,
            "row": "36",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the game shows while you play, which reads a level or a count out of the save. The row is the sentence and there is no column beside it holding the number",
                    "source": "Research[36] is named SushiUnlockBonus by its own contents; no rule reads it, and every sentence -- }x_multiplier_to_Research_EXP_gain -- is a total the running game computes",
                    "occurrence": 0,
                    "covers": 27
                }
            ]
        }),
        new TextMarkReadoutBase(63, <TextMarkReadoutModel>{
            "at": "Research[40]",
            "section": "Research",
            "column": 0,
            "row": "40",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Research[40] and section_indexes does not name it. Eight entries: four sentences, then the numbers 4, 5, 6 and 7",
                    "occurrence": 0,
                    "covers": 4
                }
            ]
        }),
        new TextMarkReadoutBase(64, <TextMarkReadoutModel>{
            "at": "Spelunky[2]",
            "section": "Spelunky",
            "column": 0,
            "row": "2",
            "named": "",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the game shows while you play, which reads a level or a count out of the save. The row is the sentence and there is no column beside it holding the number",
                    "source": "no rule reads CustomLists.Spelunky[2]; its thirteen entries are the run's own heads-up display -- $%_Stamina_Returned, $_Booms_Left -- every one a value the running game is holding",
                    "occurrence": 0,
                    "covers": 8
                }
            ]
        }),
        new TextMarkReadoutBase(65, <TextMarkReadoutModel>{
            "at": "Spelunky[18]",
            "section": "Spelunky",
            "column": 0,
            "row": "18",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the game shows while you play, which reads a level or a count out of the save. The row is the sentence and there is no column beside it holding the number",
                    "source": "Spelunky[18] is named BigFishCost in section_indexes, from the rule that reads it; }x_Class_EXP_Gain is a total that rises with the upgrade's level",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(66, <TextMarkReadoutModel>{
            "at": "Spelunky[20]",
            "section": "Spelunky",
            "column": 0,
            "row": "20",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "the running total the game shows while you play, which reads a level or a count out of the save. The row is the sentence and there is no column beside it holding the number",
                    "source": "Spelunky[20] is named LoreEpiBon in section_indexes, from the rule that reads it; }x_Bones, }x_Dust and the rest are that bonus's running total",
                    "occurrence": 0,
                    "covers": 7
                }
            ]
        }),
        new TextMarkReadoutBase(67, <TextMarkReadoutModel>{
            "at": "Spelunky[23]",
            "section": "Spelunky",
            "column": 0,
            "row": "23",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Spelunky[23] and section_indexes does not name it. Nine sentences, three of which read +{%_who_knows",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(68, <TextMarkReadoutModel>{
            "at": "Spelunky[25]",
            "section": "Spelunky",
            "column": 0,
            "row": "25",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Spelunky[25] and section_indexes does not name it. Six divinity sentences",
                    "occurrence": 0,
                    "covers": 1
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "the same purpose: Total_Bonus:$x_Class_EXP and Your_Divinity_LV_of_$ are running totals of a table nobody has identified",
                    "occurrence": 0,
                    "covers": 3
                },
                {
                    "mark": "^",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "a count of the reader's own, which no page holds",
                    "source": "the same purpose; ^ is always a tally of the reader's own",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(69, <TextMarkReadoutModel>{
            "at": "Spelunky[27]",
            "section": "Spelunky",
            "column": 0,
            "row": "27",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Spelunky[27] and section_indexes does not name it. Nine pearl and clam sentences",
                    "occurrence": 0,
                    "covers": 4
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "the same purpose: Pearls_you_find_are_worth_$_instead_of_just_1 is a running total of a table nobody has identified",
                    "occurrence": 0,
                    "covers": 5
                }
            ]
        }),
        new TextMarkReadoutBase(70, <TextMarkReadoutModel>{
            "at": "Spelunky[30]",
            "section": "Spelunky",
            "column": 0,
            "row": "30",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Spelunky[30] and section_indexes does not name it. Nine reward sentences, eight of them written with plain numbers",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(71, <TextMarkReadoutModel>{
            "at": "Spelunky[35]",
            "section": "Spelunky",
            "column": 0,
            "row": "35",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Spelunky[35] and section_indexes does not name it. Six entries, the first of which is the placeholder }x____",
                    "occurrence": 0,
                    "covers": 2
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "the same purpose: -$%_Costs is a running total of a table nobody has identified",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        }),
        new TextMarkReadoutBase(72, <TextMarkReadoutModel>{
            "at": "Spelunky[38]",
            "section": "Spelunky",
            "column": 0,
            "row": "38",
            "named": "",
            "readings": [
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Spelunky[38] and section_indexes does not name it. Twelve Bubba sentences, ten of them written with plain numbers",
                    "occurrence": 0,
                    "covers": 2
                }
            ]
        }),
        new TextMarkReadoutBase(73, <TextMarkReadoutModel>{
            "at": "Spelunky[40]",
            "section": "Spelunky",
            "column": 0,
            "row": "40",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "no rule reads CustomLists.Spelunky[40] and section_indexes does not name it. Six sentences, each carrying a triggered effect after the break",
                    "occurrence": 0,
                    "covers": 2
                }
            ]
        }),
        new TextMarkReadoutBase(74, <TextMarkReadoutModel>{
            "at": "EmperorBon[0]",
            "section": "EmperorBon",
            "column": 0,
            "row": "0",
            "named": "",
            "readings": [
                {
                    "mark": "}",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "reports/unknown-indexes.md records EmperorBon[0] as read by nothing that carries a name, and section_indexes does not name it. Twelve sentences, one per world's own currency",
                    "occurrence": 0,
                    "covers": 6
                },
                {
                    "mark": "$",
                    "verdict": MarkVerdictEnum.Unsayable,
                    "value": "what this list of sentences is has not been identified, so a reading on it would be a reading about a table nobody can check",
                    "source": "the same purpose: $%_cheaper_Farming_Upgrades is a running total of a table nobody has identified",
                    "occurrence": 0,
                    "covers": 1
                }
            ]
        })    
]
}

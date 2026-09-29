import { GameText } from '../model/gameText';
import { SummoningBattleModel } from '../model/summoningBattleModel';

export class SummoningBattleBase { constructor(public index: number, public data: SummoningBattleModel) { } }



export const initSummoningBattleRepo = () => {
    return [    
        new SummoningBattleBase(0, <SummoningBattleModel>{
            "index": 0,
            "enemyId": "mushG",
            "pictureXOffset": 26,
            "pictureYOffset": 41,
            "name": new GameText("Jonesy_and_his_Lil_Mushies"),
            "winBonus": 1,
            "winBonusValue": 15,
            "difficulty": 4
        }),
        new SummoningBattleBase(1, <SummoningBattleModel>{
            "index": 1,
            "enemyId": "frogG",
            "pictureXOffset": 27,
            "pictureYOffset": 18,
            "name": new GameText("Lex_and_her_Hoppy_Frogs"),
            "winBonus": 2,
            "winBonusValue": 30,
            "difficulty": 6
        }),
        new SummoningBattleBase(2, <SummoningBattleModel>{
            "index": 4,
            "enemyId": "poopSmall",
            "pictureXOffset": 26,
            "pictureYOffset": 19,
            "name": new GameText("TP_Pete_Jr_and_his_Battle_Poops"),
            "winBonus": 6,
            "winBonusValue": 15,
            "difficulty": 25
        }),
        new SummoningBattleBase(3, <SummoningBattleModel>{
            "index": 8,
            "enemyId": "branch",
            "pictureXOffset": 32,
            "pictureYOffset": 31,
            "name": new GameText("Kyle_and_his_Branch_Brigade"),
            "winBonus": 3,
            "winBonusValue": 4,
            "difficulty": 31
        }),
        new SummoningBattleBase(4, <SummoningBattleModel>{
            "index": 9,
            "enemyId": "beanG",
            "pictureXOffset": 47,
            "pictureYOffset": 32,
            "name": new GameText("Bongo_and_his_Lazy_Beans"),
            "winBonus": 1,
            "winBonusValue": 16,
            "difficulty": 8
        }),
        new SummoningBattleBase(5, <SummoningBattleModel>{
            "index": 10,
            "enemyId": "ratB",
            "pictureXOffset": 31,
            "pictureYOffset": 19,
            "name": new GameText("Michael_and_his_Rodents"),
            "winBonus": 4,
            "winBonusValue": 15,
            "difficulty": 28
        }),
        new SummoningBattleBase(6, <SummoningBattleModel>{
            "index": 11,
            "enemyId": "slimeG",
            "pictureXOffset": 23,
            "pictureYOffset": 15,
            "name": new GameText("Sam_and_his_Goopy_Slimes"),
            "winBonus": 5,
            "winBonusValue": 0.3,
            "difficulty": 10
        }),
        new SummoningBattleBase(7, <SummoningBattleModel>{
            "index": 12,
            "enemyId": "mushR",
            "pictureXOffset": 20,
            "pictureYOffset": 38,
            "name": new GameText("Walter_and_his_Lil_Shrooms"),
            "winBonus": 7,
            "winBonusValue": 10,
            "difficulty": 5
        }),
        new SummoningBattleBase(8, <SummoningBattleModel>{
            "index": 13,
            "enemyId": "acorn",
            "pictureXOffset": 42,
            "pictureYOffset": 25,
            "name": new GameText("Aaron_and_his_Aacorn_Gang"),
            "winBonus": 6,
            "winBonusValue": 20,
            "difficulty": 39
        }),
        new SummoningBattleBase(9, <SummoningBattleModel>{
            "index": 14,
            "enemyId": "snakeG",
            "pictureXOffset": 33,
            "pictureYOffset": 24,
            "name": new GameText("Mika_and_his_Itty_Bitty_Baby_Boas"),
            "winBonus": 2,
            "winBonusValue": 35,
            "difficulty": 12
        }),
        new SummoningBattleBase(10, <SummoningBattleModel>{
            "index": 15,
            "enemyId": "carrotO",
            "pictureXOffset": 42,
            "pictureYOffset": 22,
            "name": new GameText("Guy_Montag_and_his_Walking_Veggies"),
            "winBonus": 3,
            "winBonusValue": 5,
            "difficulty": 15
        }),
        new SummoningBattleBase(11, <SummoningBattleModel>{
            "index": 16,
            "enemyId": "goblinG",
            "pictureXOffset": 38,
            "pictureYOffset": 34,
            "name": new GameText("Gork_and_his_Ugly_Glublins"),
            "winBonus": 4,
            "winBonusValue": 20,
            "difficulty": 17
        }),
        new SummoningBattleBase(12, <SummoningBattleModel>{
            "index": 17,
            "enemyId": "plank",
            "pictureXOffset": 44,
            "pictureYOffset": 21,
            "name": new GameText("Ed_and_his_Stolen_Planks"),
            "winBonus": 8,
            "winBonusValue": 10,
            "difficulty": 19
        }),
        new SummoningBattleBase(13, <SummoningBattleModel>{
            "index": 18,
            "enemyId": "frogBIG",
            "pictureXOffset": 56,
            "pictureYOffset": 33,
            "name": new GameText("Gigachad_and_his_Awesome_Gigafrogs"),
            "winBonus": 5,
            "winBonusValue": 0.3,
            "difficulty": 21
        }),
        new SummoningBattleBase(14, <SummoningBattleModel>{
            "index": 19,
            "enemyId": "mushW",
            "pictureXOffset": 26,
            "pictureYOffset": 37,
            "name": new GameText("Kip_and_his_Lil_Fungi"),
            "winBonus": 1,
            "winBonusValue": 19,
            "difficulty": 50
        }),
        new SummoningBattleBase(15, <SummoningBattleModel>{
            "index": 20,
            "enemyId": "poopD",
            "pictureXOffset": 27,
            "pictureYOffset": 21,
            "name": new GameText("Bob_and_his_Boops_of_Death"),
            "winBonus": 6,
            "winBonusValue": 25,
            "difficulty": undefined
        }),
        new SummoningBattleBase(16, <SummoningBattleModel>{
            "index": 21,
            "enemyId": "jarSand",
            "pictureXOffset": 31,
            "pictureYOffset": 20,
            "name": new GameText("Karen_and_her_Pots"),
            "winBonus": 9,
            "winBonusValue": 5,
            "difficulty": 9
        }),
        new SummoningBattleBase(17, <SummoningBattleModel>{
            "index": 22,
            "enemyId": "mimicA",
            "pictureXOffset": 33,
            "pictureYOffset": 30,
            "name": new GameText("Jimmy_and_his_Enthusiastic_Mimics"),
            "winBonus": 7,
            "winBonusValue": 15,
            "difficulty": 11
        }),
        new SummoningBattleBase(18, <SummoningBattleModel>{
            "index": 23,
            "enemyId": "crabcake",
            "pictureXOffset": 35,
            "pictureYOffset": 43,
            "name": new GameText("Eugene_and_his_Frosted_Crabs"),
            "winBonus": 10,
            "winBonusValue": 2,
            "difficulty": 14
        }),
        new SummoningBattleBase(19, <SummoningBattleModel>{
            "index": 24,
            "enemyId": "coconut",
            "pictureXOffset": 49,
            "pictureYOffset": 25,
            "name": new GameText("Nobby_and_his_Gang_of_Nuts"),
            "winBonus": 2,
            "winBonusValue": 40,
            "difficulty": 16
        }),
        new SummoningBattleBase(20, <SummoningBattleModel>{
            "index": 25,
            "enemyId": "sandcastle",
            "pictureXOffset": 32,
            "pictureYOffset": 17,
            "name": new GameText("Tiny_Tim_and_his_Cool_Castles"),
            "winBonus": 8,
            "winBonusValue": 15,
            "difficulty": 18
        }),
        new SummoningBattleBase(21, <SummoningBattleModel>{
            "index": 26,
            "enemyId": "pincermin",
            "pictureXOffset": 39,
            "pictureYOffset": 54,
            "name": new GameText("Tira_and_her_Shrewd_Pincermen"),
            "winBonus": 7,
            "winBonusValue": 25,
            "difficulty": 22
        }),
        new SummoningBattleBase(22, <SummoningBattleModel>{
            "index": 27,
            "enemyId": "potato",
            "pictureXOffset": 57,
            "pictureYOffset": 58,
            "name": new GameText("Misha_and_her_Super_Spuds"),
            "winBonus": 3,
            "winBonusValue": 6,
            "difficulty": 26
        }),
        new SummoningBattleBase(23, <SummoningBattleModel>{
            "index": 28,
            "enemyId": "steak",
            "pictureXOffset": 55,
            "pictureYOffset": 37,
            "name": new GameText("Wlad_and_his_Rootin'_Tootin'_Tysons"),
            "winBonus": 5,
            "winBonusValue": 0.3,
            "difficulty": 30
        }),
        new SummoningBattleBase(24, <SummoningBattleModel>{
            "index": 29,
            "enemyId": "moonman",
            "pictureXOffset": 27,
            "pictureYOffset": 29,
            "name": new GameText("Mac_and_his_Many_Moonmoons"),
            "winBonus": 11,
            "winBonusValue": 10,
            "difficulty": 34
        }),
        new SummoningBattleBase(25, <SummoningBattleModel>{
            "index": 30,
            "enemyId": "sandgiant",
            "pictureXOffset": 50,
            "pictureYOffset": 21,
            "name": new GameText("Sir_Reginald_and_his_Gentlemen_Giants"),
            "winBonus": 4,
            "winBonusValue": 20,
            "difficulty": 45
        }),
        new SummoningBattleBase(26, <SummoningBattleModel>{
            "index": 31,
            "enemyId": "snailZ",
            "pictureXOffset": 42,
            "pictureYOffset": 26,
            "name": new GameText("Shelby_and_her_Shelled_Snelbies"),
            "winBonus": 1,
            "winBonusValue": 25,
            "difficulty": 60
        }),
        new SummoningBattleBase(27, <SummoningBattleModel>{
            "index": 32,
            "enemyId": "sheep",
            "pictureXOffset": 32,
            "pictureYOffset": 31,
            "name": new GameText("Paulie_and_his_Sheepie_Herd"),
            "winBonus": 12,
            "winBonusValue": 1,
            "difficulty": 20
        }),
        new SummoningBattleBase(28, <SummoningBattleModel>{
            "index": 33,
            "enemyId": "flake",
            "pictureXOffset": 35,
            "pictureYOffset": 28,
            "name": new GameText("Dirk_and_his_Celsius_Flakes"),
            "winBonus": 9,
            "winBonusValue": 10,
            "difficulty": 23
        }),
        new SummoningBattleBase(29, <SummoningBattleModel>{
            "index": 34,
            "enemyId": "stache",
            "pictureXOffset": 30,
            "pictureYOffset": 19,
            "name": new GameText("Mr_Harrison_and_his_Mighty_Staches"),
            "winBonus": 6,
            "winBonusValue": 30,
            "difficulty": 27
        }),
        new SummoningBattleBase(30, <SummoningBattleModel>{
            "index": 35,
            "enemyId": "bloque",
            "pictureXOffset": 40,
            "pictureYOffset": 27,
            "name": new GameText("Gibby_and_his_Bloque_Offensive"),
            "winBonus": 1,
            "winBonusValue": 30,
            "difficulty": 29
        }),
        new SummoningBattleBase(31, <SummoningBattleModel>{
            "index": 36,
            "enemyId": "mamoth",
            "pictureXOffset": 37,
            "pictureYOffset": 22,
            "name": new GameText("Esther_and_her_Trampler_Mamooths"),
            "winBonus": 8,
            "winBonusValue": 15,
            "difficulty": 32
        }),
        new SummoningBattleBase(32, <SummoningBattleModel>{
            "index": 37,
            "enemyId": "snowball",
            "pictureXOffset": 33,
            "pictureYOffset": 26,
            "name": new GameText("Frosty_and_his_Relatives"),
            "winBonus": 13,
            "winBonusValue": 10,
            "difficulty": 35
        }),
        new SummoningBattleBase(33, <SummoningBattleModel>{
            "index": 38,
            "enemyId": "penguin",
            "pictureXOffset": 52,
            "pictureYOffset": 24,
            "name": new GameText("The_Accountant_and_his_Trusty_Penguins"),
            "winBonus": 2,
            "winBonusValue": 50,
            "difficulty": 38
        }),
        new SummoningBattleBase(34, <SummoningBattleModel>{
            "index": 39,
            "enemyId": "thermostat",
            "pictureXOffset": 43,
            "pictureYOffset": 39,
            "name": new GameText("Fermi_and_his_Thermies"),
            "winBonus": 4,
            "winBonusValue": 20,
            "difficulty": 41
        }),
        new SummoningBattleBase(35, <SummoningBattleModel>{
            "index": 40,
            "enemyId": "glass",
            "pictureXOffset": 35,
            "pictureYOffset": 27,
            "name": new GameText("Kristen_and_her_Chill_Quenchies"),
            "winBonus": 10,
            "winBonusValue": 3,
            "difficulty": 46
        }),
        new SummoningBattleBase(36, <SummoningBattleModel>{
            "index": 41,
            "enemyId": "snakeB",
            "pictureXOffset": 31,
            "pictureYOffset": 18,
            "name": new GameText("Rob_and_his_Ice_Cold_Killer_Snakes"),
            "winBonus": 14,
            "winBonusValue": 30,
            "difficulty": 49
        }),
        new SummoningBattleBase(37, <SummoningBattleModel>{
            "index": 42,
            "enemyId": "speaker",
            "pictureXOffset": 30,
            "pictureYOffset": 38,
            "name": new GameText("Lil_Plump_and_his_Dope_Bops"),
            "winBonus": 15,
            "winBonusValue": 10,
            "difficulty": 51
        }),
        new SummoningBattleBase(38, <SummoningBattleModel>{
            "index": 43,
            "enemyId": "eye",
            "pictureXOffset": 39,
            "pictureYOffset": 23,
            "name": new GameText("Nadia_and_her_All_Seeing_Eyes"),
            "winBonus": 7,
            "winBonusValue": 30,
            "difficulty": 54
        }),
        new SummoningBattleBase(39, <SummoningBattleModel>{
            "index": 44,
            "enemyId": "ram",
            "pictureXOffset": 37,
            "pictureYOffset": 42,
            "name": new GameText("Shepherd_and_his_Flock_of_Rams"),
            "winBonus": 5,
            "winBonusValue": 0.3,
            "difficulty": 65
        }),
        new SummoningBattleBase(40, <SummoningBattleModel>{
            "index": 45,
            "enemyId": "skele2",
            "pictureXOffset": 33,
            "pictureYOffset": 31,
            "name": new GameText("Brody_and_his_Infamous_Bloodbones"),
            "winBonus": 11,
            "winBonusValue": 15,
            "difficulty": 74
        }),
        new SummoningBattleBase(41, <SummoningBattleModel>{
            "index": 46,
            "enemyId": "mushP",
            "pictureXOffset": 33,
            "pictureYOffset": 32,
            "name": new GameText("ProXD_and_his_Mushrooms_of_Mischief"),
            "winBonus": 16,
            "winBonusValue": 50,
            "difficulty": 33
        }),
        new SummoningBattleBase(42, <SummoningBattleModel>{
            "index": 47,
            "enemyId": "w4a2",
            "pictureXOffset": 31,
            "pictureYOffset": 36,
            "name": new GameText("Tallie_and_her_Rambunctious_TVs"),
            "winBonus": 9,
            "winBonusValue": 15,
            "difficulty": 36
        }),
        new SummoningBattleBase(43, <SummoningBattleModel>{
            "index": 48,
            "enemyId": "w4a3",
            "pictureXOffset": 37,
            "pictureYOffset": 37,
            "name": new GameText("Homer_and_his_Epic_Donuts"),
            "winBonus": 1,
            "winBonusValue": 35,
            "difficulty": 37
        }),
        new SummoningBattleBase(44, <SummoningBattleModel>{
            "index": 49,
            "enemyId": "demonP",
            "pictureXOffset": 53,
            "pictureYOffset": 34,
            "name": new GameText("Nostalgo_and_his_Genies_of_Olde"),
            "winBonus": 3,
            "winBonusValue": 6,
            "difficulty": 42
        }),
        new SummoningBattleBase(45, <SummoningBattleModel>{
            "index": 50,
            "enemyId": "w4b2",
            "pictureXOffset": 28,
            "pictureYOffset": 29,
            "name": new GameText("Dalia_and_her_Hyperactive_Drinks"),
            "winBonus": 12,
            "winBonusValue": 2,
            "difficulty": 43
        }),
        new SummoningBattleBase(46, <SummoningBattleModel>{
            "index": 51,
            "enemyId": "w4b1",
            "pictureXOffset": 19,
            "pictureYOffset": 23,
            "name": new GameText("Werm_and_his_Worms"),
            "winBonus": 6,
            "winBonusValue": 35,
            "difficulty": 47
        }),
        new SummoningBattleBase(47, <SummoningBattleModel>{
            "index": 52,
            "enemyId": "w4b3",
            "pictureXOffset": 36,
            "pictureYOffset": 36,
            "name": new GameText("JelloL0ver87_and_his_Beloved_Gel_Cubes"),
            "winBonus": 8,
            "winBonusValue": 20,
            "difficulty": 52
        }),
        new SummoningBattleBase(48, <SummoningBattleModel>{
            "index": 53,
            "enemyId": "w4b4",
            "pictureXOffset": 46,
            "pictureYOffset": 32,
            "name": new GameText("Megacorp_Representative_and_his_Product"),
            "winBonus": 13,
            "winBonusValue": 15,
            "difficulty": 56
        }),
        new SummoningBattleBase(49, <SummoningBattleModel>{
            "index": 54,
            "enemyId": "w4b5",
            "pictureXOffset": 37,
            "pictureYOffset": 33,
            "name": new GameText("Werm's_Stepsister_and_her_Worms"),
            "winBonus": 1,
            "winBonusValue": 50,
            "difficulty": 61
        }),
        new SummoningBattleBase(50, <SummoningBattleModel>{
            "index": 55,
            "enemyId": "w4c1",
            "pictureXOffset": 26,
            "pictureYOffset": 26,
            "name": new GameText("DQ_and_their_abandoned_Clammies"),
            "winBonus": 2,
            "winBonusValue": 75,
            "difficulty": 62
        }),
        new SummoningBattleBase(51, <SummoningBattleModel>{
            "index": 56,
            "enemyId": "w4c2",
            "pictureXOffset": 19,
            "pictureYOffset": 24,
            "name": new GameText("Dee_and_her_'dars"),
            "winBonus": 4,
            "winBonusValue": 25,
            "difficulty": 66
        }),
        new SummoningBattleBase(52, <SummoningBattleModel>{
            "index": 57,
            "enemyId": "w4c3",
            "pictureXOffset": 33,
            "pictureYOffset": 30,
            "name": new GameText("Gordon_and_his_Eloquent_Flombeiges"),
            "winBonus": 10,
            "winBonusValue": 5,
            "difficulty": 70
        }),
        new SummoningBattleBase(53, <SummoningBattleModel>{
            "index": 58,
            "enemyId": "w4c4",
            "pictureXOffset": 66,
            "pictureYOffset": 39,
            "name": new GameText("Giuseppe_and_his_Power_Tools"),
            "winBonus": 14,
            "winBonusValue": 60,
            "difficulty": 78
        }),
        new SummoningBattleBase(54, <SummoningBattleModel>{
            "index": 59,
            "enemyId": "w5a1",
            "pictureXOffset": 24,
            "pictureYOffset": 20,
            "name": new GameText("Jawz_and_his_Hot_Smokin_Suggmas"),
            "winBonus": 17,
            "winBonusValue": 30,
            "difficulty": 44
        }),
        new SummoningBattleBase(55, <SummoningBattleModel>{
            "index": 60,
            "enemyId": "w5a2",
            "pictureXOffset": 20,
            "pictureYOffset": 28,
            "name": new GameText("Macdonald_and_his_Homemade_Maccies"),
            "winBonus": 15,
            "winBonusValue": 10,
            "difficulty": 48
        }),
        new SummoningBattleBase(56, <SummoningBattleModel>{
            "index": 61,
            "enemyId": "w5a3",
            "pictureXOffset": 43,
            "pictureYOffset": 36,
            "name": new GameText("Brandon_and_his_Iconic_Brightsides"),
            "winBonus": 1,
            "winBonusValue": 40,
            "difficulty": 53
        }),
        new SummoningBattleBase(57, <SummoningBattleModel>{
            "index": 62,
            "enemyId": "w5a4",
            "pictureXOffset": 30,
            "pictureYOffset": 27,
            "name": new GameText("Lola_and_her_Crazy_Crackers"),
            "winBonus": 5,
            "winBonusValue": 0.3,
            "difficulty": 55
        }),
        new SummoningBattleBase(58, <SummoningBattleModel>{
            "index": 63,
            "enemyId": "w5a5",
            "pictureXOffset": 32,
            "pictureYOffset": 32,
            "name": new GameText("Mr_M_and_his_Holey_Moleys"),
            "winBonus": 11,
            "winBonusValue": 25,
            "difficulty": 57
        }),
        new SummoningBattleBase(59, <SummoningBattleModel>{
            "index": 64,
            "enemyId": "w5b1",
            "pictureXOffset": 20,
            "pictureYOffset": 27,
            "name": new GameText("The_Don's_Molto_Bene_Moltis"),
            "winBonus": 16,
            "winBonusValue": 90,
            "difficulty": 59
        }),
        new SummoningBattleBase(60, <SummoningBattleModel>{
            "index": 65,
            "enemyId": "w5b2",
            "pictureXOffset": 22,
            "pictureYOffset": 27,
            "name": new GameText("Smoggy_Shaman_and_their_Scary_Bones"),
            "winBonus": 7,
            "winBonusValue": 30,
            "difficulty": 63
        }),
        new SummoningBattleBase(61, <SummoningBattleModel>{
            "index": 66,
            "enemyId": "w5b3",
            "pictureXOffset": 23,
            "pictureYOffset": 24,
            "name": new GameText("Thomas_and_his_Halftime_Breakforce"),
            "winBonus": 18,
            "winBonusValue": 25,
            "difficulty": 69
        }),
        new SummoningBattleBase(62, <SummoningBattleModel>{
            "index": 67,
            "enemyId": "w5b4",
            "pictureXOffset": 28,
            "pictureYOffset": 30,
            "name": new GameText("Larry_and_his_Lava_Lamps"),
            "winBonus": 9,
            "winBonusValue": 25,
            "difficulty": 71
        }),
        new SummoningBattleBase(63, <SummoningBattleModel>{
            "index": 68,
            "enemyId": "w5b5",
            "pictureXOffset": 31,
            "pictureYOffset": 31,
            "name": new GameText("OwO_and_their_Spirit_Army"),
            "winBonus": 3,
            "winBonusValue": 7,
            "difficulty": 75
        }),
        new SummoningBattleBase(64, <SummoningBattleModel>{
            "index": 69,
            "enemyId": "w5b6",
            "pictureXOffset": 34,
            "pictureYOffset": 37,
            "name": new GameText("Briggs_and_his_Mole_Workforce"),
            "winBonus": 6,
            "winBonusValue": 25,
            "difficulty": 79
        }),
        new SummoningBattleBase(65, <SummoningBattleModel>{
            "index": 70,
            "enemyId": "w5c1",
            "pictureXOffset": 21,
            "pictureYOffset": 22,
            "name": new GameText("Krepe_and_his_Crawlies"),
            "winBonus": 4,
            "winBonusValue": 15,
            "difficulty": 82
        }),
        new SummoningBattleBase(66, <SummoningBattleModel>{
            "index": 71,
            "enemyId": "w5c2",
            "pictureXOffset": 34,
            "pictureYOffset": 25,
            "name": new GameText("Grinder23_and_his_Favorite_Mobs"),
            "winBonus": 10,
            "winBonusValue": 10,
            "difficulty": 84
        }),
        new SummoningBattleBase(67, <SummoningBattleModel>{
            "index": 72,
            "enemyId": "w6a1",
            "pictureXOffset": 22,
            "pictureYOffset": 25,
            "name": new GameText("Spiffy_Jr_and_their_Whelming_Liquids"),
            "winBonus": 19,
            "winBonusValue": 3,
            "difficulty": 58
        }),
        new SummoningBattleBase(68, <SummoningBattleModel>{
            "index": 73,
            "enemyId": "w6a2",
            "pictureXOffset": 27,
            "pictureYOffset": 34,
            "name": new GameText("iFarm_and_their_0cal_Units"),
            "winBonus": 2,
            "winBonusValue": 50,
            "difficulty": 64
        }),
        new SummoningBattleBase(69, <SummoningBattleModel>{
            "index": 74,
            "enemyId": "w6a3",
            "pictureXOffset": 35,
            "pictureYOffset": 39,
            "name": new GameText("Spiffy_Sr_and_his_Bigtime_Liquids"),
            "winBonus": 8,
            "winBonusValue": 20,
            "difficulty": 67
        }),
        new SummoningBattleBase(70, <SummoningBattleModel>{
            "index": 75,
            "enemyId": "w6a4",
            "pictureXOffset": 33,
            "pictureYOffset": 27,
            "name": new GameText("Bart_and_his_Trollsquad"),
            "winBonus": 12,
            "winBonusValue": 2,
            "difficulty": 68
        }),
        new SummoningBattleBase(71, <SummoningBattleModel>{
            "index": 76,
            "enemyId": "w6a5",
            "pictureXOffset": 36,
            "pictureYOffset": 35,
            "name": new GameText("Grunkle_and_their_Rooted_Whimsy"),
            "winBonus": 14,
            "winBonusValue": 80,
            "difficulty": 72
        }),
        new SummoningBattleBase(72, <SummoningBattleModel>{
            "index": 77,
            "enemyId": "w6b1",
            "pictureXOffset": 46,
            "pictureYOffset": 36,
            "name": new GameText("Barb_and_her_Overworked_Blobs"),
            "winBonus": 13,
            "winBonusValue": 20,
            "difficulty": 73
        }),
        new SummoningBattleBase(73, <SummoningBattleModel>{
            "index": 78,
            "enemyId": "w6b2",
            "pictureXOffset": 25,
            "pictureYOffset": 29,
            "name": new GameText("Lumi_and_her_Bright_Lights"),
            "winBonus": 1,
            "winBonusValue": 60,
            "difficulty": 76
        }),
        new SummoningBattleBase(74, <SummoningBattleModel>{
            "index": 79,
            "enemyId": "w6b3",
            "pictureXOffset": 36,
            "pictureYOffset": 33,
            "name": new GameText("Marge_and_her_Troll_Patrol"),
            "winBonus": 16,
            "winBonusValue": 120,
            "difficulty": 77
        }),
        new SummoningBattleBase(75, <SummoningBattleModel>{
            "index": 80,
            "enemyId": "w6b4",
            "pictureXOffset": 45,
            "pictureYOffset": 34,
            "name": new GameText("Lief_and_his_Overzealous_Leeks"),
            "winBonus": 5,
            "winBonusValue": 0.3,
            "difficulty": 80
        }),
        new SummoningBattleBase(76, <SummoningBattleModel>{
            "index": 81,
            "enemyId": "w6c1",
            "pictureXOffset": 29,
            "pictureYOffset": 27,
            "name": new GameText("Seru_and_their_Ceramic_Entities"),
            "winBonus": 15,
            "winBonusValue": 20,
            "difficulty": 81
        }),
        new SummoningBattleBase(77, <SummoningBattleModel>{
            "index": 82,
            "enemyId": "w6c2",
            "pictureXOffset": 38,
            "pictureYOffset": 33,
            "name": new GameText("Mr_Walker_and_his_Untiring_Doggies"),
            "winBonus": 17,
            "winBonusValue": 50,
            "difficulty": 83
        }),
        new SummoningBattleBase(78, <SummoningBattleModel>{
            "index": 83,
            "enemyId": "w6d1",
            "pictureXOffset": 23,
            "pictureYOffset": 24,
            "name": new GameText("Duke_of_Yolk_and_his_Subjects"),
            "winBonus": 3,
            "winBonusValue": 8,
            "difficulty": 85
        }),
        new SummoningBattleBase(79, <SummoningBattleModel>{
            "index": 84,
            "enemyId": "w6d2",
            "pictureXOffset": 27,
            "pictureYOffset": 31,
            "name": new GameText("Sorel_and_her_Esteemed_Sludge"),
            "winBonus": 18,
            "winBonusValue": 70,
            "difficulty": 86
        }),
        new SummoningBattleBase(80, <SummoningBattleModel>{
            "index": 85,
            "enemyId": "w6d3",
            "pictureXOffset": 42,
            "pictureYOffset": 41,
            "name": new GameText("Shinji_and_his_Inevitable_Army"),
            "winBonus": 20,
            "winBonusValue": 3,
            "difficulty": 87
        }),
        new SummoningBattleBase(81, <SummoningBattleModel>{
            "index": 86,
            "enemyId": "Pet1",
            "pictureXOffset": 29,
            "pictureYOffset": 24,
            "name": new GameText("Pablo_and_his_Plump_Piggies"),
            "winBonus": 1,
            "winBonusValue": 8,
            "difficulty": 0
        }),
        new SummoningBattleBase(82, <SummoningBattleModel>{
            "index": 87,
            "enemyId": "Pet2",
            "pictureXOffset": 25,
            "pictureYOffset": 26,
            "name": new GameText("Gam3rPr0digy_and_their_Boar_Stampede"),
            "winBonus": 2,
            "winBonusValue": 15,
            "difficulty": 1
        }),
        new SummoningBattleBase(83, <SummoningBattleModel>{
            "index": 88,
            "enemyId": "Pet3",
            "pictureXOffset": 23,
            "pictureYOffset": 22,
            "name": new GameText("Donald_and_his_Quacky_Ducks"),
            "winBonus": 3,
            "winBonusValue": 3,
            "difficulty": 2
        }),
        new SummoningBattleBase(84, <SummoningBattleModel>{
            "index": 89,
            "enemyId": "Pet0",
            "pictureXOffset": 28,
            "pictureYOffset": 23,
            "name": new GameText("Sandy_and_her_Nutty_Squirrels"),
            "winBonus": 6,
            "winBonusValue": 7,
            "difficulty": 3
        }),
        new SummoningBattleBase(85, <SummoningBattleModel>{
            "index": 90,
            "enemyId": "Pet4",
            "pictureXOffset": 30,
            "pictureYOffset": 25,
            "name": new GameText("Popo_and_their_Largest_of_Mammalians"),
            "winBonus": 4,
            "winBonusValue": 15,
            "difficulty": 5
        }),
        new SummoningBattleBase(86, <SummoningBattleModel>{
            "index": 91,
            "enemyId": "Pet6",
            "pictureXOffset": 34,
            "pictureYOffset": 21,
            "name": new GameText("Little_Susie_and_her_Bunny_Family"),
            "winBonus": 2,
            "winBonusValue": 25,
            "difficulty": 7
        }),
        new SummoningBattleBase(87, <SummoningBattleModel>{
            "index": 92,
            "enemyId": "Pet5",
            "pictureXOffset": 26,
            "pictureYOffset": 29,
            "name": new GameText("MovieFan84_and_his_Famous_Nacho_Batallion"),
            "winBonus": 1,
            "winBonusValue": 12,
            "difficulty": 13
        }),
        new SummoningBattleBase(88, <SummoningBattleModel>{
            "index": 93,
            "enemyId": "Pet10",
            "pictureXOffset": 30,
            "pictureYOffset": 38,
            "name": new GameText("Ronaldo_and_his_Cool_Freakin'_Birdz"),
            "winBonus": 5,
            "winBonusValue": 0.3,
            "difficulty": 24
        }),
        new SummoningBattleBase(89, <SummoningBattleModel>{
            "index": 94,
            "enemyId": "Pet11",
            "pictureXOffset": 34,
            "pictureYOffset": 30,
            "name": new GameText("Master_Oogman_and_his_Speedy_Hedgehogs"),
            "winBonus": 3,
            "winBonusValue": 4,
            "difficulty": 40
        }),
        new SummoningBattleBase(90, <SummoningBattleModel>{
            "index": 95,
            "enemyId": "rift1",
            "pictureXOffset": 40,
            "pictureYOffset": 37,
            "name": new GameText("ENIGMA_INFINITE_and_their_Rift_Spookers"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(91, <SummoningBattleModel>{
            "index": 96,
            "enemyId": "rift2",
            "pictureXOffset": 35,
            "pictureYOffset": 59,
            "name": new GameText("ENIGMA_INFINITE_and_their_Rift_Slugs"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(92, <SummoningBattleModel>{
            "index": 97,
            "enemyId": "rift3",
            "pictureXOffset": 48,
            "pictureYOffset": 34,
            "name": new GameText("ENIGMA_INFINITE_and_their_Rift_Jocunds"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(93, <SummoningBattleModel>{
            "index": 98,
            "enemyId": "rift4",
            "pictureXOffset": 36,
            "pictureYOffset": 37,
            "name": new GameText("ENIGMA_INFINITE_and_their_Rift_Hiveminds"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(94, <SummoningBattleModel>{
            "index": 99,
            "enemyId": "rift5",
            "pictureXOffset": 54,
            "pictureYOffset": 39,
            "name": new GameText("ENIGMA_INFINITE_and_their_Rift_Stalkers"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(95, <SummoningBattleModel>{
            "index": 100,
            "enemyId": "Crystal1",
            "pictureXOffset": 35,
            "pictureYOffset": 42,
            "name": new GameText("King's_Gambit"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(96, <SummoningBattleModel>{
            "index": 101,
            "enemyId": "Crystal2",
            "pictureXOffset": 35,
            "pictureYOffset": 35,
            "name": new GameText("Horsey's_Gambit"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(97, <SummoningBattleModel>{
            "index": 102,
            "enemyId": "Crystal3",
            "pictureXOffset": 36,
            "pictureYOffset": 38,
            "name": new GameText("Bishop's_Gambit"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(98, <SummoningBattleModel>{
            "index": 103,
            "enemyId": "Crystal4",
            "pictureXOffset": 35,
            "pictureYOffset": 35,
            "name": new GameText("Queen's_Gambit"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(99, <SummoningBattleModel>{
            "index": 104,
            "enemyId": "Crystal0",
            "pictureXOffset": 44,
            "pictureYOffset": 44,
            "name": new GameText("Castle's_Gambit"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(100, <SummoningBattleModel>{
            "index": 105,
            "enemyId": "Crystal5",
            "pictureXOffset": 30,
            "pictureYOffset": 30,
            "name": new GameText("Noob's_Gambit"),
            "winBonus": 20,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(101, <SummoningBattleModel>{
            "index": 106,
            "enemyId": "babaMummy",
            "pictureXOffset": 83,
            "pictureYOffset": 0,
            "name": new GameText("The_Aetherdoot"),
            "winBonus": 0,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(102, <SummoningBattleModel>{
            "index": 107,
            "enemyId": "slimeB",
            "pictureXOffset": 50,
            "pictureYOffset": 7,
            "name": new GameText("The_Grover_Glunko"),
            "winBonus": 0,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(103, <SummoningBattleModel>{
            "index": 108,
            "enemyId": "mini6a",
            "pictureXOffset": 61,
            "pictureYOffset": -12,
            "name": new GameText("The_Shimmerlord"),
            "winBonus": 0,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(104, <SummoningBattleModel>{
            "index": 109,
            "enemyId": "mini3a",
            "pictureXOffset": 42,
            "pictureYOffset": -30,
            "name": new GameText("The_Freezerslush"),
            "winBonus": 0,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(105, <SummoningBattleModel>{
            "index": 110,
            "enemyId": "mini4a",
            "pictureXOffset": 84,
            "pictureYOffset": 3,
            "name": new GameText("The_Hexermush"),
            "winBonus": 0,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(106, <SummoningBattleModel>{
            "index": 111,
            "enemyId": "mini5a",
            "pictureXOffset": 30,
            "pictureYOffset": 10,
            "name": new GameText("The_Cinderdomeo"),
            "winBonus": 0,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(107, <SummoningBattleModel>{
            "index": 112,
            "enemyId": "Boss6",
            "pictureXOffset": 61,
            "pictureYOffset": 45,
            "name": new GameText("The_Zephyeror"),
            "winBonus": 0,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(108, <SummoningBattleModel>{
            "index": 113,
            "enemyId": "babayaga",
            "pictureXOffset": 0,
            "pictureYOffset": 0,
            "name": new GameText("W7_boss"),
            "winBonus": 0,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(109, <SummoningBattleModel>{
            "index": 114,
            "enemyId": "babayaga",
            "pictureXOffset": 0,
            "pictureYOffset": 0,
            "name": new GameText("W8_boss"),
            "winBonus": 0,
            "winBonusValue": 0,
            "difficulty": 20
        }),
        new SummoningBattleBase(110, <SummoningBattleModel>{
            "index": 115,
            "enemyId": "w7a1",
            "pictureXOffset": 19,
            "pictureYOffset": 17,
            "name": new GameText("Danny_and_his_Shiny_Fishies"),
            "winBonus": 1,
            "winBonusValue": 250,
            "difficulty": 95
        }),
        new SummoningBattleBase(111, <SummoningBattleModel>{
            "index": 116,
            "enemyId": "w7a2",
            "pictureXOffset": 31,
            "pictureYOffset": 29,
            "name": new GameText("Monty_and_his_Dastardly_Doodlefish"),
            "winBonus": 4,
            "winBonusValue": 17,
            "difficulty": 120
        }),
        new SummoningBattleBase(112, <SummoningBattleModel>{
            "index": 117,
            "enemyId": "w7a3",
            "pictureXOffset": 39,
            "pictureYOffset": 29,
            "name": new GameText("Rhea_and_her_Eccentric_Eels"),
            "winBonus": 10,
            "winBonusValue": 5,
            "difficulty": 150
        }),
        new SummoningBattleBase(113, <SummoningBattleModel>{
            "index": 118,
            "enemyId": "w7a4",
            "pictureXOffset": 38,
            "pictureYOffset": 25,
            "name": new GameText("Clarence_and_his_Slug_Entourage"),
            "winBonus": 12,
            "winBonusValue": 3,
            "difficulty": 180
        }),
        new SummoningBattleBase(114, <SummoningBattleModel>{
            "index": 119,
            "enemyId": "w7a5",
            "pictureXOffset": 50,
            "pictureYOffset": 47,
            "name": new GameText("Nina_and_her_Birthday_Balloonfish"),
            "winBonus": 1,
            "winBonusValue": 350,
            "difficulty": 220
        }),
        new SummoningBattleBase(115, <SummoningBattleModel>{
            "index": 120,
            "enemyId": "w7a6",
            "pictureXOffset": 32,
            "pictureYOffset": 31,
            "name": new GameText("Karl_and_his_Downtrodden_Clamrades"),
            "winBonus": 17,
            "winBonusValue": 250,
            "difficulty": 206
        }),
        new SummoningBattleBase(116, <SummoningBattleModel>{
            "index": 121,
            "enemyId": "w7a7",
            "pictureXOffset": 36,
            "pictureYOffset": 29,
            "name": new GameText("Jojo_and_his_Bizarre_Recyclables"),
            "winBonus": 4,
            "winBonusValue": 20,
            "difficulty": 300
        }),
        new SummoningBattleBase(117, <SummoningBattleModel>{
            "index": 122,
            "enemyId": "w7a8",
            "pictureXOffset": 29,
            "pictureYOffset": 28,
            "name": new GameText("Penny_and_her_Lane_of_Puffers"),
            "winBonus": 14,
            "winBonusValue": 300,
            "difficulty": 320
        }),
        new SummoningBattleBase(118, <SummoningBattleModel>{
            "index": 123,
            "enemyId": "w7a9",
            "pictureXOffset": 38,
            "pictureYOffset": 25,
            "name": new GameText("Bill_and_his_Spiky_Balls_of_Pain"),
            "winBonus": 20,
            "winBonusValue": 1,
            "difficulty": 350
        }),
        new SummoningBattleBase(119, <SummoningBattleModel>{
            "index": 124,
            "enemyId": "w7a10",
            "pictureXOffset": 34,
            "pictureYOffset": 37,
            "name": new GameText("Maple_and_her_Nostalgic_Spearfish"),
            "winBonus": 1,
            "winBonusValue": 500,
            "difficulty": 400
        }),
        new SummoningBattleBase(120, <SummoningBattleModel>{
            "index": 125,
            "enemyId": "w7a11",
            "pictureXOffset": 31,
            "pictureYOffset": 31,
            "name": new GameText("Mr._K_and_his_Crusty_Crabs"),
            "winBonus": 4,
            "winBonusValue": 23,
            "difficulty": 450
        }),
        new SummoningBattleBase(121, <SummoningBattleModel>{
            "index": 126,
            "enemyId": "w7a12",
            "pictureXOffset": 58,
            "pictureYOffset": 42,
            "name": new GameText("Frankton_and_his_Crab_Army_of_Doom"),
            "winBonus": 11,
            "winBonusValue": 90,
            "difficulty": 500
        }),
        new SummoningBattleBase(122, <SummoningBattleModel>{
            "index": 127,
            "enemyId": "w7b1",
            "pictureXOffset": 31,
            "pictureYOffset": 34,
            "name": new GameText("Kai_and_his_Bluesteel_Koi"),
            "winBonus": 1,
            "winBonusValue": 400,
            "difficulty": 525
        }),
        new SummoningBattleBase(123, <SummoningBattleModel>{
            "index": 128,
            "enemyId": "w7b2",
            "pictureXOffset": 39,
            "pictureYOffset": 36,
            "name": new GameText("Minnie_and_her_Merciless_Mines"),
            "winBonus": 9,
            "winBonusValue": 80,
            "difficulty": 550
        }),
        new SummoningBattleBase(124, <SummoningBattleModel>{
            "index": 129,
            "enemyId": "w7b3",
            "pictureXOffset": 34,
            "pictureYOffset": 38,
            "name": new GameText("Crusty_and_his_Smol_Crew"),
            "winBonus": 16,
            "winBonusValue": 150,
            "difficulty": 575
        }),
        new SummoningBattleBase(125, <SummoningBattleModel>{
            "index": 130,
            "enemyId": "w7b4",
            "pictureXOffset": 30,
            "pictureYOffset": 34,
            "name": new GameText("Ozeki_and_his_Roll_Tide"),
            "winBonus": 11,
            "winBonusValue": 70,
            "difficulty": 600
        }),
        new SummoningBattleBase(126, <SummoningBattleModel>{
            "index": 131,
            "enemyId": "w7b5",
            "pictureXOffset": 49,
            "pictureYOffset": 45,
            "name": new GameText("Jeremiah_and_his_Juiced_Up_Jellies"),
            "winBonus": 17,
            "winBonusValue": 200,
            "difficulty": 625
        }),
        new SummoningBattleBase(127, <SummoningBattleModel>{
            "index": 132,
            "enemyId": "w7b6",
            "pictureXOffset": 46,
            "pictureYOffset": 41,
            "name": new GameText("Lazlo_and_his_Killer_Kelpos"),
            "winBonus": 1,
            "winBonusValue": 500,
            "difficulty": 650
        })    
]
}

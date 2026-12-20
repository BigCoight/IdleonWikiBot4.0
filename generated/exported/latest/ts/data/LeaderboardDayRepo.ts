import { LeaderboardDayModel } from '../model/leaderboardDayModel';
import { LeaderboardStandingModel } from '../model/leaderboardStandingModel';

export class LeaderboardDayBase { constructor(public index: number, public data: LeaderboardDayModel) { } }



export const initLeaderboardDayRepo = () => {
    return [    
        new LeaderboardDayBase(0, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:178",
            "day": 178,
            "first": {
                "name": "ryujinsan",
                "score": 91
            },
            "second": {
                "name": "TheReturnedxD",
                "score": 89
            },
            "third": {
                "name": "Cassarcy1",
                "score": 89
            }
        }),
        new LeaderboardDayBase(1, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:177",
            "day": 177,
            "first": {
                "name": "TheReturnedxD",
                "score": 89
            },
            "second": {
                "name": "Cassarcy1",
                "score": 89
            },
            "third": {
                "name": "F1N4L_8",
                "score": 88
            }
        }),
        new LeaderboardDayBase(2, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:165",
            "day": 165,
            "first": {
                "name": "F1N4L_8",
                "score": 88
            },
            "second": {
                "name": "ZildaXwar",
                "score": 87
            },
            "third": {
                "name": "Coedry",
                "score": 87
            }
        }),
        new LeaderboardDayBase(3, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:160",
            "day": 160,
            "first": {
                "name": "ZildaXwar",
                "score": 87
            },
            "second": {
                "name": "F1N4L_8",
                "score": 87
            },
            "third": {
                "name": "Coedry",
                "score": 87
            }
        }),
        new LeaderboardDayBase(4, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:153",
            "day": 153,
            "first": {
                "name": "ZildaXwar",
                "score": 87
            },
            "second": {
                "name": "Coedry",
                "score": 87
            },
            "third": {
                "name": "OneNonly",
                "score": 87
            }
        }),
        new LeaderboardDayBase(5, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:145",
            "day": 145,
            "first": {
                "name": "Coedry",
                "score": 87
            },
            "second": {
                "name": "OneNonly",
                "score": 87
            },
            "third": {
                "name": "Halidis",
                "score": 86
            }
        }),
        new LeaderboardDayBase(6, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:136",
            "day": 136,
            "first": {
                "name": "OneNonly",
                "score": 87
            },
            "second": {
                "name": "Halidis",
                "score": 86
            },
            "third": {
                "name": "ZildaXwar",
                "score": 86
            }
        }),
        new LeaderboardDayBase(7, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:135",
            "day": 135,
            "first": {
                "name": "OneNonly",
                "score": 87
            },
            "second": {
                "name": "ZildaXwar",
                "score": 86
            },
            "third": {
                "name": "Xenavia",
                "score": 86
            }
        }),
        new LeaderboardDayBase(8, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:130",
            "day": 130,
            "first": {
                "name": "OneNonly",
                "score": 87
            },
            "second": {
                "name": "Xenavia",
                "score": 86
            },
            "third": {
                "name": "naughtgawd",
                "score": 86
            }
        }),
        new LeaderboardDayBase(9, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:124",
            "day": 124,
            "first": {
                "name": "Hotair",
                "score": 90
            },
            "second": {
                "name": "DandyDinkleber",
                "score": 87
            },
            "third": {
                "name": "OneNonly",
                "score": 87
            }
        }),
        new LeaderboardDayBase(10, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:120",
            "day": 120,
            "first": {
                "name": "Amemir",
                "score": 88
            },
            "second": {
                "name": "NeverWipes",
                "score": 88
            },
            "third": {
                "name": "Hotair",
                "score": 88
            }
        }),
        new LeaderboardDayBase(11, <LeaderboardDayModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:114",
            "day": 114,
            "first": {
                "name": "NeverWipes",
                "score": 88
            },
            "second": {
                "name": "Hotair",
                "score": 88
            },
            "third": {
                "name": "SupaKamiGuru",
                "score": 87
            }
        }),
        new LeaderboardDayBase(12, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:171",
            "day": 171,
            "first": {
                "name": "MinervaSeer",
                "score": 74
            },
            "second": {
                "name": "Rendusk",
                "score": 72
            },
            "third": {
                "name": "lmadnessl",
                "score": 72
            }
        }),
        new LeaderboardDayBase(13, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:168",
            "day": 168,
            "first": {
                "name": "MinervaSeer",
                "score": 74
            },
            "second": {
                "name": "lmadnessl",
                "score": 72
            },
            "third": {
                "name": "LordOEternia",
                "score": 71
            }
        }),
        new LeaderboardDayBase(14, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:146",
            "day": 146,
            "first": {
                "name": "MinervaSeer",
                "score": 74
            },
            "second": {
                "name": "LordOEternia",
                "score": 71
            },
            "third": {
                "name": "natru",
                "score": 70
            }
        }),
        new LeaderboardDayBase(15, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:140",
            "day": 140,
            "first": {
                "name": "MinervaSeer",
                "score": 74
            },
            "second": {
                "name": "natru",
                "score": 70
            },
            "third": {
                "name": "ZunoEins",
                "score": 70
            }
        }),
        new LeaderboardDayBase(16, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:138",
            "day": 138,
            "first": {
                "name": "natru",
                "score": 70
            },
            "second": {
                "name": "ZunoEins",
                "score": 70
            },
            "third": {
                "name": "MrSnuggles13",
                "score": 70
            }
        }),
        new LeaderboardDayBase(17, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:131",
            "day": 131,
            "first": {
                "name": "ZunoEins",
                "score": 70
            },
            "second": {
                "name": "MrSnuggles13",
                "score": 70
            },
            "third": {
                "name": "Scamall",
                "score": 70
            }
        }),
        new LeaderboardDayBase(18, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:130",
            "day": 130,
            "first": {
                "name": "ZunoEins",
                "score": 70
            },
            "second": {
                "name": "Scamall",
                "score": 70
            },
            "third": {
                "name": "Pokemonbobby",
                "score": 69
            }
        }),
        new LeaderboardDayBase(19, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:128",
            "day": 128,
            "first": {
                "name": "ZunoEins",
                "score": 70
            },
            "second": {
                "name": "Scamall",
                "score": 70
            },
            "third": {
                "name": "Adorinuk",
                "score": 69
            }
        }),
        new LeaderboardDayBase(20, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:126",
            "day": 126,
            "first": {
                "name": "ZunoEins",
                "score": 70
            },
            "second": {
                "name": "Adorinuk",
                "score": 69
            },
            "third": {
                "name": "CarryForMoney",
                "score": 69
            }
        }),
        new LeaderboardDayBase(21, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:125",
            "day": 125,
            "first": {
                "name": "ZunoEins",
                "score": 70
            },
            "second": {
                "name": "Adorinuk",
                "score": 69
            },
            "third": {
                "name": "xdead1yx",
                "score": 68
            }
        }),
        new LeaderboardDayBase(22, <LeaderboardDayModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:114",
            "day": 114,
            "first": {
                "name": "Sinnol_Damson",
                "score": 72
            },
            "second": {
                "name": "lordfontes",
                "score": 71
            },
            "third": {
                "name": "Gofofo",
                "score": 69
            }
        }),
        new LeaderboardDayBase(23, <LeaderboardDayModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:169",
            "day": 169,
            "first": {
                "name": "Takasugo",
                "score": 27
            },
            "second": {
                "name": "iiii456456",
                "score": 26
            },
            "third": {
                "name": "Insaneoo",
                "score": 25
            }
        }),
        new LeaderboardDayBase(24, <LeaderboardDayModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:140",
            "day": 140,
            "first": {
                "name": "Takasugo",
                "score": 27
            },
            "second": {
                "name": "iiii456456",
                "score": 26
            },
            "third": {
                "name": "ARISEHUNT",
                "score": 24
            }
        }),
        new LeaderboardDayBase(25, <LeaderboardDayModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:132",
            "day": 132,
            "first": {
                "name": "iiii456456",
                "score": 26
            },
            "second": {
                "name": "ARISEHUNT",
                "score": 24
            },
            "third": {
                "name": "Jakesimpleton",
                "score": 22
            }
        }),
        new LeaderboardDayBase(26, <LeaderboardDayModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:128",
            "day": 128,
            "first": {
                "name": "ARISEHUNT",
                "score": 24
            },
            "second": {
                "name": "Jakesimpleton",
                "score": 22
            },
            "third": {
                "name": "Feetsimp",
                "score": 21
            }
        }),
        new LeaderboardDayBase(27, <LeaderboardDayModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:127",
            "day": 127,
            "first": {
                "name": "Jakesimpleton",
                "score": 22
            },
            "second": {
                "name": "nitoiuregele",
                "score": 20
            },
            "third": {
                "name": "lil_losty",
                "score": 19
            }
        }),
        new LeaderboardDayBase(28, <LeaderboardDayModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:126",
            "day": 126,
            "first": {
                "name": "nitoiuregele",
                "score": 20
            },
            "second": {
                "name": "lil_losty",
                "score": 19
            },
            "third": {
                "name": "PowerOnline",
                "score": 18
            }
        }),
        new LeaderboardDayBase(29, <LeaderboardDayModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:120",
            "day": 120,
            "first": {
                "name": "Ximzedo",
                "score": 35
            },
            "second": {
                "name": "Tyjan",
                "score": 35
            },
            "third": {
                "name": "pdtin",
                "score": 31
            }
        }),
        new LeaderboardDayBase(30, <LeaderboardDayModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:114",
            "day": 114,
            "first": {
                "name": "Tyjan",
                "score": 35
            },
            "second": {
                "name": "pdtin",
                "score": 31
            },
            "third": {
                "name": "PitBorn",
                "score": 31
            }
        }),
        new LeaderboardDayBase(31, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:304",
            "day": 304,
            "first": {
                "name": "heyoooooooooo",
                "score": 2
            },
            "second": {
                "name": "YinYang1357",
                "score": 2
            },
            "third": {
                "name": "szillaz",
                "score": 2
            }
        }),
        new LeaderboardDayBase(32, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:303",
            "day": 303,
            "first": {
                "name": "YinYang1357",
                "score": 1
            },
            "second": {
                "name": "GrumpiestHippo",
                "score": 1
            },
            "third": {
                "name": "AlThane",
                "score": 1
            }
        }),
        new LeaderboardDayBase(33, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:302",
            "day": 302,
            "first": {
                "name": "Objekt_01",
                "score": 0
            },
            "second": {
                "name": "Zenos0",
                "score": 0
            },
            "third": {
                "name": "szillaz",
                "score": 0
            }
        }),
        new LeaderboardDayBase(34, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:301",
            "day": 301,
            "first": {
                "name": "heyoooooooooo",
                "score": 0
            },
            "second": {
                "name": "Faeturim",
                "score": 0
            },
            "third": {
                "name": "Objekt_01",
                "score": 0
            }
        }),
        new LeaderboardDayBase(35, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:299",
            "day": 299,
            "first": {
                "name": "t4v1nho",
                "score": 15
            },
            "second": {
                "name": "Chick3n_ch1cken",
                "score": 15
            },
            "third": {
                "name": "Fredmzd",
                "score": 15
            }
        }),
        new LeaderboardDayBase(36, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:298",
            "day": 298,
            "first": {
                "name": "OrangeSnipe",
                "score": 15
            },
            "second": {
                "name": "t4v1nho",
                "score": 15
            },
            "third": {
                "name": "Chick3n_ch1cken",
                "score": 15
            }
        }),
        new LeaderboardDayBase(37, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:291",
            "day": 291,
            "first": {
                "name": "gotica_cansada",
                "score": 14
            },
            "second": {
                "name": "loeZnat",
                "score": 14
            },
            "third": {
                "name": "BraveDude8",
                "score": 14
            }
        }),
        new LeaderboardDayBase(38, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:289",
            "day": 289,
            "first": {
                "name": "Hulk0001",
                "score": 14
            },
            "second": {
                "name": "gotica_cansada",
                "score": 14
            },
            "third": {
                "name": "loeZnat",
                "score": 14
            }
        }),
        new LeaderboardDayBase(39, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:288",
            "day": 288,
            "first": {
                "name": "Hulk0001",
                "score": 14
            },
            "second": {
                "name": "gotica_cansada",
                "score": 14
            },
            "third": {
                "name": "Livingstone69",
                "score": 14
            }
        }),
        new LeaderboardDayBase(40, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:283",
            "day": 283,
            "first": {
                "name": "gotica_cansada",
                "score": 14
            },
            "second": {
                "name": "Livingstone69",
                "score": 14
            },
            "third": {
                "name": "loeZnat",
                "score": 14
            }
        }),
        new LeaderboardDayBase(41, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:281",
            "day": 281,
            "first": {
                "name": "bBobstilltry",
                "score": 14
            },
            "second": {
                "name": "gotica_cansada",
                "score": 14
            },
            "third": {
                "name": "Livingstone69",
                "score": 14
            }
        }),
        new LeaderboardDayBase(42, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:280",
            "day": 280,
            "first": {
                "name": "jbekilla007",
                "score": 13
            },
            "second": {
                "name": "ps1x",
                "score": 13
            },
            "third": {
                "name": "Zenos0",
                "score": 13
            }
        }),
        new LeaderboardDayBase(43, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:279",
            "day": 279,
            "first": {
                "name": "jbekilla007",
                "score": 13
            },
            "second": {
                "name": "ps1x",
                "score": 13
            },
            "third": {
                "name": "Nerubios",
                "score": 13
            }
        }),
        new LeaderboardDayBase(44, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:274",
            "day": 274,
            "first": {
                "name": "jbekilla007",
                "score": 13
            },
            "second": {
                "name": "ps1x",
                "score": 13
            },
            "third": {
                "name": "cryoshell",
                "score": 13
            }
        }),
        new LeaderboardDayBase(45, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:269",
            "day": 269,
            "first": {
                "name": "bigdamageee",
                "score": 12
            },
            "second": {
                "name": "vratth",
                "score": 12
            },
            "third": {
                "name": "Chauntea666",
                "score": 12
            }
        }),
        new LeaderboardDayBase(46, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:268",
            "day": 268,
            "first": {
                "name": "Chauntea666",
                "score": 11
            },
            "second": {
                "name": "Rick248",
                "score": 11
            },
            "third": {
                "name": "Aelyni",
                "score": 11
            }
        }),
        new LeaderboardDayBase(47, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:266",
            "day": 266,
            "first": {
                "name": "Chauntea666",
                "score": 11
            },
            "second": {
                "name": "AxCAries",
                "score": 11
            },
            "third": {
                "name": "Rick248",
                "score": 11
            }
        }),
        new LeaderboardDayBase(48, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:264",
            "day": 264,
            "first": {
                "name": "bigweebie",
                "score": 10
            },
            "second": {
                "name": "Rehummir",
                "score": 10
            },
            "third": {
                "name": "Shriyk",
                "score": 10
            }
        }),
        new LeaderboardDayBase(49, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:263",
            "day": 263,
            "first": {
                "name": "bigweebie",
                "score": 10
            },
            "second": {
                "name": "Rehummir",
                "score": 10
            },
            "third": {
                "name": "kirishimas",
                "score": 10
            }
        }),
        new LeaderboardDayBase(50, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:262",
            "day": 262,
            "first": {
                "name": "heyoooooooooo",
                "score": 9
            },
            "second": {
                "name": "Objekt_01",
                "score": 9
            },
            "third": {
                "name": "cryoshell",
                "score": 9
            }
        }),
        new LeaderboardDayBase(51, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:261",
            "day": 261,
            "first": {
                "name": "NoobmasterNr1",
                "score": 9
            },
            "second": {
                "name": "heyoooooooooo",
                "score": 9
            },
            "third": {
                "name": "Objekt_01",
                "score": 9
            }
        }),
        new LeaderboardDayBase(52, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:260",
            "day": 260,
            "first": {
                "name": "star_scorcher",
                "score": 8
            },
            "second": {
                "name": "N0TH1N9",
                "score": 8
            },
            "third": {
                "name": "ferE1111",
                "score": 8
            }
        }),
        new LeaderboardDayBase(53, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:259",
            "day": 259,
            "first": {
                "name": "YinYang1357",
                "score": 8
            },
            "second": {
                "name": "star_scorcher",
                "score": 8
            },
            "third": {
                "name": "Nerubios",
                "score": 8
            }
        }),
        new LeaderboardDayBase(54, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:258",
            "day": 258,
            "first": {
                "name": "ps1x",
                "score": 7
            },
            "second": {
                "name": "t4v1nho",
                "score": 7
            },
            "third": {
                "name": "shadow_thelord",
                "score": 7
            }
        }),
        new LeaderboardDayBase(55, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:257",
            "day": 257,
            "first": {
                "name": "ps1x",
                "score": 7
            },
            "second": {
                "name": "t4v1nho",
                "score": 7
            },
            "third": {
                "name": "AxCAries",
                "score": 7
            }
        }),
        new LeaderboardDayBase(56, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:256",
            "day": 256,
            "first": {
                "name": "bigdamageee",
                "score": 6
            },
            "second": {
                "name": "Olivercloson",
                "score": 6
            },
            "third": {
                "name": "eobuns",
                "score": 6
            }
        }),
        new LeaderboardDayBase(57, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:255",
            "day": 255,
            "first": {
                "name": "bigdamageee",
                "score": 6
            },
            "second": {
                "name": "Olivercloson",
                "score": 6
            },
            "third": {
                "name": "Faeturim",
                "score": 6
            }
        }),
        new LeaderboardDayBase(58, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:254",
            "day": 254,
            "first": {
                "name": "heyoooooooooo",
                "score": 5
            },
            "second": {
                "name": "YinYang1357",
                "score": 5
            },
            "third": {
                "name": "Epic69xd",
                "score": 5
            }
        }),
        new LeaderboardDayBase(59, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:253",
            "day": 253,
            "first": {
                "name": "YinYang1357",
                "score": 4
            },
            "second": {
                "name": "Chauntea666",
                "score": 4
            },
            "third": {
                "name": "WoolsyPC1",
                "score": 4
            }
        }),
        new LeaderboardDayBase(60, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:252",
            "day": 252,
            "first": {
                "name": "serbalt",
                "score": 4
            },
            "second": {
                "name": "Rehummir",
                "score": 4
            },
            "third": {
                "name": "Jackthehat77",
                "score": 4
            }
        }),
        new LeaderboardDayBase(61, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:251",
            "day": 251,
            "first": {
                "name": "bigdamageee",
                "score": 3
            },
            "second": {
                "name": "Objekt_01",
                "score": 3
            },
            "third": {
                "name": "Hjelmansson1",
                "score": 3
            }
        }),
        new LeaderboardDayBase(62, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:250",
            "day": 250,
            "first": {
                "name": "heyoooooooooo",
                "score": 2
            },
            "second": {
                "name": "Faeturim",
                "score": 2
            },
            "third": {
                "name": "ps1x",
                "score": 2
            }
        }),
        new LeaderboardDayBase(63, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:249",
            "day": 249,
            "first": {
                "name": "NoobmasterNr1",
                "score": 1
            },
            "second": {
                "name": "awee_wastaken",
                "score": 1
            },
            "third": {
                "name": "Bubonaut",
                "score": 1
            }
        }),
        new LeaderboardDayBase(64, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:248",
            "day": 248,
            "first": {
                "name": "Faeturim",
                "score": 0
            },
            "second": {
                "name": "YinYang1357",
                "score": 0
            },
            "third": {
                "name": "Buttsaggington3",
                "score": 0
            }
        }),
        new LeaderboardDayBase(65, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:247",
            "day": 247,
            "first": {
                "name": "Faeturim",
                "score": 0
            },
            "second": {
                "name": "serbalt",
                "score": 0
            },
            "third": {
                "name": "Katalunia",
                "score": 0
            }
        }),
        new LeaderboardDayBase(66, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:246",
            "day": 246,
            "first": {
                "name": "thataintme",
                "score": 14
            },
            "second": {
                "name": "bBobstilltry",
                "score": 14
            },
            "third": {
                "name": "DameH9",
                "score": 14
            }
        }),
        new LeaderboardDayBase(67, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:245",
            "day": 245,
            "first": {
                "name": "Rehummir",
                "score": 13
            },
            "second": {
                "name": "Chauntea666",
                "score": 13
            },
            "third": {
                "name": "WoolsyPC1",
                "score": 13
            }
        }),
        new LeaderboardDayBase(68, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:244",
            "day": 244,
            "first": {
                "name": "bigweebie",
                "score": 13
            },
            "second": {
                "name": "Rehummir",
                "score": 13
            },
            "third": {
                "name": "Chauntea666",
                "score": 13
            }
        }),
        new LeaderboardDayBase(69, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:242",
            "day": 242,
            "first": {
                "name": "Rehummir",
                "score": 13
            },
            "second": {
                "name": "Chauntea666",
                "score": 13
            },
            "third": {
                "name": "Stardust007",
                "score": 13
            }
        }),
        new LeaderboardDayBase(70, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:239",
            "day": 239,
            "first": {
                "name": "Rehummir",
                "score": 13
            },
            "second": {
                "name": "Chauntea666",
                "score": 13
            },
            "third": {
                "name": "Holyoke",
                "score": 13
            }
        }),
        new LeaderboardDayBase(71, <LeaderboardDayModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:238",
            "day": 238,
            "first": {
                "name": "heyoooooooooo",
                "score": 13
            },
            "second": {
                "name": "Rehummir",
                "score": 13
            },
            "third": {
                "name": "Chauntea666",
                "score": 13
            }
        }),
        new LeaderboardDayBase(72, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:304",
            "day": 304,
            "first": {
                "name": "yuguito",
                "score": 12
            },
            "second": {
                "name": "Smilehul",
                "score": 12
            },
            "third": {
                "name": "Witt187",
                "score": 12
            }
        }),
        new LeaderboardDayBase(73, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:303",
            "day": 303,
            "first": {
                "name": "Schmerzy",
                "score": 10
            },
            "second": {
                "name": "grimmdus",
                "score": 10
            },
            "third": {
                "name": "or3301",
                "score": 10
            }
        }),
        new LeaderboardDayBase(74, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:302",
            "day": 302,
            "first": {
                "name": "Bjhop",
                "score": 7
            },
            "second": {
                "name": "yuguito",
                "score": 7
            },
            "third": {
                "name": "stan23",
                "score": 7
            }
        }),
        new LeaderboardDayBase(75, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:301",
            "day": 301,
            "first": {
                "name": "elizoas",
                "score": 4
            },
            "second": {
                "name": "roke91",
                "score": 4
            },
            "third": {
                "name": "MuffinSamurai",
                "score": 4
            }
        }),
        new LeaderboardDayBase(76, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:299",
            "day": 299,
            "first": {
                "name": "jurti",
                "score": 111
            },
            "second": {
                "name": "Bjhop",
                "score": 111
            },
            "third": {
                "name": "elizoas",
                "score": 111
            }
        }),
        new LeaderboardDayBase(77, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:298",
            "day": 298,
            "first": {
                "name": "Big_Carl",
                "score": 109
            },
            "second": {
                "name": "jesusapproves",
                "score": 109
            },
            "third": {
                "name": "gn0S",
                "score": 109
            }
        }),
        new LeaderboardDayBase(78, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:297",
            "day": 297,
            "first": {
                "name": "yuguito",
                "score": 108
            },
            "second": {
                "name": "CrowofJudgememt",
                "score": 108
            },
            "third": {
                "name": "Rexious3",
                "score": 108
            }
        }),
        new LeaderboardDayBase(79, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:296",
            "day": 296,
            "first": {
                "name": "Pum1",
                "score": 107
            },
            "second": {
                "name": "Big_Carl",
                "score": 107
            },
            "third": {
                "name": "Yanzini",
                "score": 107
            }
        }),
        new LeaderboardDayBase(80, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:295",
            "day": 295,
            "first": {
                "name": "jesusapproves",
                "score": 105
            },
            "second": {
                "name": "Solasia",
                "score": 105
            },
            "third": {
                "name": "Freymoon",
                "score": 105
            }
        }),
        new LeaderboardDayBase(81, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:294",
            "day": 294,
            "first": {
                "name": "elizoas",
                "score": 104
            },
            "second": {
                "name": "CrowofJudgememt",
                "score": 104
            },
            "third": {
                "name": "FlashMan17",
                "score": 104
            }
        }),
        new LeaderboardDayBase(82, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:293",
            "day": 293,
            "first": {
                "name": "Cidna",
                "score": 102
            },
            "second": {
                "name": "KarlosEggos",
                "score": 102
            },
            "third": {
                "name": "Kilorbine",
                "score": 102
            }
        }),
        new LeaderboardDayBase(83, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:292",
            "day": 292,
            "first": {
                "name": "BuffJonas",
                "score": 101
            },
            "second": {
                "name": "nicebutt",
                "score": 101
            },
            "third": {
                "name": "squib_dangus",
                "score": 101
            }
        }),
        new LeaderboardDayBase(84, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:291",
            "day": 291,
            "first": {
                "name": "elizoas",
                "score": 100
            },
            "second": {
                "name": "roke91",
                "score": 100
            },
            "third": {
                "name": "Yanzini",
                "score": 100
            }
        }),
        new LeaderboardDayBase(85, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:290",
            "day": 290,
            "first": {
                "name": "AldSiGnS",
                "score": 98
            },
            "second": {
                "name": "Kazu218",
                "score": 98
            },
            "third": {
                "name": "heatlegend",
                "score": 98
            }
        }),
        new LeaderboardDayBase(86, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:289",
            "day": 289,
            "first": {
                "name": "CutieBee01",
                "score": 97
            },
            "second": {
                "name": "gn0S",
                "score": 97
            },
            "third": {
                "name": "Shokp3",
                "score": 97
            }
        }),
        new LeaderboardDayBase(87, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:288",
            "day": 288,
            "first": {
                "name": "Cidna",
                "score": 95
            },
            "second": {
                "name": "Eksus",
                "score": 95
            },
            "third": {
                "name": "heatlegend",
                "score": 95
            }
        }),
        new LeaderboardDayBase(88, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:287",
            "day": 287,
            "first": {
                "name": "herbbb",
                "score": 94
            },
            "second": {
                "name": "Pum1",
                "score": 94
            },
            "third": {
                "name": "roke91",
                "score": 94
            }
        }),
        new LeaderboardDayBase(89, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:286",
            "day": 286,
            "first": {
                "name": "CrowofJudgememt",
                "score": 92
            },
            "second": {
                "name": "Yanzini",
                "score": 92
            },
            "third": {
                "name": "Vlandalf",
                "score": 92
            }
        }),
        new LeaderboardDayBase(90, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:285",
            "day": 285,
            "first": {
                "name": "skenderb3u",
                "score": 90
            },
            "second": {
                "name": "Smilehul",
                "score": 90
            },
            "third": {
                "name": "Yanzini",
                "score": 90
            }
        }),
        new LeaderboardDayBase(91, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:284",
            "day": 284,
            "first": {
                "name": "nicebutt",
                "score": 89
            },
            "second": {
                "name": "Eksus",
                "score": 89
            },
            "third": {
                "name": "XxamberxX",
                "score": 89
            }
        }),
        new LeaderboardDayBase(92, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:283",
            "day": 283,
            "first": {
                "name": "Kazu218",
                "score": 87
            },
            "second": {
                "name": "FlashMan17",
                "score": 87
            },
            "third": {
                "name": "Hakkree",
                "score": 87
            }
        }),
        new LeaderboardDayBase(93, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:282",
            "day": 282,
            "first": {
                "name": "elizoas",
                "score": 86
            },
            "second": {
                "name": "CrowofJudgememt",
                "score": 86
            },
            "third": {
                "name": "Molliz",
                "score": 86
            }
        }),
        new LeaderboardDayBase(94, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:281",
            "day": 281,
            "first": {
                "name": "Cidna",
                "score": 84
            },
            "second": {
                "name": "squib_dangus",
                "score": 84
            },
            "third": {
                "name": "Arak_Kayne",
                "score": 84
            }
        }),
        new LeaderboardDayBase(95, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:280",
            "day": 280,
            "first": {
                "name": "jurti",
                "score": 82
            },
            "second": {
                "name": "AldSiGnS",
                "score": 82
            },
            "third": {
                "name": "XxamberxX",
                "score": 82
            }
        }),
        new LeaderboardDayBase(96, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:279",
            "day": 279,
            "first": {
                "name": "BuffJonas",
                "score": 80
            },
            "second": {
                "name": "Eksus",
                "score": 80
            },
            "third": {
                "name": "Molliz",
                "score": 80
            }
        }),
        new LeaderboardDayBase(97, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:278",
            "day": 278,
            "first": {
                "name": "Molliz",
                "score": 79
            },
            "second": {
                "name": "Yanzini",
                "score": 79
            },
            "third": {
                "name": "Dustreaper",
                "score": 79
            }
        }),
        new LeaderboardDayBase(98, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:277",
            "day": 277,
            "first": {
                "name": "LJsmurf",
                "score": 77
            },
            "second": {
                "name": "Cidna",
                "score": 77
            },
            "third": {
                "name": "narOooOo",
                "score": 77
            }
        }),
        new LeaderboardDayBase(99, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:276",
            "day": 276,
            "first": {
                "name": "Arak_Kayne",
                "score": 75
            },
            "second": {
                "name": "Barnot",
                "score": 75
            },
            "third": {
                "name": "Molliz",
                "score": 75
            }
        }),
        new LeaderboardDayBase(100, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:275",
            "day": 275,
            "first": {
                "name": "jurti",
                "score": 73
            },
            "second": {
                "name": "elizoas",
                "score": 73
            },
            "third": {
                "name": "gn0S",
                "score": 73
            }
        }),
        new LeaderboardDayBase(101, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:274",
            "day": 274,
            "first": {
                "name": "skenderb3u",
                "score": 71
            },
            "second": {
                "name": "rivenv1",
                "score": 71
            },
            "third": {
                "name": "Outdated",
                "score": 71
            }
        }),
        new LeaderboardDayBase(102, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:273",
            "day": 273,
            "first": {
                "name": "Cidna",
                "score": 69
            },
            "second": {
                "name": "narOooOo",
                "score": 69
            },
            "third": {
                "name": "CutieBee01",
                "score": 69
            }
        }),
        new LeaderboardDayBase(103, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:272",
            "day": 272,
            "first": {
                "name": "nicebutt",
                "score": 67
            },
            "second": {
                "name": "Pum1",
                "score": 67
            },
            "third": {
                "name": "Dustreaper",
                "score": 67
            }
        }),
        new LeaderboardDayBase(104, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:271",
            "day": 271,
            "first": {
                "name": "BlooMune",
                "score": 65
            },
            "second": {
                "name": "yuguito",
                "score": 65
            },
            "third": {
                "name": "Yanzini",
                "score": 65
            }
        }),
        new LeaderboardDayBase(105, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:270",
            "day": 270,
            "first": {
                "name": "Cidna",
                "score": 63
            },
            "second": {
                "name": "Eksus",
                "score": 63
            },
            "third": {
                "name": "steamed_orange",
                "score": 63
            }
        }),
        new LeaderboardDayBase(106, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:269",
            "day": 269,
            "first": {
                "name": "LJsmurf",
                "score": 61
            },
            "second": {
                "name": "Yanzini",
                "score": 61
            },
            "third": {
                "name": "nonapple7",
                "score": 61
            }
        }),
        new LeaderboardDayBase(107, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:268",
            "day": 268,
            "first": {
                "name": "Eksus",
                "score": 59
            },
            "second": {
                "name": "Dustreaper",
                "score": 59
            },
            "third": {
                "name": "CutieBee01",
                "score": 59
            }
        }),
        new LeaderboardDayBase(108, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:267",
            "day": 267,
            "first": {
                "name": "Katalunia",
                "score": 57
            },
            "second": {
                "name": "jurti",
                "score": 57
            },
            "third": {
                "name": "Arak_Kayne",
                "score": 57
            }
        }),
        new LeaderboardDayBase(109, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:266",
            "day": 266,
            "first": {
                "name": "nicebutt",
                "score": 55
            },
            "second": {
                "name": "AldSiGnS",
                "score": 55
            },
            "third": {
                "name": "Barnot",
                "score": 55
            }
        }),
        new LeaderboardDayBase(110, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:265",
            "day": 265,
            "first": {
                "name": "Schmerzy",
                "score": 53
            },
            "second": {
                "name": "grimmdus",
                "score": 53
            },
            "third": {
                "name": "gn0S",
                "score": 53
            }
        }),
        new LeaderboardDayBase(111, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:264",
            "day": 264,
            "first": {
                "name": "Goert",
                "score": 51
            },
            "second": {
                "name": "Tululaboo",
                "score": 51
            },
            "third": {
                "name": "iTrustx",
                "score": 51
            }
        }),
        new LeaderboardDayBase(112, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:263",
            "day": 263,
            "first": {
                "name": "Chel0vek",
                "score": 48
            },
            "second": {
                "name": "jurti",
                "score": 48
            },
            "third": {
                "name": "elswyen",
                "score": 48
            }
        }),
        new LeaderboardDayBase(113, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:262",
            "day": 262,
            "first": {
                "name": "herbbb",
                "score": 46
            },
            "second": {
                "name": "jojamsjim",
                "score": 46
            },
            "third": {
                "name": "paulette1",
                "score": 46
            }
        }),
        new LeaderboardDayBase(114, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:261",
            "day": 261,
            "first": {
                "name": "nicebutt",
                "score": 44
            },
            "second": {
                "name": "BlooMune",
                "score": 44
            },
            "third": {
                "name": "IIIGUMMYIII",
                "score": 44
            }
        }),
        new LeaderboardDayBase(115, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:260",
            "day": 260,
            "first": {
                "name": "kian_cline",
                "score": 41
            },
            "second": {
                "name": "sans_foi_ni_loi",
                "score": 41
            },
            "third": {
                "name": "gn0S",
                "score": 41
            }
        }),
        new LeaderboardDayBase(116, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:259",
            "day": 259,
            "first": {
                "name": "Buttsaggington3",
                "score": 38
            },
            "second": {
                "name": "herbbb",
                "score": 38
            },
            "third": {
                "name": "DragonxReborn_x",
                "score": 38
            }
        }),
        new LeaderboardDayBase(117, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:258",
            "day": 258,
            "first": {
                "name": "nicebutt",
                "score": 36
            },
            "second": {
                "name": "BlooMune",
                "score": 36
            },
            "third": {
                "name": "narOooOo",
                "score": 36
            }
        }),
        new LeaderboardDayBase(118, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:257",
            "day": 257,
            "first": {
                "name": "Buttsaggington3",
                "score": 33
            },
            "second": {
                "name": "kian_cline",
                "score": 33
            },
            "third": {
                "name": "elswyen",
                "score": 33
            }
        }),
        new LeaderboardDayBase(119, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:256",
            "day": 256,
            "first": {
                "name": "Bjhop",
                "score": 30
            },
            "second": {
                "name": "herbbb",
                "score": 30
            },
            "third": {
                "name": "megaman1",
                "score": 30
            }
        }),
        new LeaderboardDayBase(120, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:255",
            "day": 255,
            "first": {
                "name": "Barnot",
                "score": 28
            },
            "second": {
                "name": "caveiras",
                "score": 28
            },
            "third": {
                "name": "MuffinSamurai",
                "score": 28
            }
        }),
        new LeaderboardDayBase(121, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:254",
            "day": 254,
            "first": {
                "name": "skenderb3u",
                "score": 25
            },
            "second": {
                "name": "FrozenMaze",
                "score": 25
            },
            "third": {
                "name": "kian_cline",
                "score": 25
            }
        }),
        new LeaderboardDayBase(122, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:253",
            "day": 253,
            "first": {
                "name": "yuguito",
                "score": 22
            },
            "second": {
                "name": "Witt187",
                "score": 22
            },
            "third": {
                "name": "Outdated",
                "score": 22
            }
        }),
        new LeaderboardDayBase(123, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:252",
            "day": 252,
            "first": {
                "name": "Chel0vek",
                "score": 19
            },
            "second": {
                "name": "jojamsjim",
                "score": 19
            },
            "third": {
                "name": "nop_kcoc",
                "score": 19
            }
        }),
        new LeaderboardDayBase(124, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:251",
            "day": 251,
            "first": {
                "name": "Chel0vek",
                "score": 16
            },
            "second": {
                "name": "yuguito",
                "score": 16
            },
            "third": {
                "name": "Pum1",
                "score": 16
            }
        }),
        new LeaderboardDayBase(125, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:250",
            "day": 250,
            "first": {
                "name": "narOooOo",
                "score": 13
            },
            "second": {
                "name": "grimmdus",
                "score": 13
            },
            "third": {
                "name": "gn0S",
                "score": 13
            }
        }),
        new LeaderboardDayBase(126, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:249",
            "day": 249,
            "first": {
                "name": "Chel0vek",
                "score": 10
            },
            "second": {
                "name": "AldSiGnS",
                "score": 10
            },
            "third": {
                "name": "roke91",
                "score": 10
            }
        }),
        new LeaderboardDayBase(127, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:248",
            "day": 248,
            "first": {
                "name": "LJsmurf",
                "score": 7
            },
            "second": {
                "name": "nicebutt",
                "score": 7
            },
            "third": {
                "name": "Elatusapu",
                "score": 7
            }
        }),
        new LeaderboardDayBase(128, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:247",
            "day": 247,
            "first": {
                "name": "WoolsyPC1",
                "score": 4
            },
            "second": {
                "name": "4doors",
                "score": 4
            },
            "third": {
                "name": "nonapple7",
                "score": 4
            }
        }),
        new LeaderboardDayBase(129, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:246",
            "day": 246,
            "first": {
                "name": "Buttsaggington3",
                "score": 86
            },
            "second": {
                "name": "XxamberxX",
                "score": 86
            },
            "third": {
                "name": "everybod",
                "score": 86
            }
        }),
        new LeaderboardDayBase(130, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:245",
            "day": 245,
            "first": {
                "name": "elswyen",
                "score": 84
            },
            "second": {
                "name": "Solasia",
                "score": 84
            },
            "third": {
                "name": "gn0S",
                "score": 84
            }
        }),
        new LeaderboardDayBase(131, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:244",
            "day": 244,
            "first": {
                "name": "BlooMune",
                "score": 82
            },
            "second": {
                "name": "yuguito",
                "score": 82
            },
            "third": {
                "name": "Nhope",
                "score": 82
            }
        }),
        new LeaderboardDayBase(132, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:243",
            "day": 243,
            "first": {
                "name": "roke91",
                "score": 79
            },
            "second": {
                "name": "XxamberxX",
                "score": 79
            },
            "third": {
                "name": "Solasia",
                "score": 79
            }
        }),
        new LeaderboardDayBase(133, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:242",
            "day": 242,
            "first": {
                "name": "Buttsaggington3",
                "score": 77
            },
            "second": {
                "name": "skenderb3u",
                "score": 77
            },
            "third": {
                "name": "kian_cline",
                "score": 77
            }
        }),
        new LeaderboardDayBase(134, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:241",
            "day": 241,
            "first": {
                "name": "caveiras",
                "score": 75
            },
            "second": {
                "name": "CutieBee01",
                "score": 75
            },
            "third": {
                "name": "Tululaboo",
                "score": 75
            }
        }),
        new LeaderboardDayBase(135, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:240",
            "day": 240,
            "first": {
                "name": "AldSiGnS",
                "score": 72
            },
            "second": {
                "name": "XxamberxX",
                "score": 72
            },
            "third": {
                "name": "4doors",
                "score": 72
            }
        }),
        new LeaderboardDayBase(136, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:239",
            "day": 239,
            "first": {
                "name": "herbbb",
                "score": 70
            },
            "second": {
                "name": "roke91",
                "score": 70
            },
            "third": {
                "name": "paulette1",
                "score": 70
            }
        }),
        new LeaderboardDayBase(137, <LeaderboardDayModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:238",
            "day": 238,
            "first": {
                "name": "bananafoot",
                "score": 68
            },
            "second": {
                "name": "nyanbinarys",
                "score": 68
            },
            "third": {
                "name": "Gonjathegray",
                "score": 68
            }
        }),
        new LeaderboardDayBase(138, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:304",
            "day": 304,
            "first": {
                "name": "kynta",
                "score": 67
            },
            "second": {
                "name": "Kharzark",
                "score": 62
            },
            "third": {
                "name": "Polarthief",
                "score": 61
            }
        }),
        new LeaderboardDayBase(139, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:303",
            "day": 303,
            "first": {
                "name": "kynta",
                "score": 54
            },
            "second": {
                "name": "Recursively",
                "score": 53
            },
            "third": {
                "name": "Mijolnir",
                "score": 51
            }
        }),
        new LeaderboardDayBase(140, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:302",
            "day": 302,
            "first": {
                "name": "Recursively",
                "score": 48
            },
            "second": {
                "name": "Lucyler",
                "score": 47
            },
            "third": {
                "name": "Polarthief",
                "score": 44
            }
        }),
        new LeaderboardDayBase(141, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:301",
            "day": 301,
            "first": {
                "name": "Lucyler",
                "score": 38
            },
            "second": {
                "name": "Polarthief",
                "score": 35
            },
            "third": {
                "name": "DoggoYT",
                "score": 31
            }
        }),
        new LeaderboardDayBase(142, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:299",
            "day": 299,
            "first": {
                "name": "Synthmind",
                "score": 600
            },
            "second": {
                "name": "TamasanZZ",
                "score": 596
            },
            "third": {
                "name": "zerog2",
                "score": 590
            }
        }),
        new LeaderboardDayBase(143, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:298",
            "day": 298,
            "first": {
                "name": "TamasanZZ",
                "score": 584
            },
            "second": {
                "name": "Synthmind",
                "score": 580
            },
            "third": {
                "name": "zerog2",
                "score": 574
            }
        }),
        new LeaderboardDayBase(144, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:297",
            "day": 297,
            "first": {
                "name": "TamasanZZ",
                "score": 573
            },
            "second": {
                "name": "zerog2",
                "score": 565
            },
            "third": {
                "name": "Lazzii",
                "score": 558
            }
        }),
        new LeaderboardDayBase(145, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:296",
            "day": 296,
            "first": {
                "name": "TamasanZZ",
                "score": 558
            },
            "second": {
                "name": "zerog2",
                "score": 558
            },
            "third": {
                "name": "Synthmind",
                "score": 545
            }
        }),
        new LeaderboardDayBase(146, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:295",
            "day": 295,
            "first": {
                "name": "TamasanZZ",
                "score": 547
            },
            "second": {
                "name": "Synthmind",
                "score": 543
            },
            "third": {
                "name": "Lazzii",
                "score": 532
            }
        }),
        new LeaderboardDayBase(147, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:294",
            "day": 294,
            "first": {
                "name": "TamasanZZ",
                "score": 538
            },
            "second": {
                "name": "Synthmind",
                "score": 535
            },
            "third": {
                "name": "Lazzii",
                "score": 521
            }
        }),
        new LeaderboardDayBase(148, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:293",
            "day": 293,
            "first": {
                "name": "TamasanZZ",
                "score": 530
            },
            "second": {
                "name": "Synthmind",
                "score": 529
            },
            "third": {
                "name": "Lazzii",
                "score": 511
            }
        }),
        new LeaderboardDayBase(149, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:292",
            "day": 292,
            "first": {
                "name": "Synthmind",
                "score": 522
            },
            "second": {
                "name": "TamasanZZ",
                "score": 520
            },
            "third": {
                "name": "Lazzii",
                "score": 499
            }
        }),
        new LeaderboardDayBase(150, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:291",
            "day": 291,
            "first": {
                "name": "TamasanZZ",
                "score": 512
            },
            "second": {
                "name": "Synthmind",
                "score": 510
            },
            "third": {
                "name": "Lazzii",
                "score": 490
            }
        }),
        new LeaderboardDayBase(151, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:290",
            "day": 290,
            "first": {
                "name": "TamasanZZ",
                "score": 504
            },
            "second": {
                "name": "Lazzii",
                "score": 482
            },
            "third": {
                "name": "Synthmind",
                "score": 473
            }
        }),
        new LeaderboardDayBase(152, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:289",
            "day": 289,
            "first": {
                "name": "TamasanZZ",
                "score": 489
            },
            "second": {
                "name": "Synthmind",
                "score": 469
            },
            "third": {
                "name": "Lazzii",
                "score": 461
            }
        }),
        new LeaderboardDayBase(153, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:288",
            "day": 288,
            "first": {
                "name": "TamasanZZ",
                "score": 479
            },
            "second": {
                "name": "Synthmind",
                "score": 456
            },
            "third": {
                "name": "silkk117",
                "score": 452
            }
        }),
        new LeaderboardDayBase(154, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:287",
            "day": 287,
            "first": {
                "name": "TamasanZZ",
                "score": 474
            },
            "second": {
                "name": "Synthmind",
                "score": 447
            },
            "third": {
                "name": "aff",
                "score": 438
            }
        }),
        new LeaderboardDayBase(155, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:286",
            "day": 286,
            "first": {
                "name": "TamasanZZ",
                "score": 462
            },
            "second": {
                "name": "Synthmind",
                "score": 433
            },
            "third": {
                "name": "aff",
                "score": 430
            }
        }),
        new LeaderboardDayBase(156, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:285",
            "day": 285,
            "first": {
                "name": "TamasanZZ",
                "score": 450
            },
            "second": {
                "name": "Scotchz",
                "score": 418
            },
            "third": {
                "name": "Pokemonbobby",
                "score": 416
            }
        }),
        new LeaderboardDayBase(157, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:284",
            "day": 284,
            "first": {
                "name": "TamasanZZ",
                "score": 436
            },
            "second": {
                "name": "Pokemonbobby",
                "score": 408
            },
            "third": {
                "name": "Scotchz",
                "score": 407
            }
        }),
        new LeaderboardDayBase(158, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:283",
            "day": 283,
            "first": {
                "name": "TamasanZZ",
                "score": 430
            },
            "second": {
                "name": "Scotchz",
                "score": 403
            },
            "third": {
                "name": "Pokemonbobby",
                "score": 399
            }
        }),
        new LeaderboardDayBase(159, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:282",
            "day": 282,
            "first": {
                "name": "TamasanZZ",
                "score": 403
            },
            "second": {
                "name": "Pokemonbobby",
                "score": 394
            },
            "third": {
                "name": "silkk117",
                "score": 391
            }
        }),
        new LeaderboardDayBase(160, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:281",
            "day": 281,
            "first": {
                "name": "Pokemonbobby",
                "score": 385
            },
            "second": {
                "name": "TamasanZZ",
                "score": 379
            },
            "third": {
                "name": "aff",
                "score": 376
            }
        }),
        new LeaderboardDayBase(161, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:280",
            "day": 280,
            "first": {
                "name": "Pokemonbobby",
                "score": 383
            },
            "second": {
                "name": "silkk117",
                "score": 364
            },
            "third": {
                "name": "SaltyTussle",
                "score": 364
            }
        }),
        new LeaderboardDayBase(162, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:279",
            "day": 279,
            "first": {
                "name": "Pokemonbobby",
                "score": 375
            },
            "second": {
                "name": "SaltyTussle",
                "score": 359
            },
            "third": {
                "name": "silkk117",
                "score": 358
            }
        }),
        new LeaderboardDayBase(163, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:278",
            "day": 278,
            "first": {
                "name": "Pokemonbobby",
                "score": 371
            },
            "second": {
                "name": "SaltyTussle",
                "score": 355
            },
            "third": {
                "name": "TamasanZZ",
                "score": 347
            }
        }),
        new LeaderboardDayBase(164, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:277",
            "day": 277,
            "first": {
                "name": "Pokemonbobby",
                "score": 359
            },
            "second": {
                "name": "SaltyTussle",
                "score": 350
            },
            "third": {
                "name": "silkk117",
                "score": 338
            }
        }),
        new LeaderboardDayBase(165, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:276",
            "day": 276,
            "first": {
                "name": "Pokemonbobby",
                "score": 352
            },
            "second": {
                "name": "SaltyTussle",
                "score": 341
            },
            "third": {
                "name": "silkk117",
                "score": 327
            }
        }),
        new LeaderboardDayBase(166, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:275",
            "day": 275,
            "first": {
                "name": "SaltyTussle",
                "score": 337
            },
            "second": {
                "name": "Pokemonbobby",
                "score": 335
            },
            "third": {
                "name": "silkk117",
                "score": 320
            }
        }),
        new LeaderboardDayBase(167, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:274",
            "day": 274,
            "first": {
                "name": "Pokemonbobby",
                "score": 330
            },
            "second": {
                "name": "SaltyTussle",
                "score": 329
            },
            "third": {
                "name": "silkk117",
                "score": 306
            }
        }),
        new LeaderboardDayBase(168, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:273",
            "day": 273,
            "first": {
                "name": "Pokemonbobby",
                "score": 322
            },
            "second": {
                "name": "SaltyTussle",
                "score": 319
            },
            "third": {
                "name": "silkk117",
                "score": 295
            }
        }),
        new LeaderboardDayBase(169, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:272",
            "day": 272,
            "first": {
                "name": "Pokemonbobby",
                "score": 313
            },
            "second": {
                "name": "SaltyTussle",
                "score": 308
            },
            "third": {
                "name": "sya321",
                "score": 283
            }
        }),
        new LeaderboardDayBase(170, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:271",
            "day": 271,
            "first": {
                "name": "Pokemonbobby",
                "score": 304
            },
            "second": {
                "name": "SaltyTussle",
                "score": 291
            },
            "third": {
                "name": "42069094949094",
                "score": 277
            }
        }),
        new LeaderboardDayBase(171, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:270",
            "day": 270,
            "first": {
                "name": "Pokemonbobby",
                "score": 300
            },
            "second": {
                "name": "SaltyTussle",
                "score": 275
            },
            "third": {
                "name": "aspectodovazi0",
                "score": 269
            }
        }),
        new LeaderboardDayBase(172, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:269",
            "day": 269,
            "first": {
                "name": "Pokemonbobby",
                "score": 290
            },
            "second": {
                "name": "SaltyTussle",
                "score": 266
            },
            "third": {
                "name": "42069094949094",
                "score": 258
            }
        }),
        new LeaderboardDayBase(173, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:268",
            "day": 268,
            "first": {
                "name": "Pokemonbobby",
                "score": 275
            },
            "second": {
                "name": "42069094949094",
                "score": 251
            },
            "third": {
                "name": "babybell",
                "score": 246
            }
        }),
        new LeaderboardDayBase(174, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:267",
            "day": 267,
            "first": {
                "name": "Pokemonbobby",
                "score": 252
            },
            "second": {
                "name": "babybell",
                "score": 240
            },
            "third": {
                "name": "ralBlaster",
                "score": 239
            }
        }),
        new LeaderboardDayBase(175, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:266",
            "day": 266,
            "first": {
                "name": "Pokemonbobby",
                "score": 233
            },
            "second": {
                "name": "SaltyTussle",
                "score": 231
            },
            "third": {
                "name": "ralBlaster",
                "score": 230
            }
        }),
        new LeaderboardDayBase(176, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:265",
            "day": 265,
            "first": {
                "name": "Pokemonbobby",
                "score": 225
            },
            "second": {
                "name": "ralBlaster",
                "score": 224
            },
            "third": {
                "name": "silkk117",
                "score": 221
            }
        }),
        new LeaderboardDayBase(177, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:264",
            "day": 264,
            "first": {
                "name": "Pokemonbobby",
                "score": 216
            },
            "second": {
                "name": "ralBlaster",
                "score": 212
            },
            "third": {
                "name": "babybell",
                "score": 212
            }
        }),
        new LeaderboardDayBase(178, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:263",
            "day": 263,
            "first": {
                "name": "ralBlaster",
                "score": 203
            },
            "second": {
                "name": "sya321",
                "score": 202
            },
            "third": {
                "name": "Kisox",
                "score": 200
            }
        }),
        new LeaderboardDayBase(179, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:262",
            "day": 262,
            "first": {
                "name": "sya321",
                "score": 194
            },
            "second": {
                "name": "silkk117",
                "score": 190
            },
            "third": {
                "name": "Xenavia",
                "score": 188
            }
        }),
        new LeaderboardDayBase(180, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:261",
            "day": 261,
            "first": {
                "name": "sya321",
                "score": 185
            },
            "second": {
                "name": "Xenavia",
                "score": 183
            },
            "third": {
                "name": "silkk117",
                "score": 181
            }
        }),
        new LeaderboardDayBase(181, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:260",
            "day": 260,
            "first": {
                "name": "sya321",
                "score": 176
            },
            "second": {
                "name": "silkk117",
                "score": 175
            },
            "third": {
                "name": "SaltyTussle",
                "score": 171
            }
        }),
        new LeaderboardDayBase(182, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:259",
            "day": 259,
            "first": {
                "name": "silkk117",
                "score": 170
            },
            "second": {
                "name": "SaltyTussle",
                "score": 166
            },
            "third": {
                "name": "sya321",
                "score": 164
            }
        }),
        new LeaderboardDayBase(183, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:258",
            "day": 258,
            "first": {
                "name": "silkk117",
                "score": 162
            },
            "second": {
                "name": "VikingMatu",
                "score": 157
            },
            "third": {
                "name": "ralBlaster",
                "score": 152
            }
        }),
        new LeaderboardDayBase(184, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:257",
            "day": 257,
            "first": {
                "name": "silkk117",
                "score": 156
            },
            "second": {
                "name": "SaltyTussle",
                "score": 147
            },
            "third": {
                "name": "VikingMatu",
                "score": 140
            }
        }),
        new LeaderboardDayBase(185, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:256",
            "day": 256,
            "first": {
                "name": "silkk117",
                "score": 139
            },
            "second": {
                "name": "SaltyTussle",
                "score": 137
            },
            "third": {
                "name": "VikingMatu",
                "score": 127
            }
        }),
        new LeaderboardDayBase(186, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:255",
            "day": 255,
            "first": {
                "name": "SaltyTussle",
                "score": 133
            },
            "second": {
                "name": "silkk117",
                "score": 129
            },
            "third": {
                "name": "VikingMatu",
                "score": 121
            }
        }),
        new LeaderboardDayBase(187, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:254",
            "day": 254,
            "first": {
                "name": "SaltyTussle",
                "score": 124
            },
            "second": {
                "name": "unknown111111",
                "score": 111
            },
            "third": {
                "name": "Deathfish",
                "score": 109
            }
        }),
        new LeaderboardDayBase(188, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:253",
            "day": 253,
            "first": {
                "name": "SaltyTussle",
                "score": 118
            },
            "second": {
                "name": "unknown111111",
                "score": 101
            },
            "third": {
                "name": "YungEBT",
                "score": 96
            }
        }),
        new LeaderboardDayBase(189, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:252",
            "day": 252,
            "first": {
                "name": "SaltyTussle",
                "score": 104
            },
            "second": {
                "name": "unknown111111",
                "score": 93
            },
            "third": {
                "name": "havia",
                "score": 89
            }
        }),
        new LeaderboardDayBase(190, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:251",
            "day": 251,
            "first": {
                "name": "SaltyTussle",
                "score": 95
            },
            "second": {
                "name": "MagiSchle",
                "score": 75
            },
            "third": {
                "name": "lil_losty",
                "score": 72
            }
        }),
        new LeaderboardDayBase(191, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:250",
            "day": 250,
            "first": {
                "name": "lil_losty",
                "score": 65
            },
            "second": {
                "name": "VikingMatu",
                "score": 63
            },
            "third": {
                "name": "unknown111111",
                "score": 62
            }
        }),
        new LeaderboardDayBase(192, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:249",
            "day": 249,
            "first": {
                "name": "lil_losty",
                "score": 57
            },
            "second": {
                "name": "unknown111111",
                "score": 53
            },
            "third": {
                "name": "snartdonyx",
                "score": 52
            }
        }),
        new LeaderboardDayBase(193, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:248",
            "day": 248,
            "first": {
                "name": "snartdonyx",
                "score": 52
            },
            "second": {
                "name": "Applausey",
                "score": 46
            },
            "third": {
                "name": "Yuikiri",
                "score": 43
            }
        }),
        new LeaderboardDayBase(194, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:247",
            "day": 247,
            "first": {
                "name": "Applausey",
                "score": 42
            },
            "second": {
                "name": "dmagnuz777",
                "score": 35
            },
            "third": {
                "name": "Yuikiri",
                "score": 32
            }
        }),
        new LeaderboardDayBase(195, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:246",
            "day": 246,
            "first": {
                "name": "sewercookie",
                "score": 402
            },
            "second": {
                "name": "blue_gud",
                "score": 391
            },
            "third": {
                "name": "lil_losty",
                "score": 373
            }
        }),
        new LeaderboardDayBase(196, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:245",
            "day": 245,
            "first": {
                "name": "sewercookie",
                "score": 399
            },
            "second": {
                "name": "blue_gud",
                "score": 381
            },
            "third": {
                "name": "lil_losty",
                "score": 343
            }
        }),
        new LeaderboardDayBase(197, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:244",
            "day": 244,
            "first": {
                "name": "sewercookie",
                "score": 387
            },
            "second": {
                "name": "blue_gud",
                "score": 375
            },
            "third": {
                "name": "lil_losty",
                "score": 341
            }
        }),
        new LeaderboardDayBase(198, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:243",
            "day": 243,
            "first": {
                "name": "blue_gud",
                "score": 363
            },
            "second": {
                "name": "sewercookie",
                "score": 362
            },
            "third": {
                "name": "NeverWipes",
                "score": 326
            }
        }),
        new LeaderboardDayBase(199, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:242",
            "day": 242,
            "first": {
                "name": "blue_gud",
                "score": 359
            },
            "second": {
                "name": "sewercookie",
                "score": 344
            },
            "third": {
                "name": "NeverWipes",
                "score": 321
            }
        }),
        new LeaderboardDayBase(200, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:241",
            "day": 241,
            "first": {
                "name": "blue_gud",
                "score": 334
            },
            "second": {
                "name": "sewercookie",
                "score": 331
            },
            "third": {
                "name": "NeverWipes",
                "score": 317
            }
        }),
        new LeaderboardDayBase(201, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:240",
            "day": 240,
            "first": {
                "name": "sewercookie",
                "score": 320
            },
            "second": {
                "name": "blue_gud",
                "score": 319
            },
            "third": {
                "name": "NeverWipes",
                "score": 310
            }
        }),
        new LeaderboardDayBase(202, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:239",
            "day": 239,
            "first": {
                "name": "blue_gud",
                "score": 310
            },
            "second": {
                "name": "sewercookie",
                "score": 309
            },
            "third": {
                "name": "PLAYERXIV",
                "score": 294
            }
        }),
        new LeaderboardDayBase(203, <LeaderboardDayModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:238",
            "day": 238,
            "first": {
                "name": "sewercookie",
                "score": 302
            },
            "second": {
                "name": "PLAYERXIV",
                "score": 288
            },
            "third": {
                "name": "blue_gud",
                "score": 288
            }
        })    
]
}

import { LeaderboardPlayerModel } from '../model/leaderboardPlayerModel';

export class LeaderboardPlayerBase { constructor(public index: number, public data: LeaderboardPlayerModel) { } }



export const initLeaderboardPlayerRepo = () => {
    return [    
        new LeaderboardPlayerBase(0, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:OneNonly",
            "name": "OneNonly",
            "placed": 6,
            "best": 1,
            "firsts": 3,
            "topScore": 87
        }),
        new LeaderboardPlayerBase(1, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:ZildaXwar",
            "name": "ZildaXwar",
            "placed": 5,
            "best": 1,
            "firsts": 2,
            "topScore": 87
        }),
        new LeaderboardPlayerBase(2, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:Coedry",
            "name": "Coedry",
            "placed": 4,
            "best": 1,
            "firsts": 1,
            "topScore": 87
        }),
        new LeaderboardPlayerBase(3, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:F1N4L_8",
            "name": "F1N4L_8",
            "placed": 3,
            "best": 1,
            "firsts": 1,
            "topScore": 88
        }),
        new LeaderboardPlayerBase(4, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:Hotair",
            "name": "Hotair",
            "placed": 3,
            "best": 1,
            "firsts": 1,
            "topScore": 90
        }),
        new LeaderboardPlayerBase(5, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:NeverWipes",
            "name": "NeverWipes",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 88
        }),
        new LeaderboardPlayerBase(6, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:TheReturnedxD",
            "name": "TheReturnedxD",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 89
        }),
        new LeaderboardPlayerBase(7, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:Cassarcy1",
            "name": "Cassarcy1",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 89
        }),
        new LeaderboardPlayerBase(8, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:Halidis",
            "name": "Halidis",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 86
        }),
        new LeaderboardPlayerBase(9, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:Xenavia",
            "name": "Xenavia",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 86
        }),
        new LeaderboardPlayerBase(10, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:Amemir",
            "name": "Amemir",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 88
        }),
        new LeaderboardPlayerBase(11, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:ryujinsan",
            "name": "ryujinsan",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 91
        }),
        new LeaderboardPlayerBase(12, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:DandyDinkleber",
            "name": "DandyDinkleber",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 87
        }),
        new LeaderboardPlayerBase(13, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:SupaKamiGuru",
            "name": "SupaKamiGuru",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 87
        }),
        new LeaderboardPlayerBase(14, <LeaderboardPlayerModel>{
            "board": "R0",
            "boardName": "Beginner Raid",
            "slot": "R0:naughtgawd",
            "name": "naughtgawd",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 86
        }),
        new LeaderboardPlayerBase(15, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:ZunoEins",
            "name": "ZunoEins",
            "placed": 7,
            "best": 1,
            "firsts": 5,
            "topScore": 70
        }),
        new LeaderboardPlayerBase(16, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:MinervaSeer",
            "name": "MinervaSeer",
            "placed": 4,
            "best": 1,
            "firsts": 4,
            "topScore": 74
        }),
        new LeaderboardPlayerBase(17, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:natru",
            "name": "natru",
            "placed": 3,
            "best": 1,
            "firsts": 1,
            "topScore": 70
        }),
        new LeaderboardPlayerBase(18, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:Adorinuk",
            "name": "Adorinuk",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 69
        }),
        new LeaderboardPlayerBase(19, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:Scamall",
            "name": "Scamall",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 70
        }),
        new LeaderboardPlayerBase(20, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:LordOEternia",
            "name": "LordOEternia",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 71
        }),
        new LeaderboardPlayerBase(21, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:MrSnuggles13",
            "name": "MrSnuggles13",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 70
        }),
        new LeaderboardPlayerBase(22, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:lmadnessl",
            "name": "lmadnessl",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 72
        }),
        new LeaderboardPlayerBase(23, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:Sinnol_Damson",
            "name": "Sinnol_Damson",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 72
        }),
        new LeaderboardPlayerBase(24, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:Rendusk",
            "name": "Rendusk",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 72
        }),
        new LeaderboardPlayerBase(25, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:lordfontes",
            "name": "lordfontes",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 71
        }),
        new LeaderboardPlayerBase(26, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:CarryForMoney",
            "name": "CarryForMoney",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 69
        }),
        new LeaderboardPlayerBase(27, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:Gofofo",
            "name": "Gofofo",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 69
        }),
        new LeaderboardPlayerBase(28, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:Pokemonbobby",
            "name": "Pokemonbobby",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 69
        }),
        new LeaderboardPlayerBase(29, <LeaderboardPlayerModel>{
            "board": "R1",
            "boardName": "Veteran Raid",
            "slot": "R1:xdead1yx",
            "name": "xdead1yx",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 68
        }),
        new LeaderboardPlayerBase(30, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:ARISEHUNT",
            "name": "ARISEHUNT",
            "placed": 3,
            "best": 1,
            "firsts": 1,
            "topScore": 24
        }),
        new LeaderboardPlayerBase(31, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:Jakesimpleton",
            "name": "Jakesimpleton",
            "placed": 3,
            "best": 1,
            "firsts": 1,
            "topScore": 22
        }),
        new LeaderboardPlayerBase(32, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:iiii456456",
            "name": "iiii456456",
            "placed": 3,
            "best": 1,
            "firsts": 1,
            "topScore": 26
        }),
        new LeaderboardPlayerBase(33, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:Takasugo",
            "name": "Takasugo",
            "placed": 2,
            "best": 1,
            "firsts": 2,
            "topScore": 27
        }),
        new LeaderboardPlayerBase(34, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:Tyjan",
            "name": "Tyjan",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 35
        }),
        new LeaderboardPlayerBase(35, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:nitoiuregele",
            "name": "nitoiuregele",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 20
        }),
        new LeaderboardPlayerBase(36, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:lil_losty",
            "name": "lil_losty",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 19
        }),
        new LeaderboardPlayerBase(37, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:pdtin",
            "name": "pdtin",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 31
        }),
        new LeaderboardPlayerBase(38, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:Ximzedo",
            "name": "Ximzedo",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 35
        }),
        new LeaderboardPlayerBase(39, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:Feetsimp",
            "name": "Feetsimp",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 21
        }),
        new LeaderboardPlayerBase(40, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:Insaneoo",
            "name": "Insaneoo",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 25
        }),
        new LeaderboardPlayerBase(41, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:PitBorn",
            "name": "PitBorn",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 31
        }),
        new LeaderboardPlayerBase(42, <LeaderboardPlayerModel>{
            "board": "R2",
            "boardName": "Nightmare Raid",
            "slot": "R2:PowerOnline",
            "name": "PowerOnline",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 18
        }),
        new LeaderboardPlayerBase(43, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Chauntea666",
            "name": "Chauntea666",
            "placed": 9,
            "best": 1,
            "firsts": 2,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(44, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Rehummir",
            "name": "Rehummir",
            "placed": 8,
            "best": 1,
            "firsts": 3,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(45, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:heyoooooooooo",
            "name": "heyoooooooooo",
            "placed": 7,
            "best": 1,
            "firsts": 6,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(46, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:YinYang1357",
            "name": "YinYang1357",
            "placed": 6,
            "best": 1,
            "firsts": 3,
            "topScore": 8
        }),
        new LeaderboardPlayerBase(47, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:ps1x",
            "name": "ps1x",
            "placed": 6,
            "best": 1,
            "firsts": 2,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(48, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Faeturim",
            "name": "Faeturim",
            "placed": 5,
            "best": 1,
            "firsts": 2,
            "topScore": 6
        }),
        new LeaderboardPlayerBase(49, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Objekt_01",
            "name": "Objekt_01",
            "placed": 5,
            "best": 1,
            "firsts": 1,
            "topScore": 9
        }),
        new LeaderboardPlayerBase(50, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:gotica_cansada",
            "name": "gotica_cansada",
            "placed": 5,
            "best": 1,
            "firsts": 2,
            "topScore": 14
        }),
        new LeaderboardPlayerBase(51, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:bigdamageee",
            "name": "bigdamageee",
            "placed": 4,
            "best": 1,
            "firsts": 4,
            "topScore": 12
        }),
        new LeaderboardPlayerBase(52, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:t4v1nho",
            "name": "t4v1nho",
            "placed": 4,
            "best": 1,
            "firsts": 1,
            "topScore": 15
        }),
        new LeaderboardPlayerBase(53, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:bigweebie",
            "name": "bigweebie",
            "placed": 3,
            "best": 1,
            "firsts": 3,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(54, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:jbekilla007",
            "name": "jbekilla007",
            "placed": 3,
            "best": 1,
            "firsts": 3,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(55, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Livingstone69",
            "name": "Livingstone69",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 14
        }),
        new LeaderboardPlayerBase(56, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:loeZnat",
            "name": "loeZnat",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 14
        }),
        new LeaderboardPlayerBase(57, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Hulk0001",
            "name": "Hulk0001",
            "placed": 2,
            "best": 1,
            "firsts": 2,
            "topScore": 14
        }),
        new LeaderboardPlayerBase(58, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:NoobmasterNr1",
            "name": "NoobmasterNr1",
            "placed": 2,
            "best": 1,
            "firsts": 2,
            "topScore": 9
        }),
        new LeaderboardPlayerBase(59, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:bBobstilltry",
            "name": "bBobstilltry",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 14
        }),
        new LeaderboardPlayerBase(60, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:serbalt",
            "name": "serbalt",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 4
        }),
        new LeaderboardPlayerBase(61, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:star_scorcher",
            "name": "star_scorcher",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 8
        }),
        new LeaderboardPlayerBase(62, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:AxCAries",
            "name": "AxCAries",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 11
        }),
        new LeaderboardPlayerBase(63, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Chick3n_ch1cken",
            "name": "Chick3n_ch1cken",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 15
        }),
        new LeaderboardPlayerBase(64, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Olivercloson",
            "name": "Olivercloson",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 6
        }),
        new LeaderboardPlayerBase(65, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Rick248",
            "name": "Rick248",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 11
        }),
        new LeaderboardPlayerBase(66, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Zenos0",
            "name": "Zenos0",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(67, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Nerubios",
            "name": "Nerubios",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(68, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:WoolsyPC1",
            "name": "WoolsyPC1",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(69, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:cryoshell",
            "name": "cryoshell",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(70, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:szillaz",
            "name": "szillaz",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 2
        }),
        new LeaderboardPlayerBase(71, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:OrangeSnipe",
            "name": "OrangeSnipe",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 15
        }),
        new LeaderboardPlayerBase(72, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:thataintme",
            "name": "thataintme",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 14
        }),
        new LeaderboardPlayerBase(73, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:GrumpiestHippo",
            "name": "GrumpiestHippo",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 1
        }),
        new LeaderboardPlayerBase(74, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:N0TH1N9",
            "name": "N0TH1N9",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 8
        }),
        new LeaderboardPlayerBase(75, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:awee_wastaken",
            "name": "awee_wastaken",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 1
        }),
        new LeaderboardPlayerBase(76, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:vratth",
            "name": "vratth",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 12
        }),
        new LeaderboardPlayerBase(77, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Aelyni",
            "name": "Aelyni",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 11
        }),
        new LeaderboardPlayerBase(78, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:AlThane",
            "name": "AlThane",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 1
        }),
        new LeaderboardPlayerBase(79, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:BraveDude8",
            "name": "BraveDude8",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 14
        }),
        new LeaderboardPlayerBase(80, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Bubonaut",
            "name": "Bubonaut",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 1
        }),
        new LeaderboardPlayerBase(81, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Buttsaggington3",
            "name": "Buttsaggington3",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 0
        }),
        new LeaderboardPlayerBase(82, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:DameH9",
            "name": "DameH9",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 14
        }),
        new LeaderboardPlayerBase(83, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Epic69xd",
            "name": "Epic69xd",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 5
        }),
        new LeaderboardPlayerBase(84, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Fredmzd",
            "name": "Fredmzd",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 15
        }),
        new LeaderboardPlayerBase(85, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Hjelmansson1",
            "name": "Hjelmansson1",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 3
        }),
        new LeaderboardPlayerBase(86, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Holyoke",
            "name": "Holyoke",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(87, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Jackthehat77",
            "name": "Jackthehat77",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 4
        }),
        new LeaderboardPlayerBase(88, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Katalunia",
            "name": "Katalunia",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 0
        }),
        new LeaderboardPlayerBase(89, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Shriyk",
            "name": "Shriyk",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 10
        }),
        new LeaderboardPlayerBase(90, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:Stardust007",
            "name": "Stardust007",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 13
        }),
        new LeaderboardPlayerBase(91, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:eobuns",
            "name": "eobuns",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 6
        }),
        new LeaderboardPlayerBase(92, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:ferE1111",
            "name": "ferE1111",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 8
        }),
        new LeaderboardPlayerBase(93, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:kirishimas",
            "name": "kirishimas",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 10
        }),
        new LeaderboardPlayerBase(94, <LeaderboardPlayerModel>{
            "board": "T0",
            "boardName": "Bronze",
            "slot": "T0:shadow_thelord",
            "name": "shadow_thelord",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 7
        }),
        new LeaderboardPlayerBase(95, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:nicebutt",
            "name": "nicebutt",
            "placed": 7,
            "best": 1,
            "firsts": 5,
            "topScore": 101
        }),
        new LeaderboardPlayerBase(96, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:yuguito",
            "name": "yuguito",
            "placed": 7,
            "best": 1,
            "firsts": 3,
            "topScore": 108
        }),
        new LeaderboardPlayerBase(97, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Yanzini",
            "name": "Yanzini",
            "placed": 7,
            "best": 2,
            "firsts": 0,
            "topScore": 107
        }),
        new LeaderboardPlayerBase(98, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:gn0S",
            "name": "gn0S",
            "placed": 7,
            "best": 2,
            "firsts": 0,
            "topScore": 109
        }),
        new LeaderboardPlayerBase(99, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Cidna",
            "name": "Cidna",
            "placed": 6,
            "best": 1,
            "firsts": 5,
            "topScore": 102
        }),
        new LeaderboardPlayerBase(100, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:elizoas",
            "name": "elizoas",
            "placed": 6,
            "best": 1,
            "firsts": 4,
            "topScore": 111
        }),
        new LeaderboardPlayerBase(101, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:roke91",
            "name": "roke91",
            "placed": 6,
            "best": 1,
            "firsts": 1,
            "topScore": 100
        }),
        new LeaderboardPlayerBase(102, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:AldSiGnS",
            "name": "AldSiGnS",
            "placed": 5,
            "best": 1,
            "firsts": 2,
            "topScore": 98
        }),
        new LeaderboardPlayerBase(103, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Eksus",
            "name": "Eksus",
            "placed": 5,
            "best": 1,
            "firsts": 1,
            "topScore": 95
        }),
        new LeaderboardPlayerBase(104, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:herbbb",
            "name": "herbbb",
            "placed": 5,
            "best": 1,
            "firsts": 3,
            "topScore": 94
        }),
        new LeaderboardPlayerBase(105, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:jurti",
            "name": "jurti",
            "placed": 5,
            "best": 1,
            "firsts": 3,
            "topScore": 111
        }),
        new LeaderboardPlayerBase(106, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:XxamberxX",
            "name": "XxamberxX",
            "placed": 5,
            "best": 2,
            "firsts": 0,
            "topScore": 89
        }),
        new LeaderboardPlayerBase(107, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:BlooMune",
            "name": "BlooMune",
            "placed": 4,
            "best": 1,
            "firsts": 2,
            "topScore": 82
        }),
        new LeaderboardPlayerBase(108, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Buttsaggington3",
            "name": "Buttsaggington3",
            "placed": 4,
            "best": 1,
            "firsts": 4,
            "topScore": 86
        }),
        new LeaderboardPlayerBase(109, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Chel0vek",
            "name": "Chel0vek",
            "placed": 4,
            "best": 1,
            "firsts": 4,
            "topScore": 48
        }),
        new LeaderboardPlayerBase(110, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:CrowofJudgememt",
            "name": "CrowofJudgememt",
            "placed": 4,
            "best": 1,
            "firsts": 1,
            "topScore": 108
        }),
        new LeaderboardPlayerBase(111, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:CutieBee01",
            "name": "CutieBee01",
            "placed": 4,
            "best": 1,
            "firsts": 1,
            "topScore": 97
        }),
        new LeaderboardPlayerBase(112, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Molliz",
            "name": "Molliz",
            "placed": 4,
            "best": 1,
            "firsts": 1,
            "topScore": 86
        }),
        new LeaderboardPlayerBase(113, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Pum1",
            "name": "Pum1",
            "placed": 4,
            "best": 1,
            "firsts": 1,
            "topScore": 107
        }),
        new LeaderboardPlayerBase(114, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:kian_cline",
            "name": "kian_cline",
            "placed": 4,
            "best": 1,
            "firsts": 1,
            "topScore": 77
        }),
        new LeaderboardPlayerBase(115, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:narOooOo",
            "name": "narOooOo",
            "placed": 4,
            "best": 1,
            "firsts": 1,
            "topScore": 77
        }),
        new LeaderboardPlayerBase(116, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:skenderb3u",
            "name": "skenderb3u",
            "placed": 4,
            "best": 1,
            "firsts": 3,
            "topScore": 90
        }),
        new LeaderboardPlayerBase(117, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Arak_Kayne",
            "name": "Arak_Kayne",
            "placed": 3,
            "best": 1,
            "firsts": 1,
            "topScore": 84
        }),
        new LeaderboardPlayerBase(118, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Barnot",
            "name": "Barnot",
            "placed": 3,
            "best": 1,
            "firsts": 1,
            "topScore": 75
        }),
        new LeaderboardPlayerBase(119, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Bjhop",
            "name": "Bjhop",
            "placed": 3,
            "best": 1,
            "firsts": 2,
            "topScore": 111
        }),
        new LeaderboardPlayerBase(120, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:LJsmurf",
            "name": "LJsmurf",
            "placed": 3,
            "best": 1,
            "firsts": 3,
            "topScore": 77
        }),
        new LeaderboardPlayerBase(121, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:elswyen",
            "name": "elswyen",
            "placed": 3,
            "best": 1,
            "firsts": 1,
            "topScore": 84
        }),
        new LeaderboardPlayerBase(122, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Dustreaper",
            "name": "Dustreaper",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 79
        }),
        new LeaderboardPlayerBase(123, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Solasia",
            "name": "Solasia",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 105
        }),
        new LeaderboardPlayerBase(124, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:grimmdus",
            "name": "grimmdus",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 53
        }),
        new LeaderboardPlayerBase(125, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Big_Carl",
            "name": "Big_Carl",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 109
        }),
        new LeaderboardPlayerBase(126, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:BuffJonas",
            "name": "BuffJonas",
            "placed": 2,
            "best": 1,
            "firsts": 2,
            "topScore": 101
        }),
        new LeaderboardPlayerBase(127, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Kazu218",
            "name": "Kazu218",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 98
        }),
        new LeaderboardPlayerBase(128, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Schmerzy",
            "name": "Schmerzy",
            "placed": 2,
            "best": 1,
            "firsts": 2,
            "topScore": 53
        }),
        new LeaderboardPlayerBase(129, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:caveiras",
            "name": "caveiras",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 75
        }),
        new LeaderboardPlayerBase(130, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:jesusapproves",
            "name": "jesusapproves",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 109
        }),
        new LeaderboardPlayerBase(131, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:4doors",
            "name": "4doors",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 72
        }),
        new LeaderboardPlayerBase(132, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:FlashMan17",
            "name": "FlashMan17",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 104
        }),
        new LeaderboardPlayerBase(133, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Smilehul",
            "name": "Smilehul",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 90
        }),
        new LeaderboardPlayerBase(134, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Tululaboo",
            "name": "Tululaboo",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 75
        }),
        new LeaderboardPlayerBase(135, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Witt187",
            "name": "Witt187",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 22
        }),
        new LeaderboardPlayerBase(136, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:jojamsjim",
            "name": "jojamsjim",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 46
        }),
        new LeaderboardPlayerBase(137, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:squib_dangus",
            "name": "squib_dangus",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 101
        }),
        new LeaderboardPlayerBase(138, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:MuffinSamurai",
            "name": "MuffinSamurai",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 28
        }),
        new LeaderboardPlayerBase(139, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Outdated",
            "name": "Outdated",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 71
        }),
        new LeaderboardPlayerBase(140, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:heatlegend",
            "name": "heatlegend",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 98
        }),
        new LeaderboardPlayerBase(141, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:nonapple7",
            "name": "nonapple7",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 61
        }),
        new LeaderboardPlayerBase(142, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:paulette1",
            "name": "paulette1",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 70
        }),
        new LeaderboardPlayerBase(143, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Goert",
            "name": "Goert",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 51
        }),
        new LeaderboardPlayerBase(144, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Katalunia",
            "name": "Katalunia",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 57
        }),
        new LeaderboardPlayerBase(145, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:WoolsyPC1",
            "name": "WoolsyPC1",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 4
        }),
        new LeaderboardPlayerBase(146, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:bananafoot",
            "name": "bananafoot",
            "placed": 1,
            "best": 1,
            "firsts": 1,
            "topScore": 68
        }),
        new LeaderboardPlayerBase(147, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:FrozenMaze",
            "name": "FrozenMaze",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 25
        }),
        new LeaderboardPlayerBase(148, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:KarlosEggos",
            "name": "KarlosEggos",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 102
        }),
        new LeaderboardPlayerBase(149, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:nyanbinarys",
            "name": "nyanbinarys",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 68
        }),
        new LeaderboardPlayerBase(150, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:rivenv1",
            "name": "rivenv1",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 71
        }),
        new LeaderboardPlayerBase(151, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:sans_foi_ni_loi",
            "name": "sans_foi_ni_loi",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 41
        }),
        new LeaderboardPlayerBase(152, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:DragonxReborn_x",
            "name": "DragonxReborn_x",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 38
        }),
        new LeaderboardPlayerBase(153, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Elatusapu",
            "name": "Elatusapu",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 7
        }),
        new LeaderboardPlayerBase(154, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Freymoon",
            "name": "Freymoon",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 105
        }),
        new LeaderboardPlayerBase(155, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Gonjathegray",
            "name": "Gonjathegray",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 68
        }),
        new LeaderboardPlayerBase(156, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Hakkree",
            "name": "Hakkree",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 87
        }),
        new LeaderboardPlayerBase(157, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:IIIGUMMYIII",
            "name": "IIIGUMMYIII",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 44
        }),
        new LeaderboardPlayerBase(158, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Kilorbine",
            "name": "Kilorbine",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 102
        }),
        new LeaderboardPlayerBase(159, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Nhope",
            "name": "Nhope",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 82
        }),
        new LeaderboardPlayerBase(160, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Rexious3",
            "name": "Rexious3",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 108
        }),
        new LeaderboardPlayerBase(161, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Shokp3",
            "name": "Shokp3",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 97
        }),
        new LeaderboardPlayerBase(162, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:Vlandalf",
            "name": "Vlandalf",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 92
        }),
        new LeaderboardPlayerBase(163, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:everybod",
            "name": "everybod",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 86
        }),
        new LeaderboardPlayerBase(164, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:iTrustx",
            "name": "iTrustx",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 51
        }),
        new LeaderboardPlayerBase(165, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:megaman1",
            "name": "megaman1",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 30
        }),
        new LeaderboardPlayerBase(166, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:nop_kcoc",
            "name": "nop_kcoc",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 19
        }),
        new LeaderboardPlayerBase(167, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:or3301",
            "name": "or3301",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 10
        }),
        new LeaderboardPlayerBase(168, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:stan23",
            "name": "stan23",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 7
        }),
        new LeaderboardPlayerBase(169, <LeaderboardPlayerModel>{
            "board": "T1",
            "boardName": "Silver",
            "slot": "T1:steamed_orange",
            "name": "steamed_orange",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 63
        }),
        new LeaderboardPlayerBase(170, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Pokemonbobby",
            "name": "Pokemonbobby",
            "placed": 22,
            "best": 1,
            "firsts": 17,
            "topScore": 416
        }),
        new LeaderboardPlayerBase(171, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:SaltyTussle",
            "name": "SaltyTussle",
            "placed": 22,
            "best": 1,
            "firsts": 6,
            "topScore": 364
        }),
        new LeaderboardPlayerBase(172, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:TamasanZZ",
            "name": "TamasanZZ",
            "placed": 20,
            "best": 1,
            "firsts": 16,
            "topScore": 596
        }),
        new LeaderboardPlayerBase(173, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:silkk117",
            "name": "silkk117",
            "placed": 18,
            "best": 1,
            "firsts": 4,
            "topScore": 452
        }),
        new LeaderboardPlayerBase(174, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Synthmind",
            "name": "Synthmind",
            "placed": 13,
            "best": 1,
            "firsts": 2,
            "topScore": 600
        }),
        new LeaderboardPlayerBase(175, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:blue_gud",
            "name": "blue_gud",
            "placed": 9,
            "best": 1,
            "firsts": 4,
            "topScore": 391
        }),
        new LeaderboardPlayerBase(176, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:sewercookie",
            "name": "sewercookie",
            "placed": 9,
            "best": 1,
            "firsts": 5,
            "topScore": 402
        }),
        new LeaderboardPlayerBase(177, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Lazzii",
            "name": "Lazzii",
            "placed": 8,
            "best": 2,
            "firsts": 0,
            "topScore": 558
        }),
        new LeaderboardPlayerBase(178, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:lil_losty",
            "name": "lil_losty",
            "placed": 6,
            "best": 1,
            "firsts": 2,
            "topScore": 373
        }),
        new LeaderboardPlayerBase(179, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:ralBlaster",
            "name": "ralBlaster",
            "placed": 6,
            "best": 1,
            "firsts": 1,
            "topScore": 239
        }),
        new LeaderboardPlayerBase(180, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:sya321",
            "name": "sya321",
            "placed": 6,
            "best": 1,
            "firsts": 3,
            "topScore": 283
        }),
        new LeaderboardPlayerBase(181, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:VikingMatu",
            "name": "VikingMatu",
            "placed": 5,
            "best": 2,
            "firsts": 0,
            "topScore": 157
        }),
        new LeaderboardPlayerBase(182, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:unknown111111",
            "name": "unknown111111",
            "placed": 5,
            "best": 2,
            "firsts": 0,
            "topScore": 111
        }),
        new LeaderboardPlayerBase(183, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:zerog2",
            "name": "zerog2",
            "placed": 4,
            "best": 2,
            "firsts": 0,
            "topScore": 590
        }),
        new LeaderboardPlayerBase(184, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:NeverWipes",
            "name": "NeverWipes",
            "placed": 4,
            "best": 3,
            "firsts": 0,
            "topScore": 326
        }),
        new LeaderboardPlayerBase(185, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:42069094949094",
            "name": "42069094949094",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 277
        }),
        new LeaderboardPlayerBase(186, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Polarthief",
            "name": "Polarthief",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 61
        }),
        new LeaderboardPlayerBase(187, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Scotchz",
            "name": "Scotchz",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 418
        }),
        new LeaderboardPlayerBase(188, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:babybell",
            "name": "babybell",
            "placed": 3,
            "best": 2,
            "firsts": 0,
            "topScore": 246
        }),
        new LeaderboardPlayerBase(189, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:aff",
            "name": "aff",
            "placed": 3,
            "best": 3,
            "firsts": 0,
            "topScore": 438
        }),
        new LeaderboardPlayerBase(190, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Applausey",
            "name": "Applausey",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 46
        }),
        new LeaderboardPlayerBase(191, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Lucyler",
            "name": "Lucyler",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 47
        }),
        new LeaderboardPlayerBase(192, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Recursively",
            "name": "Recursively",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 53
        }),
        new LeaderboardPlayerBase(193, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:kynta",
            "name": "kynta",
            "placed": 2,
            "best": 1,
            "firsts": 2,
            "topScore": 67
        }),
        new LeaderboardPlayerBase(194, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:snartdonyx",
            "name": "snartdonyx",
            "placed": 2,
            "best": 1,
            "firsts": 1,
            "topScore": 52
        }),
        new LeaderboardPlayerBase(195, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:PLAYERXIV",
            "name": "PLAYERXIV",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 294
        }),
        new LeaderboardPlayerBase(196, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Xenavia",
            "name": "Xenavia",
            "placed": 2,
            "best": 2,
            "firsts": 0,
            "topScore": 188
        }),
        new LeaderboardPlayerBase(197, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Yuikiri",
            "name": "Yuikiri",
            "placed": 2,
            "best": 3,
            "firsts": 0,
            "topScore": 43
        }),
        new LeaderboardPlayerBase(198, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Kharzark",
            "name": "Kharzark",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 62
        }),
        new LeaderboardPlayerBase(199, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:MagiSchle",
            "name": "MagiSchle",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 75
        }),
        new LeaderboardPlayerBase(200, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:dmagnuz777",
            "name": "dmagnuz777",
            "placed": 1,
            "best": 2,
            "firsts": 0,
            "topScore": 35
        }),
        new LeaderboardPlayerBase(201, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Deathfish",
            "name": "Deathfish",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 109
        }),
        new LeaderboardPlayerBase(202, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:DoggoYT",
            "name": "DoggoYT",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 31
        }),
        new LeaderboardPlayerBase(203, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Kisox",
            "name": "Kisox",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 200
        }),
        new LeaderboardPlayerBase(204, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:Mijolnir",
            "name": "Mijolnir",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 51
        }),
        new LeaderboardPlayerBase(205, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:YungEBT",
            "name": "YungEBT",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 96
        }),
        new LeaderboardPlayerBase(206, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:aspectodovazi0",
            "name": "aspectodovazi0",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 269
        }),
        new LeaderboardPlayerBase(207, <LeaderboardPlayerModel>{
            "board": "T2",
            "boardName": "Gold",
            "slot": "T2:havia",
            "name": "havia",
            "placed": 1,
            "best": 3,
            "firsts": 0,
            "topScore": 89
        })    
]
}

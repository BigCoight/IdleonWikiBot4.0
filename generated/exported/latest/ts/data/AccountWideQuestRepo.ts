import { AccountWideQuestModel } from '../model/accountWideQuestModel';
import { GameText } from '../model/gameText';

export class AccountWideQuestBase { constructor(public index: number, public data: AccountWideQuestModel) { } }



export const initAccountWideQuestRepo = () => {
    return [    
        new AccountWideQuestBase(0, <AccountWideQuestModel>{
            "quest": "Obol_Altar1",
            "npc": new GameText("Obol_Altar"),
            "questIndex": 1,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(1, <AccountWideQuestModel>{
            "quest": "Mr_Pigibank5",
            "npc": new GameText("Mr_Pigibank"),
            "questIndex": 5,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(2, <AccountWideQuestModel>{
            "quest": "Desert_Davey4",
            "npc": new GameText("Desert_Davey"),
            "questIndex": 4,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(3, <AccountWideQuestModel>{
            "quest": "Postboy_Pablob2",
            "npc": new GameText("Postboy_Pablob"),
            "questIndex": 2,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(4, <AccountWideQuestModel>{
            "quest": "Builder_Bird1",
            "npc": new GameText("Builder_Bird"),
            "questIndex": 1,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(5, <AccountWideQuestModel>{
            "quest": "Telescope4",
            "npc": new GameText("Telescope"),
            "questIndex": 4,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(6, <AccountWideQuestModel>{
            "quest": "Loveulyte2",
            "npc": new GameText("Loveulyte"),
            "questIndex": 2,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(7, <AccountWideQuestModel>{
            "quest": "Loveulyte5",
            "npc": new GameText("Loveulyte"),
            "questIndex": 5,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(8, <AccountWideQuestModel>{
            "quest": "Constructor_Crow2",
            "npc": new GameText("Constructor_Crow"),
            "questIndex": 2,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(9, <AccountWideQuestModel>{
            "quest": "Iceland_Irwin2",
            "npc": new GameText("Iceland_Irwin"),
            "questIndex": 2,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(10, <AccountWideQuestModel>{
            "quest": "Egggulyte3",
            "npc": new GameText("Egggulyte"),
            "questIndex": 3,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(11, <AccountWideQuestModel>{
            "quest": "Egggulyte7",
            "npc": new GameText("Egggulyte"),
            "questIndex": 7,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(12, <AccountWideQuestModel>{
            "quest": "Coastiolyte2",
            "npc": new GameText("Coastiolyte"),
            "questIndex": 2,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(13, <AccountWideQuestModel>{
            "quest": "Coastiolyte5",
            "npc": new GameText("Coastiolyte"),
            "questIndex": 5,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(14, <AccountWideQuestModel>{
            "quest": "Walupiggy1",
            "npc": new GameText("Walupiggy"),
            "questIndex": 1,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(15, <AccountWideQuestModel>{
            "quest": "Walupiggy4",
            "npc": new GameText("Walupiggy"),
            "questIndex": 4,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(16, <AccountWideQuestModel>{
            "quest": "Walupiggy7",
            "npc": new GameText("Walupiggy"),
            "questIndex": 7,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(17, <AccountWideQuestModel>{
            "quest": "Walupiggy10",
            "npc": new GameText("Walupiggy"),
            "questIndex": 10,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(18, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt3",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 3,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(19, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt7",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 7,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(20, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt10",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 10,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(21, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt13",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 13,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(22, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt16",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 16,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(23, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt19",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 19,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(24, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt22",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 22,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(25, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt25",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 25,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(26, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt28",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 28,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(27, <AccountWideQuestModel>{
            "quest": "Lord_of_the_Hunt31",
            "npc": new GameText("Lord_of_the_Hunt"),
            "questIndex": 31,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(28, <AccountWideQuestModel>{
            "quest": "Toadstall4",
            "npc": new GameText("Toadstall"),
            "questIndex": 4,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(29, <AccountWideQuestModel>{
            "quest": "Toadstall7",
            "npc": new GameText("Toadstall"),
            "questIndex": 7,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(30, <AccountWideQuestModel>{
            "quest": "Toadstall10",
            "npc": new GameText("Toadstall"),
            "questIndex": 10,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(31, <AccountWideQuestModel>{
            "quest": "Gangster_Gus2",
            "npc": new GameText("Gangster_Gus"),
            "questIndex": 2,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(32, <AccountWideQuestModel>{
            "quest": "Gangster_Gus5",
            "npc": new GameText("Gangster_Gus"),
            "questIndex": 5,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(33, <AccountWideQuestModel>{
            "quest": "Gangster_Gus10",
            "npc": new GameText("Gangster_Gus"),
            "questIndex": 10,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(34, <AccountWideQuestModel>{
            "quest": "Falloween_Pumpkin3",
            "npc": new GameText("Falloween_Pumpkin"),
            "questIndex": 3,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(35, <AccountWideQuestModel>{
            "quest": "Falloween_Pumpkin6",
            "npc": new GameText("Falloween_Pumpkin"),
            "questIndex": 6,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(36, <AccountWideQuestModel>{
            "quest": "Falloween_Pumpkin9",
            "npc": new GameText("Falloween_Pumpkin"),
            "questIndex": 9,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(37, <AccountWideQuestModel>{
            "quest": "Falloween_Pumpkin12",
            "npc": new GameText("Falloween_Pumpkin"),
            "questIndex": 12,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(38, <AccountWideQuestModel>{
            "quest": "Falloween_Pumpkin15",
            "npc": new GameText("Falloween_Pumpkin"),
            "questIndex": 15,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(39, <AccountWideQuestModel>{
            "quest": "Worldo4",
            "npc": new GameText("Worldo"),
            "questIndex": 4,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(40, <AccountWideQuestModel>{
            "quest": "Worldo7",
            "npc": new GameText("Worldo"),
            "questIndex": 7,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(41, <AccountWideQuestModel>{
            "quest": "Giftmas_Blobulyte11",
            "npc": new GameText("Giftmas_Blobulyte"),
            "questIndex": 11,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(42, <AccountWideQuestModel>{
            "quest": "Carpenter_Cardinal1",
            "npc": new GameText("Carpenter_Cardinal"),
            "questIndex": 1,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(43, <AccountWideQuestModel>{
            "quest": "Gobo3",
            "npc": new GameText("Gobo"),
            "questIndex": 3,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(44, <AccountWideQuestModel>{
            "quest": "Gobo6",
            "npc": new GameText("Gobo"),
            "questIndex": 6,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(45, <AccountWideQuestModel>{
            "quest": "Gobo9",
            "npc": new GameText("Gobo"),
            "questIndex": 9,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(46, <AccountWideQuestModel>{
            "quest": "Gobo12",
            "npc": new GameText("Gobo"),
            "questIndex": 12,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(47, <AccountWideQuestModel>{
            "quest": "Gobo16",
            "npc": new GameText("Gobo"),
            "questIndex": 16,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(48, <AccountWideQuestModel>{
            "quest": "Blobbo1",
            "npc": new GameText("Blobbo"),
            "questIndex": 1,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(49, <AccountWideQuestModel>{
            "quest": "Blobbo4",
            "npc": new GameText("Blobbo"),
            "questIndex": 4,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(50, <AccountWideQuestModel>{
            "quest": "Nebula_Neddy2",
            "npc": new GameText("Nebula_Neddy"),
            "questIndex": 2,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(51, <AccountWideQuestModel>{
            "quest": "Lava_Larry2",
            "npc": new GameText("Lava_Larry"),
            "questIndex": 2,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(52, <AccountWideQuestModel>{
            "quest": "Rift_Ripper4",
            "npc": new GameText("Rift_Ripper"),
            "questIndex": 4,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(53, <AccountWideQuestModel>{
            "quest": "Muhmuguh2",
            "npc": new GameText("Muhmuguh"),
            "questIndex": 2,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(54, <AccountWideQuestModel>{
            "quest": "Muhmuguh6",
            "npc": new GameText("Muhmuguh"),
            "questIndex": 6,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(55, <AccountWideQuestModel>{
            "quest": "Muhmuguh10",
            "npc": new GameText("Muhmuguh"),
            "questIndex": 10,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(56, <AccountWideQuestModel>{
            "quest": "Bubbulyte2",
            "npc": new GameText("Bubbulyte"),
            "questIndex": 2,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(57, <AccountWideQuestModel>{
            "quest": "Omar_Da_Ogar2",
            "npc": new GameText("Omar_Da_Ogar"),
            "questIndex": 2,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(58, <AccountWideQuestModel>{
            "quest": "Omar_Da_Ogar5",
            "npc": new GameText("Omar_Da_Ogar"),
            "questIndex": 5,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(59, <AccountWideQuestModel>{
            "quest": "Omar_Da_Ogar8",
            "npc": new GameText("Omar_Da_Ogar"),
            "questIndex": 8,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(60, <AccountWideQuestModel>{
            "quest": "Omar_Da_Ogar11",
            "npc": new GameText("Omar_Da_Ogar"),
            "questIndex": 11,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(61, <AccountWideQuestModel>{
            "quest": "Omar_Da_Ogar14",
            "npc": new GameText("Omar_Da_Ogar"),
            "questIndex": 14,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(62, <AccountWideQuestModel>{
            "quest": "Omar_Da_Ogar17",
            "npc": new GameText("Omar_Da_Ogar"),
            "questIndex": 17,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(63, <AccountWideQuestModel>{
            "quest": "Lafu_Shi2",
            "npc": new GameText("Lafu_Shi"),
            "questIndex": 2,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(64, <AccountWideQuestModel>{
            "quest": "Lafu_Shi5",
            "npc": new GameText("Lafu_Shi"),
            "questIndex": 5,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(65, <AccountWideQuestModel>{
            "quest": "Lafu_Shi8",
            "npc": new GameText("Lafu_Shi"),
            "questIndex": 8,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(66, <AccountWideQuestModel>{
            "quest": "Lafu_Shi11",
            "npc": new GameText("Lafu_Shi"),
            "questIndex": 11,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(67, <AccountWideQuestModel>{
            "quest": "Lafu_Shi14",
            "npc": new GameText("Lafu_Shi"),
            "questIndex": 14,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(68, <AccountWideQuestModel>{
            "quest": "Lafu_Shi17",
            "npc": new GameText("Lafu_Shi"),
            "questIndex": 17,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(69, <AccountWideQuestModel>{
            "quest": "Woodlin_Elder2",
            "npc": new GameText("Woodlin_Elder"),
            "questIndex": 2,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(70, <AccountWideQuestModel>{
            "quest": "Woodlin_Elder5",
            "npc": new GameText("Woodlin_Elder"),
            "questIndex": 5,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(71, <AccountWideQuestModel>{
            "quest": "Woodlin_Elder8",
            "npc": new GameText("Woodlin_Elder"),
            "questIndex": 8,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(72, <AccountWideQuestModel>{
            "quest": "Woodlin_Elder11",
            "npc": new GameText("Woodlin_Elder"),
            "questIndex": 11,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(73, <AccountWideQuestModel>{
            "quest": "Woodlin_Elder14",
            "npc": new GameText("Woodlin_Elder"),
            "questIndex": 14,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(74, <AccountWideQuestModel>{
            "quest": "Sussy_Gene3",
            "npc": new GameText("Sussy_Gene"),
            "questIndex": 3,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(75, <AccountWideQuestModel>{
            "quest": "Sussy_Gene6",
            "npc": new GameText("Sussy_Gene"),
            "questIndex": 6,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(76, <AccountWideQuestModel>{
            "quest": "Sussy_Gene9",
            "npc": new GameText("Sussy_Gene"),
            "questIndex": 9,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(77, <AccountWideQuestModel>{
            "quest": "Spirit_Sungmin2",
            "npc": new GameText("Spirit_Sungmin"),
            "questIndex": 2,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(78, <AccountWideQuestModel>{
            "quest": "Wavey_Wayne2",
            "npc": new GameText("Wavey_Wayne"),
            "questIndex": 2,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(79, <AccountWideQuestModel>{
            "quest": "Potti1",
            "npc": new GameText("Potti"),
            "questIndex": 3,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(80, <AccountWideQuestModel>{
            "quest": "Potti2",
            "npc": new GameText("Potti"),
            "questIndex": 6,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(81, <AccountWideQuestModel>{
            "quest": "Potti3",
            "npc": new GameText("Potti"),
            "questIndex": 9,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(82, <AccountWideQuestModel>{
            "quest": "Potti4",
            "npc": new GameText("Potti"),
            "questIndex": 12,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(83, <AccountWideQuestModel>{
            "quest": "Potti5",
            "npc": new GameText("Potti"),
            "questIndex": 15,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(84, <AccountWideQuestModel>{
            "quest": "Potti6",
            "npc": new GameText("Potti"),
            "questIndex": 18,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(85, <AccountWideQuestModel>{
            "quest": "Sad_Urie4",
            "npc": new GameText("Sad_Urie"),
            "questIndex": 4,
            "sharesDialogue": 0
        }),
        new AccountWideQuestBase(86, <AccountWideQuestModel>{
            "quest": "Snootie2",
            "npc": new GameText("Snootie"),
            "questIndex": 2,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(87, <AccountWideQuestModel>{
            "quest": "Snootie5",
            "npc": new GameText("Snootie"),
            "questIndex": 5,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(88, <AccountWideQuestModel>{
            "quest": "Snootie8",
            "npc": new GameText("Snootie"),
            "questIndex": 8,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(89, <AccountWideQuestModel>{
            "quest": "Bloo_Radley1",
            "npc": new GameText("Bloo_Radley"),
            "questIndex": 1,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(90, <AccountWideQuestModel>{
            "quest": "Bloo_Radley4",
            "npc": new GameText("Bloo_Radley"),
            "questIndex": 4,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(91, <AccountWideQuestModel>{
            "quest": "Toobus_Goobus4",
            "npc": new GameText("Toobus_Goobus"),
            "questIndex": 4,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(92, <AccountWideQuestModel>{
            "quest": "Toobus_Goobus7",
            "npc": new GameText("Toobus_Goobus"),
            "questIndex": 7,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(93, <AccountWideQuestModel>{
            "quest": "Toobus_Goobus10",
            "npc": new GameText("Toobus_Goobus"),
            "questIndex": 10,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(94, <AccountWideQuestModel>{
            "quest": "Toobus_Goobus13",
            "npc": new GameText("Toobus_Goobus"),
            "questIndex": 13,
            "sharesDialogue": 1
        }),
        new AccountWideQuestBase(95, <AccountWideQuestModel>{
            "quest": "Zenelith1",
            "npc": new GameText("Zenelith"),
            "questIndex": 1,
            "sharesDialogue": 0
        })    
]
}

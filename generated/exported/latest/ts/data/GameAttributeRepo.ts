import { GameAttributeEntryModel } from '../model/gameAttributeEntryModel';
import { GameAttributeModel } from '../model/gameAttributeModel';

export class GameAttributeBase { constructor(public index: number, public data: GameAttributeModel) { } }



export const initGameAttributeRepo = () => {
    return [    
        new GameAttributeBase(0, <GameAttributeModel>{
            "key": "dummyMonsterID",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(1, <GameAttributeModel>{
            "key": "NodeX",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 31,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(2, <GameAttributeModel>{
            "key": "NodeLength",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 31,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(3, <GameAttributeModel>{
            "key": "MonsterRespawnTime",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 12,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(4, <GameAttributeModel>{
            "key": "MonsterAlive",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 56,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(5, <GameAttributeModel>{
            "key": "dummyMonsterNODE",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(6, <GameAttributeModel>{
            "key": "NodeY",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 36,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(7, <GameAttributeModel>{
            "key": "MapMonstersList",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(8, <GameAttributeModel>{
            "key": "MonsterHP",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(9, <GameAttributeModel>{
            "key": "WeaponType",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(10, <GameAttributeModel>{
            "key": "dummyDamageDealt",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(11, <GameAttributeModel>{
            "key": "aa",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(12, <GameAttributeModel>{
            "key": "WeaponID",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(13, <GameAttributeModel>{
            "key": "CurrentMap",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(14, <GameAttributeModel>{
            "key": "PlayerState",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(15, <GameAttributeModel>{
            "key": "Player",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(16, <GameAttributeModel>{
            "key": "Number2Letter",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 53,
            "values": [
                "_",
                "a",
                "b",
                "c",
                "d",
                "e",
                "f",
                "g",
                "h",
                "i",
                "j",
                "k",
                "l",
                "m",
                "n",
                "o",
                "p",
                "q",
                "r",
                "s",
                "t",
                "u",
                "v",
                "w",
                "x",
                "y",
                "z",
                "A",
                "B",
                "C",
                "D",
                "E",
                "F",
                "G",
                "H",
                "I",
                "J",
                "K",
                "L",
                "M",
                "N",
                "O",
                "P",
                "Q",
                "R",
                "S",
                "T",
                "U",
                "V",
                "W",
                "X",
                "Y",
                "Z"
            ],
            "entries": []
        }),
        new GameAttributeBase(17, <GameAttributeModel>{
            "key": "NodeNeighbors",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(18, <GameAttributeModel>{
            "key": "PlayerDestination",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(19, <GameAttributeModel>{
            "key": "_Queue",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(20, <GameAttributeModel>{
            "key": "_Visited",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(21, <GameAttributeModel>{
            "key": "_Parent",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(22, <GameAttributeModel>{
            "key": "_Path",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(23, <GameAttributeModel>{
            "key": "_Current",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(24, <GameAttributeModel>{
            "key": "NodeNeighborType",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(25, <GameAttributeModel>{
            "key": "NodeNeighborConnectorX",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(26, <GameAttributeModel>{
            "key": "dummyDisplayPopup",
            "kind": "text",
            "startsNumber": undefined,
            "startsText": "_",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(27, <GameAttributeModel>{
            "key": "CharacterClass",
            "kind": "number",
            "startsNumber": 1,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(28, <GameAttributeModel>{
            "key": "dummyActor",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(29, <GameAttributeModel>{
            "key": "MonsterWillDie",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(30, <GameAttributeModel>{
            "key": "DamagePixels",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(31, <GameAttributeModel>{
            "key": "dummyCritDmgMulti",
            "kind": "number",
            "startsNumber": 1,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(32, <GameAttributeModel>{
            "key": "DummyPixelType",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(33, <GameAttributeModel>{
            "key": "MenuType",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(34, <GameAttributeModel>{
            "key": "InventorySelected",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(35, <GameAttributeModel>{
            "key": "InventorySlotsOwned",
            "kind": "number",
            "startsNumber": 16,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(36, <GameAttributeModel>{
            "key": "DummyNumber",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(37, <GameAttributeModel>{
            "key": "PopupType",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(38, <GameAttributeModel>{
            "key": "InventoryOrder",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(39, <GameAttributeModel>{
            "key": "ItemQuantity",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(40, <GameAttributeModel>{
            "key": "Money",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(41, <GameAttributeModel>{
            "key": "PixelHelperActor",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(42, <GameAttributeModel>{
            "key": "DropDisplayCD",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(43, <GameAttributeModel>{
            "key": "ItemGetPixelQueue",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(44, <GameAttributeModel>{
            "key": "SkillTabSelected",
            "kind": "number",
            "startsNumber": 1,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(45, <GameAttributeModel>{
            "key": "SkillLevels",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(46, <GameAttributeModel>{
            "key": "DoOnce",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(47, <GameAttributeModel>{
            "key": "KillsLeft2Advance",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(48, <GameAttributeModel>{
            "key": "SceneEvents_n",
            "kind": "text",
            "startsNumber": undefined,
            "startsText": "0",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(49, <GameAttributeModel>{
            "key": "MonstersOnScreen",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(50, <GameAttributeModel>{
            "key": "MenuType2",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(51, <GameAttributeModel>{
            "key": "MenuType2TabSelected",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(52, <GameAttributeModel>{
            "key": "FurnaceLevels",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 12,
            "values": [
                "1.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0"
            ],
            "entries": []
        }),
        new GameAttributeBase(53, <GameAttributeModel>{
            "key": "BlockMovement",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(54, <GameAttributeModel>{
            "key": "ForgeItemOrder",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(55, <GameAttributeModel>{
            "key": "ForgeItemQuantity",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(56, <GameAttributeModel>{
            "key": "ForgeIntervalProgress",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(57, <GameAttributeModel>{
            "key": "Exp0",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(58, <GameAttributeModel>{
            "key": "Lv0",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(59, <GameAttributeModel>{
            "key": "ExpReq0",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(60, <GameAttributeModel>{
            "key": "ExpType",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(61, <GameAttributeModel>{
            "key": "OriginPixelActor",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(62, <GameAttributeModel>{
            "key": "EquipmentOrder",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(63, <GameAttributeModel>{
            "key": "EquipmentQuantity",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(64, <GameAttributeModel>{
            "key": "ItemMap",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(65, <GameAttributeModel>{
            "key": "EquipmentMap",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(66, <GameAttributeModel>{
            "key": "ShowItemDescriptionBox",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(67, <GameAttributeModel>{
            "key": "ItemToDisplayStats",
            "kind": "text",
            "startsNumber": undefined,
            "startsText": "_",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(68, <GameAttributeModel>{
            "key": "ItemMapToDisplayStats",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(69, <GameAttributeModel>{
            "key": "MiscText",
            "kind": "map",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 103,
            "values": [],
            "entries": [
                {
                    "key": "a",
                    "value": "1a"
                },
                {
                    "key": "b",
                    "value": "1b"
                },
                {
                    "key": "c",
                    "value": "1c"
                },
                {
                    "key": "d",
                    "value": "1d"
                },
                {
                    "key": "e",
                    "value": "1e"
                },
                {
                    "key": "f",
                    "value": "1f"
                },
                {
                    "key": "g",
                    "value": "1g"
                },
                {
                    "key": "h",
                    "value": "1h"
                },
                {
                    "key": "i",
                    "value": "1i"
                },
                {
                    "key": "j",
                    "value": "1j"
                },
                {
                    "key": "k",
                    "value": "1k"
                },
                {
                    "key": "l",
                    "value": "1l"
                },
                {
                    "key": "m",
                    "value": "1m"
                },
                {
                    "key": "n",
                    "value": "1n"
                },
                {
                    "key": "o",
                    "value": "1o"
                },
                {
                    "key": "p",
                    "value": "1p"
                },
                {
                    "key": "q",
                    "value": "1q"
                },
                {
                    "key": "r",
                    "value": "1r"
                },
                {
                    "key": "s",
                    "value": "1s"
                },
                {
                    "key": "t",
                    "value": "1t"
                },
                {
                    "key": "u",
                    "value": "1u"
                },
                {
                    "key": "v",
                    "value": "1v"
                },
                {
                    "key": "w",
                    "value": "1w"
                },
                {
                    "key": "x",
                    "value": "1x"
                },
                {
                    "key": "y",
                    "value": "1y"
                },
                {
                    "key": "z",
                    "value": "1z"
                },
                {
                    "key": ":",
                    "value": ";"
                },
                {
                    "key": ".",
                    "value": "period"
                },
                {
                    "key": ",",
                    "value": "comma"
                },
                {
                    "key": "'",
                    "value": "apostrophe"
                },
                {
                    "key": "!",
                    "value": "exclaim"
                },
                {
                    "key": "?",
                    "value": "question"
                },
                {
                    "key": "-",
                    "value": "hyphen"
                },
                {
                    "key": " _",
                    "value": "_"
                },
                {
                    "key": "ExpType1",
                    "value": "LevelReqMining"
                },
                {
                    "key": "ExpType2",
                    "value": "LevelReqSmithing"
                },
                {
                    "key": "ExpType0",
                    "value": "__w"
                },
                {
                    "key": " ",
                    "value": "_"
                },
                {
                    "key": "&",
                    "value": "_"
                },
                {
                    "key": "{",
                    "value": "_"
                },
                {
                    "key": "[",
                    "value": "_"
                },
                {
                    "key": "}",
                    "value": "_"
                },
                {
                    "key": "]",
                    "value": "_"
                },
                {
                    "key": "\"",
                    "value": "_"
                },
                {
                    "key": "/",
                    "value": "slash"
                },
                {
                    "key": "|",
                    "value": "sickface"
                },
                {
                    "key": "\\",
                    "value": "coolface"
                },
                {
                    "key": ">",
                    "value": "_"
                },
                {
                    "key": "<",
                    "value": "_"
                },
                {
                    "key": "+",
                    "value": "{"
                },
                {
                    "key": "=",
                    "value": "]"
                },
                {
                    "key": ")",
                    "value": "parenthesisR"
                },
                {
                    "key": "(",
                    "value": "parenthesisL"
                },
                {
                    "key": "^",
                    "value": "shockface"
                },
                {
                    "key": "#",
                    "value": "angryface"
                },
                {
                    "key": "@",
                    "value": "}"
                },
                {
                    "key": "%",
                    "value": "["
                },
                {
                    "key": "A",
                    "value": "A"
                },
                {
                    "key": "B",
                    "value": "B"
                },
                {
                    "key": "C",
                    "value": "C"
                },
                {
                    "key": "D",
                    "value": "D"
                },
                {
                    "key": "E",
                    "value": "E"
                },
                {
                    "key": "F",
                    "value": "F"
                },
                {
                    "key": "G",
                    "value": "G"
                },
                {
                    "key": "H",
                    "value": "H"
                },
                {
                    "key": "I",
                    "value": "I"
                },
                {
                    "key": "J",
                    "value": "J"
                },
                {
                    "key": "K",
                    "value": "K"
                },
                {
                    "key": "L",
                    "value": "L"
                },
                {
                    "key": "M",
                    "value": "M"
                },
                {
                    "key": "N",
                    "value": "N"
                },
                {
                    "key": "O",
                    "value": "O"
                },
                {
                    "key": "P",
                    "value": "P"
                },
                {
                    "key": "Q",
                    "value": "Q"
                },
                {
                    "key": "R",
                    "value": "R"
                },
                {
                    "key": "S",
                    "value": "S"
                },
                {
                    "key": "T",
                    "value": "T"
                },
                {
                    "key": "U",
                    "value": "U"
                },
                {
                    "key": "V",
                    "value": "V"
                },
                {
                    "key": "W",
                    "value": "W"
                },
                {
                    "key": "X",
                    "value": "X"
                },
                {
                    "key": "Y",
                    "value": "Y"
                },
                {
                    "key": "Z",
                    "value": "Z"
                },
                {
                    "key": "0",
                    "value": "0"
                },
                {
                    "key": "1",
                    "value": "1"
                },
                {
                    "key": "2",
                    "value": "2"
                },
                {
                    "key": "3",
                    "value": "3"
                },
                {
                    "key": "4",
                    "value": "4"
                },
                {
                    "key": "5",
                    "value": "5"
                },
                {
                    "key": "6",
                    "value": "6"
                },
                {
                    "key": "7",
                    "value": "7"
                },
                {
                    "key": "8",
                    "value": "8"
                },
                {
                    "key": "9",
                    "value": "9"
                },
                {
                    "key": "ExpType3",
                    "value": "LevelReqWoodcutting"
                },
                {
                    "key": "ExpType2",
                    "value": "LevelReqSmithing"
                },
                {
                    "key": "`",
                    "value": "asterisk"
                },
                {
                    "key": "*",
                    "value": "asteriskreal"
                },
                {
                    "key": "ExpType4",
                    "value": "LevelReqFishing"
                },
                {
                    "key": "ExpType6",
                    "value": "LevelReq6"
                },
                {
                    "key": "ExpType7",
                    "value": "LevelReq7"
                },
                {
                    "key": "ExpType8",
                    "value": "LevelReq8"
                },
                {
                    "key": "ExpType9",
                    "value": "LevelReq9"
                },
                {
                    "key": "ExpType11",
                    "value": "LevelReq11"
                }
            ]
        }),
        new GameAttributeBase(70, <GameAttributeModel>{
            "key": "PlayerImgInst",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(71, <GameAttributeModel>{
            "key": "UserInfo",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(72, <GameAttributeModel>{
            "key": "OtherPlayers",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(73, <GameAttributeModel>{
            "key": "DummyText",
            "kind": "text",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(74, <GameAttributeModel>{
            "key": "PlayerMoveMaps",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(75, <GameAttributeModel>{
            "key": "DummyList",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(76, <GameAttributeModel>{
            "key": "displayData",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(77, <GameAttributeModel>{
            "key": "DummyList2",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(78, <GameAttributeModel>{
            "key": "DummyList3",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(79, <GameAttributeModel>{
            "key": "dummyMonsterTYPE",
            "kind": "text",
            "startsNumber": undefined,
            "startsText": "Null",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(80, <GameAttributeModel>{
            "key": "dummyDisplayEXPTYPE",
            "kind": "text",
            "startsNumber": undefined,
            "startsText": "Null",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(81, <GameAttributeModel>{
            "key": "NPCdialogue",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(82, <GameAttributeModel>{
            "key": "StatueLevels",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(83, <GameAttributeModel>{
            "key": "AnvilCraftStatus",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(84, <GameAttributeModel>{
            "key": "DummyNumber2",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(85, <GameAttributeModel>{
            "key": "ShopStock",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(86, <GameAttributeModel>{
            "key": "ObolInventoryOrder",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(87, <GameAttributeModel>{
            "key": "ObolInventoryMap",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(88, <GameAttributeModel>{
            "key": "ObolInventorySlotsOwned",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 4,
            "values": [
                "5.0",
                "4.0",
                "3.0",
                "2.0"
            ],
            "entries": []
        }),
        new GameAttributeBase(89, <GameAttributeModel>{
            "key": "ObolEquippedOrder",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(90, <GameAttributeModel>{
            "key": "ObolEquippedMap",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(91, <GameAttributeModel>{
            "key": "CurrenciesOwned",
            "kind": "map",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 1,
            "values": [],
            "entries": [
                {
                    "key": "ObolFragments",
                    "value": "0"
                }
            ]
        }),
        new GameAttributeBase(92, <GameAttributeModel>{
            "key": "LvTotal0",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(93, <GameAttributeModel>{
            "key": "DummyNumber3",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(94, <GameAttributeModel>{
            "key": "PlayerHP",
            "kind": "number",
            "startsNumber": 20,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(95, <GameAttributeModel>{
            "key": "PlayerMP",
            "kind": "number",
            "startsNumber": 10,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(96, <GameAttributeModel>{
            "key": "DummyNumbersStatManager",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(97, <GameAttributeModel>{
            "key": "DummyMap",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(98, <GameAttributeModel>{
            "key": "DummyListDMGpixel",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(99, <GameAttributeModel>{
            "key": "DummyNumber4",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(100, <GameAttributeModel>{
            "key": "PlayerAutoMoveTOGGLE",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(101, <GameAttributeModel>{
            "key": "CustomLists",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(102, <GameAttributeModel>{
            "key": "ItemDefinitionsGET",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(103, <GameAttributeModel>{
            "key": "MonsterDefinitionsGET",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(104, <GameAttributeModel>{
            "key": "PortalSelectedArrow",
            "kind": "number",
            "startsNumber": -1,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(105, <GameAttributeModel>{
            "key": "OptionsList",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(106, <GameAttributeModel>{
            "key": "AttackLoadout",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(107, <GameAttributeModel>{
            "key": "AttackSelected",
            "kind": "number",
            "startsNumber": -1,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(108, <GameAttributeModel>{
            "key": "ActionTimer",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(109, <GameAttributeModel>{
            "key": "ChestOrder",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(110, <GameAttributeModel>{
            "key": "ChestQuantity",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(111, <GameAttributeModel>{
            "key": "ChestMap",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(112, <GameAttributeModel>{
            "key": "DummyText2",
            "kind": "text",
            "startsNumber": undefined,
            "startsText": "_",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(113, <GameAttributeModel>{
            "key": "TakeDmgTimer",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(114, <GameAttributeModel>{
            "key": "TestList",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(115, <GameAttributeModel>{
            "key": "FoodSlotsOwned",
            "kind": "number",
            "startsNumber": 1,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(116, <GameAttributeModel>{
            "key": "FoodCooldowns",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(117, <GameAttributeModel>{
            "key": "Platforms",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(118, <GameAttributeModel>{
            "key": "MaxCarryCap",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(119, <GameAttributeModel>{
            "key": "QuestStatus",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(120, <GameAttributeModel>{
            "key": "QuestHelperMenu",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(121, <GameAttributeModel>{
            "key": "QuestComplete",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(122, <GameAttributeModel>{
            "key": "DialogueDefGET",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(123, <GameAttributeModel>{
            "key": "SkillLevelsMAX",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(124, <GameAttributeModel>{
            "key": "NormalText",
            "kind": "map",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 64,
            "values": [],
            "entries": [
                {
                    "key": "a",
                    "value": "a"
                },
                {
                    "key": "b",
                    "value": "b"
                },
                {
                    "key": "c",
                    "value": "c"
                },
                {
                    "key": "d",
                    "value": "d"
                },
                {
                    "key": "e",
                    "value": "e"
                },
                {
                    "key": "f",
                    "value": "f"
                },
                {
                    "key": "g",
                    "value": "g"
                },
                {
                    "key": "h",
                    "value": "h"
                },
                {
                    "key": "i",
                    "value": "i"
                },
                {
                    "key": "j",
                    "value": "j"
                },
                {
                    "key": "k",
                    "value": "k"
                },
                {
                    "key": "l",
                    "value": "l"
                },
                {
                    "key": "m",
                    "value": "m"
                },
                {
                    "key": "n",
                    "value": "n"
                },
                {
                    "key": "o",
                    "value": "o"
                },
                {
                    "key": "p",
                    "value": "p"
                },
                {
                    "key": "q",
                    "value": "q"
                },
                {
                    "key": "r",
                    "value": "r"
                },
                {
                    "key": "s",
                    "value": "s"
                },
                {
                    "key": "t",
                    "value": "t"
                },
                {
                    "key": "u",
                    "value": "u"
                },
                {
                    "key": "v",
                    "value": "v"
                },
                {
                    "key": "w",
                    "value": "w"
                },
                {
                    "key": "x",
                    "value": "x"
                },
                {
                    "key": "y",
                    "value": "y"
                },
                {
                    "key": "z",
                    "value": "z"
                },
                {
                    "key": "A",
                    "value": "A"
                },
                {
                    "key": "B",
                    "value": "B"
                },
                {
                    "key": "C",
                    "value": "C"
                },
                {
                    "key": "D",
                    "value": "D"
                },
                {
                    "key": "E",
                    "value": "E"
                },
                {
                    "key": "F",
                    "value": "F"
                },
                {
                    "key": "G",
                    "value": "G"
                },
                {
                    "key": "H",
                    "value": "H"
                },
                {
                    "key": "I",
                    "value": "I"
                },
                {
                    "key": "J",
                    "value": "J"
                },
                {
                    "key": "K",
                    "value": "K"
                },
                {
                    "key": "L",
                    "value": "L"
                },
                {
                    "key": "M",
                    "value": "M"
                },
                {
                    "key": "N",
                    "value": "N"
                },
                {
                    "key": "O",
                    "value": "O"
                },
                {
                    "key": "P",
                    "value": "P"
                },
                {
                    "key": "Q",
                    "value": "Q"
                },
                {
                    "key": "R",
                    "value": "R"
                },
                {
                    "key": "S",
                    "value": "S"
                },
                {
                    "key": "T",
                    "value": "T"
                },
                {
                    "key": "U",
                    "value": "U"
                },
                {
                    "key": "V",
                    "value": "V"
                },
                {
                    "key": "W",
                    "value": "W"
                },
                {
                    "key": "X",
                    "value": "X"
                },
                {
                    "key": "Y",
                    "value": "Y"
                },
                {
                    "key": "Z",
                    "value": "Z"
                },
                {
                    "key": "1",
                    "value": "1"
                },
                {
                    "key": "2",
                    "value": "2"
                },
                {
                    "key": "3",
                    "value": "3"
                },
                {
                    "key": "4",
                    "value": "4"
                },
                {
                    "key": "5",
                    "value": "5"
                },
                {
                    "key": "6",
                    "value": "6"
                },
                {
                    "key": "7",
                    "value": "7"
                },
                {
                    "key": "8",
                    "value": "8"
                },
                {
                    "key": "9",
                    "value": "9"
                },
                {
                    "key": "0",
                    "value": "0"
                },
                {
                    "key": " ",
                    "value": "_"
                },
                {
                    "key": "_",
                    "value": "_"
                }
            ]
        }),
        new GameAttributeBase(125, <GameAttributeModel>{
            "key": "PlayerDATABASE",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(126, <GameAttributeModel>{
            "key": "GetPlayersUsernames",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(127, <GameAttributeModel>{
            "key": "CustomMaps",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(128, <GameAttributeModel>{
            "key": "AttackMoveGET",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(129, <GameAttributeModel>{
            "key": "AttackCooldowns",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(130, <GameAttributeModel>{
            "key": "FamilyValuesMap",
            "kind": "map",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 1,
            "values": [],
            "entries": [
                {
                    "key": "SwapPlayerStatus",
                    "value": "Login"
                }
            ]
        }),
        new GameAttributeBase(131, <GameAttributeModel>{
            "key": "MoneyBANK",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(132, <GameAttributeModel>{
            "key": "StampLevel",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(133, <GameAttributeModel>{
            "key": "StampLevelMAX",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(134, <GameAttributeModel>{
            "key": "RespawnTime",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(135, <GameAttributeModel>{
            "key": "AFKtarget",
            "kind": "text",
            "startsNumber": undefined,
            "startsText": "Nothing",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(136, <GameAttributeModel>{
            "key": "BribeStatus",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(137, <GameAttributeModel>{
            "key": "AttackQueue",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(138, <GameAttributeModel>{
            "key": "BuffsActive",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(139, <GameAttributeModel>{
            "key": "BossInfo",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(140, <GameAttributeModel>{
            "key": "BossHP",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(141, <GameAttributeModel>{
            "key": "DummyText3",
            "kind": "text",
            "startsNumber": undefined,
            "startsText": "null",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(142, <GameAttributeModel>{
            "key": "TimeAway",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(143, <GameAttributeModel>{
            "key": "AnvilPA",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(144, <GameAttributeModel>{
            "key": "AnvilPAselect",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(145, <GameAttributeModel>{
            "key": "DNSM",
            "kind": "map",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 1,
            "values": [],
            "entries": [
                {
                    "key": "ExtraEff",
                    "value": "1"
                }
            ]
        }),
        new GameAttributeBase(146, <GameAttributeModel>{
            "key": "AnvilPAstats",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(147, <GameAttributeModel>{
            "key": "HintStatus",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(148, <GameAttributeModel>{
            "key": "InvBagsUsed",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(149, <GameAttributeModel>{
            "key": "ChatBubbleActors",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(150, <GameAttributeModel>{
            "key": "PersonalValuesMap",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(151, <GameAttributeModel>{
            "key": "PostOfficeInfo",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(152, <GameAttributeModel>{
            "key": "BugInfo",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(153, <GameAttributeModel>{
            "key": "BGunlocked",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 48,
            "values": [
                "1.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0",
                "0.0"
            ],
            "entries": []
        }),
        new GameAttributeBase(154, <GameAttributeModel>{
            "key": "BGselected",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(155, <GameAttributeModel>{
            "key": "CauldronInfo",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(156, <GameAttributeModel>{
            "key": "CauldronJobs",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(157, <GameAttributeModel>{
            "key": "GemsOwned",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(158, <GameAttributeModel>{
            "key": "GemsPacksPurchased",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 1,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(159, <GameAttributeModel>{
            "key": "GemItemsPurchased",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(160, <GameAttributeModel>{
            "key": "InvStorageUsed",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(161, <GameAttributeModel>{
            "key": "ChestSlotsOwned",
            "kind": "number",
            "startsNumber": 24,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(162, <GameAttributeModel>{
            "key": "CauldronBubbles",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(163, <GameAttributeModel>{
            "key": "OptionsListAccount",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(164, <GameAttributeModel>{
            "key": "MinimizeTime",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(165, <GameAttributeModel>{
            "key": "CloudsaveTimer",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(166, <GameAttributeModel>{
            "key": "StarSignsUnlocked",
            "kind": "map",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 4,
            "values": [],
            "entries": [
                {
                    "key": "The_Buff_Guy",
                    "value": "1"
                },
                {
                    "key": "Flexo_Bendo",
                    "value": "1"
                },
                {
                    "key": "The_Book_Worm",
                    "value": "1"
                },
                {
                    "key": "The_Fuzzy_Dice",
                    "value": "1"
                }
            ]
        }),
        new GameAttributeBase(167, <GameAttributeModel>{
            "key": "CloudSaveCD",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 3,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(168, <GameAttributeModel>{
            "key": "MTXpreSelect",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 3,
            "values": [
                "0.0",
                "-1.0",
                "-1.0"
            ],
            "entries": []
        }),
        new GameAttributeBase(169, <GameAttributeModel>{
            "key": "PreviousMap",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(170, <GameAttributeModel>{
            "key": "Chat",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(171, <GameAttributeModel>{
            "key": "NonCloudsave",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(172, <GameAttributeModel>{
            "key": "CauldronP2W",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(173, <GameAttributeModel>{
            "key": "ServerGemsReceived",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(174, <GameAttributeModel>{
            "key": "BundlesReceived",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(175, <GameAttributeModel>{
            "key": "gemshopCloudsave",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(176, <GameAttributeModel>{
            "key": "DummyMap2",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(177, <GameAttributeModel>{
            "key": "DoOnceREAL",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(178, <GameAttributeModel>{
            "key": "Tasks",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(179, <GameAttributeModel>{
            "key": "Cards",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(180, <GameAttributeModel>{
            "key": "NONdummies",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(181, <GameAttributeModel>{
            "key": "DummyNumber5",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(182, <GameAttributeModel>{
            "key": "GuildTasks",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(183, <GameAttributeModel>{
            "key": "SuperDL",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(184, <GameAttributeModel>{
            "key": "StarSignProg",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(185, <GameAttributeModel>{
            "key": "PlacedTraps",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(186, <GameAttributeModel>{
            "key": "Refinery",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(187, <GameAttributeModel>{
            "key": "SteamAchieve",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(188, <GameAttributeModel>{
            "key": "PrayersActive",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(189, <GameAttributeModel>{
            "key": "PrayersUnlocked",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(190, <GameAttributeModel>{
            "key": "PlayerStuff",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(191, <GameAttributeModel>{
            "key": "TotemInfo",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(192, <GameAttributeModel>{
            "key": "CogOrder",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(193, <GameAttributeModel>{
            "key": "CogMap",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(194, <GameAttributeModel>{
            "key": "FlagsPlaced",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(195, <GameAttributeModel>{
            "key": "FlagUnlock",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(196, <GameAttributeModel>{
            "key": "TowerInfo",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(197, <GameAttributeModel>{
            "key": "ShrineInfo",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(198, <GameAttributeModel>{
            "key": "Printer",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(199, <GameAttributeModel>{
            "key": "SaltLick",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(200, <GameAttributeModel>{
            "key": "LockedSlots",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(201, <GameAttributeModel>{
            "key": "DummyNumberSafe",
            "kind": "number",
            "startsNumber": 0,
            "startsText": "",
            "startingLength": undefined,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(202, <GameAttributeModel>{
            "key": "StatueG",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(203, <GameAttributeModel>{
            "key": "TalPresetLISTS",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(204, <GameAttributeModel>{
            "key": "TalPresetATTACKS",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(205, <GameAttributeModel>{
            "key": "CardPreset",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(206, <GameAttributeModel>{
            "key": "DungItems",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(207, <GameAttributeModel>{
            "key": "DungUpg",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(208, <GameAttributeModel>{
            "key": "AchieveReg",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(209, <GameAttributeModel>{
            "key": "ArcadeUpg",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(210, <GameAttributeModel>{
            "key": "ArcUnclaim",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(211, <GameAttributeModel>{
            "key": "Cooking",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(212, <GameAttributeModel>{
            "key": "Meals",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(213, <GameAttributeModel>{
            "key": "Pets",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(214, <GameAttributeModel>{
            "key": "PetsStored",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(215, <GameAttributeModel>{
            "key": "Territory",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(216, <GameAttributeModel>{
            "key": "Breeding",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(217, <GameAttributeModel>{
            "key": "Lab",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(218, <GameAttributeModel>{
            "key": "Captains",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(219, <GameAttributeModel>{
            "key": "Boats",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(220, <GameAttributeModel>{
            "key": "Sailing",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(221, <GameAttributeModel>{
            "key": "SailChests",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(222, <GameAttributeModel>{
            "key": "Gaming",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(223, <GameAttributeModel>{
            "key": "GamingSprout",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(224, <GameAttributeModel>{
            "key": "Divinity",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(225, <GameAttributeModel>{
            "key": "Atoms",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(226, <GameAttributeModel>{
            "key": "PrinterXtra",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(227, <GameAttributeModel>{
            "key": "Rift",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(228, <GameAttributeModel>{
            "key": "WeeklyBoss",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(229, <GameAttributeModel>{
            "key": "Dream",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(230, <GameAttributeModel>{
            "key": "FarmPlot",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(231, <GameAttributeModel>{
            "key": "FarmCrop",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(232, <GameAttributeModel>{
            "key": "FarmUpg",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(233, <GameAttributeModel>{
            "key": "Ninja",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(234, <GameAttributeModel>{
            "key": "Summon",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(235, <GameAttributeModel>{
            "key": "KRbest",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(236, <GameAttributeModel>{
            "key": "FarmRank",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(237, <GameAttributeModel>{
            "key": "Holes",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(238, <GameAttributeModel>{
            "key": "Grimoire",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(239, <GameAttributeModel>{
            "key": "Ribbon",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(240, <GameAttributeModel>{
            "key": "UpgVault",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(241, <GameAttributeModel>{
            "key": "Jars",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(242, <GameAttributeModel>{
            "key": "Compass",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(243, <GameAttributeModel>{
            "key": "Arcane",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(244, <GameAttributeModel>{
            "key": "MapBon",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(245, <GameAttributeModel>{
            "key": "Tess",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(246, <GameAttributeModel>{
            "key": "Spelunk",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(247, <GameAttributeModel>{
            "key": "Bubba",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(248, <GameAttributeModel>{
            "key": "Research",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(249, <GameAttributeModel>{
            "key": "Sushi",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(250, <GameAttributeModel>{
            "key": "GreenStacks",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(251, <GameAttributeModel>{
            "key": "CookMaster",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(252, <GameAttributeModel>{
            "key": "RoyalG",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(253, <GameAttributeModel>{
            "key": "RoyalMaps",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(254, <GameAttributeModel>{
            "key": "Menagerie",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(255, <GameAttributeModel>{
            "key": "ResFund",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(256, <GameAttributeModel>{
            "key": "DailyGiftPlush",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        }),
        new GameAttributeBase(257, <GameAttributeModel>{
            "key": "DailyGifts",
            "kind": "list",
            "startsNumber": undefined,
            "startsText": "",
            "startingLength": 0,
            "values": [],
            "entries": []
        })    
]
}

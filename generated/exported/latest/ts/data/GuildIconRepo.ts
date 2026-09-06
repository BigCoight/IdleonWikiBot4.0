import { GameText } from '../model/gameText';
import { GuildIconModel } from '../model/guildIconModel';

export class GuildIconBase { constructor(public index: number, public data: GuildIconModel) { } }



export const initGuildIconRepo = () => {
    return [    
        new GuildIconBase(0, <GuildIconModel>{
            "shape": new GameText("Time_Candy"),
            "colour": new GameText("Blue"),
            "index": 0
        }),
        new GuildIconBase(1, <GuildIconModel>{
            "shape": new GameText("Time_Candy"),
            "colour": new GameText("Red"),
            "index": 1
        }),
        new GuildIconBase(2, <GuildIconModel>{
            "shape": new GameText("Time_Candy"),
            "colour": new GameText("Green"),
            "index": 2
        }),
        new GuildIconBase(3, <GuildIconModel>{
            "shape": new GameText("Time_Candy"),
            "colour": new GameText("Jazzy"),
            "index": 3
        }),
        new GuildIconBase(4, <GuildIconModel>{
            "shape": new GameText("Time_Candy"),
            "colour": new GameText("Blue_Again"),
            "index": 4
        }),
        new GuildIconBase(5, <GuildIconModel>{
            "shape": new GameText("Time_Candy"),
            "colour": new GameText("Pink"),
            "index": 5
        }),
        new GuildIconBase(6, <GuildIconModel>{
            "shape": new GameText("Santa_Hat"),
            "colour": new GameText("Red"),
            "index": 6
        }),
        new GuildIconBase(7, <GuildIconModel>{
            "shape": new GameText("Santa_Hat"),
            "colour": new GameText("Green"),
            "index": 7
        }),
        new GuildIconBase(8, <GuildIconModel>{
            "shape": new GameText("Santa_Hat"),
            "colour": new GameText("Blue"),
            "index": 8
        }),
        new GuildIconBase(9, <GuildIconModel>{
            "shape": new GameText("Santa_Hat"),
            "colour": new GameText("Coal"),
            "index": 9
        }),
        new GuildIconBase(10, <GuildIconModel>{
            "shape": new GameText("Santa_Hat"),
            "colour": new GameText("Yellow"),
            "index": 10
        }),
        new GuildIconBase(11, <GuildIconModel>{
            "shape": new GameText("Potion"),
            "colour": new GameText("Red"),
            "index": 11
        }),
        new GuildIconBase(12, <GuildIconModel>{
            "shape": new GameText("Potion"),
            "colour": new GameText("Yellow"),
            "index": 12
        }),
        new GuildIconBase(13, <GuildIconModel>{
            "shape": new GameText("Potion"),
            "colour": new GameText("Green"),
            "index": 13
        }),
        new GuildIconBase(14, <GuildIconModel>{
            "shape": new GameText("Potion"),
            "colour": new GameText("Blue"),
            "index": 14
        }),
        new GuildIconBase(15, <GuildIconModel>{
            "shape": new GameText("Potion"),
            "colour": new GameText("Purple"),
            "index": 15
        }),
        new GuildIconBase(16, <GuildIconModel>{
            "shape": new GameText("Potion"),
            "colour": new GameText("White"),
            "index": 16
        }),
        new GuildIconBase(17, <GuildIconModel>{
            "shape": new GameText("Spiral"),
            "colour": new GameText("Red"),
            "index": 17
        }),
        new GuildIconBase(18, <GuildIconModel>{
            "shape": new GameText("Spiral"),
            "colour": new GameText("Orange"),
            "index": 18
        }),
        new GuildIconBase(19, <GuildIconModel>{
            "shape": new GameText("Spiral"),
            "colour": new GameText("Yellow"),
            "index": 19
        }),
        new GuildIconBase(20, <GuildIconModel>{
            "shape": new GameText("Spiral"),
            "colour": new GameText("Green"),
            "index": 20
        }),
        new GuildIconBase(21, <GuildIconModel>{
            "shape": new GameText("Spiral"),
            "colour": new GameText("Cyan"),
            "index": 21
        }),
        new GuildIconBase(22, <GuildIconModel>{
            "shape": new GameText("Spiral"),
            "colour": new GameText("Purple"),
            "index": 22
        }),
        new GuildIconBase(23, <GuildIconModel>{
            "shape": new GameText("Spiral"),
            "colour": new GameText("Black"),
            "index": 23
        }),
        new GuildIconBase(24, <GuildIconModel>{
            "shape": new GameText("Spiral"),
            "colour": new GameText("White"),
            "index": 24
        }),
        new GuildIconBase(25, <GuildIconModel>{
            "shape": new GameText("Letter"),
            "colour": new GameText("H"),
            "index": 25
        }),
        new GuildIconBase(26, <GuildIconModel>{
            "shape": new GameText("Letter"),
            "colour": new GameText("C"),
            "index": 26
        }),
        new GuildIconBase(27, <GuildIconModel>{
            "shape": new GameText("Letter"),
            "colour": new GameText("A"),
            "index": 27
        }),
        new GuildIconBase(28, <GuildIconModel>{
            "shape": new GameText("Letter"),
            "colour": new GameText("F"),
            "index": 28
        }),
        new GuildIconBase(29, <GuildIconModel>{
            "shape": new GameText("Letter"),
            "colour": new GameText("E"),
            "index": 29
        }),
        new GuildIconBase(30, <GuildIconModel>{
            "shape": new GameText("Letter"),
            "colour": new GameText("1"),
            "index": 30
        }),
        new GuildIconBase(31, <GuildIconModel>{
            "shape": new GameText("Letter"),
            "colour": new GameText("Negative_7"),
            "index": 31
        }),
        new GuildIconBase(32, <GuildIconModel>{
            "shape": new GameText("Emoji"),
            "colour": new GameText("Laugh"),
            "index": 32
        }),
        new GuildIconBase(33, <GuildIconModel>{
            "shape": new GameText("Emoji"),
            "colour": new GameText("2Cool4Skool"),
            "index": 33
        }),
        new GuildIconBase(34, <GuildIconModel>{
            "shape": new GameText("Emoji"),
            "colour": new GameText("Sicko"),
            "index": 34
        }),
        new GuildIconBase(35, <GuildIconModel>{
            "shape": new GameText("Emoji"),
            "colour": new GameText("Big_Sad"),
            "index": 35
        }),
        new GuildIconBase(36, <GuildIconModel>{
            "shape": new GameText("Emoji"),
            "colour": new GameText("Yooo"),
            "index": 36
        }),
        new GuildIconBase(37, <GuildIconModel>{
            "shape": new GameText("Emoji"),
            "colour": new GameText("Hmm"),
            "index": 37
        }),
        new GuildIconBase(38, <GuildIconModel>{
            "shape": new GameText("Emoji"),
            "colour": new GameText("Happy_Face"),
            "index": 38
        }),
        new GuildIconBase(39, <GuildIconModel>{
            "shape": new GameText("Star"),
            "colour": new GameText("Bronze"),
            "index": 39
        }),
        new GuildIconBase(40, <GuildIconModel>{
            "shape": new GameText("Star"),
            "colour": new GameText("Silver"),
            "index": 40
        }),
        new GuildIconBase(41, <GuildIconModel>{
            "shape": new GameText("Star"),
            "colour": new GameText("Gold"),
            "index": 41
        }),
        new GuildIconBase(42, <GuildIconModel>{
            "shape": new GameText("Star"),
            "colour": new GameText("Diamond"),
            "index": 42
        }),
        new GuildIconBase(43, <GuildIconModel>{
            "shape": new GameText("Battle"),
            "colour": new GameText("Skull"),
            "index": 43
        }),
        new GuildIconBase(44, <GuildIconModel>{
            "shape": new GameText("Battle"),
            "colour": new GameText("Sword"),
            "index": 44
        }),
        new GuildIconBase(45, <GuildIconModel>{
            "shape": new GameText("Battle"),
            "colour": new GameText("Bow"),
            "index": 45
        }),
        new GuildIconBase(46, <GuildIconModel>{
            "shape": new GameText("Battle"),
            "colour": new GameText("Magic"),
            "index": 46
        }),
        new GuildIconBase(47, <GuildIconModel>{
            "shape": new GameText("Battle"),
            "colour": new GameText("Rune_Scim"),
            "index": 47
        }),
        new GuildIconBase(48, <GuildIconModel>{
            "shape": new GameText("Duck"),
            "colour": new GameText("Normal"),
            "index": 48
        }),
        new GuildIconBase(49, <GuildIconModel>{
            "shape": new GameText("Duck"),
            "colour": new GameText("Untitled"),
            "index": 49
        }),
        new GuildIconBase(50, <GuildIconModel>{
            "shape": new GameText("Duck"),
            "colour": new GameText("Mallard"),
            "index": 50
        }),
        new GuildIconBase(51, <GuildIconModel>{
            "shape": new GameText("Duck"),
            "colour": new GameText("Rubber"),
            "index": 51
        }),
        new GuildIconBase(52, <GuildIconModel>{
            "shape": new GameText("Duck"),
            "colour": new GameText("Fried"),
            "index": 52
        }),
        new GuildIconBase(53, <GuildIconModel>{
            "shape": new GameText("Medal"),
            "colour": new GameText("Bronze"),
            "index": 53
        }),
        new GuildIconBase(54, <GuildIconModel>{
            "shape": new GameText("Medal"),
            "colour": new GameText("Gold"),
            "index": 54
        }),
        new GuildIconBase(55, <GuildIconModel>{
            "shape": new GameText("Medal"),
            "colour": new GameText("Diamond"),
            "index": 55
        }),
        new GuildIconBase(56, <GuildIconModel>{
            "shape": new GameText("Musical"),
            "colour": new GameText("Eighth"),
            "index": 56
        }),
        new GuildIconBase(57, <GuildIconModel>{
            "shape": new GameText("Musical"),
            "colour": new GameText("Sixteenth"),
            "index": 57
        }),
        new GuildIconBase(58, <GuildIconModel>{
            "shape": new GameText("Musical"),
            "colour": new GameText("Tuba"),
            "index": 58
        }),
        new GuildIconBase(59, <GuildIconModel>{
            "shape": new GameText("Musical"),
            "colour": new GameText("Keyboard"),
            "index": 59
        }),
        new GuildIconBase(60, <GuildIconModel>{
            "shape": new GameText("Musical"),
            "colour": new GameText("Lute"),
            "index": 60
        }),
        new GuildIconBase(61, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Bloque"),
            "index": 61
        }),
        new GuildIconBase(62, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Sundae"),
            "index": 62
        }),
        new GuildIconBase(63, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Burgur"),
            "index": 63
        }),
        new GuildIconBase(64, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Meat"),
            "index": 64
        }),
        new GuildIconBase(65, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Pizza"),
            "index": 65
        }),
        new GuildIconBase(66, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Dawg"),
            "index": 66
        }),
        new GuildIconBase(67, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Lolly"),
            "index": 67
        }),
        new GuildIconBase(68, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Cupcake"),
            "index": 68
        }),
        new GuildIconBase(69, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Cake"),
            "index": 69
        }),
        new GuildIconBase(70, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Yummy_Corn"),
            "index": 70
        }),
        new GuildIconBase(71, <GuildIconModel>{
            "shape": new GameText("Food"),
            "colour": new GameText("Egg"),
            "index": 71
        }),
        new GuildIconBase(72, <GuildIconModel>{
            "shape": new GameText("Casino"),
            "colour": new GameText("Red"),
            "index": 72
        }),
        new GuildIconBase(73, <GuildIconModel>{
            "shape": new GameText("Casino"),
            "colour": new GameText("Green"),
            "index": 73
        }),
        new GuildIconBase(74, <GuildIconModel>{
            "shape": new GameText("Casino"),
            "colour": new GameText("Black"),
            "index": 74
        }),
        new GuildIconBase(75, <GuildIconModel>{
            "shape": new GameText("Casino"),
            "colour": new GameText("Diamond"),
            "index": 75
        }),
        new GuildIconBase(76, <GuildIconModel>{
            "shape": new GameText("Casino"),
            "colour": new GameText("Heart"),
            "index": 76
        }),
        new GuildIconBase(77, <GuildIconModel>{
            "shape": new GameText("Casino"),
            "colour": new GameText("Spade"),
            "index": 77
        }),
        new GuildIconBase(78, <GuildIconModel>{
            "shape": new GameText("Casino"),
            "colour": new GameText("Club"),
            "index": 78
        }),
        new GuildIconBase(79, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Pigchamp"),
            "index": 79
        }),
        new GuildIconBase(80, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Moo_Cow"),
            "index": 80
        }),
        new GuildIconBase(81, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Oink_Pig"),
            "index": 81
        }),
        new GuildIconBase(82, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Snake"),
            "index": 82
        }),
        new GuildIconBase(83, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Giftmas_Blob"),
            "index": 83
        }),
        new GuildIconBase(84, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Heart_Blob"),
            "index": 84
        }),
        new GuildIconBase(85, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("TP_Pete"),
            "index": 85
        }),
        new GuildIconBase(86, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Crow"),
            "index": 86
        }),
        new GuildIconBase(87, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Dog"),
            "index": 87
        }),
        new GuildIconBase(88, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Doge"),
            "index": 88
        }),
        new GuildIconBase(89, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Bandit_Bob"),
            "index": 89
        }),
        new GuildIconBase(90, <GuildIconModel>{
            "shape": new GameText("Characters"),
            "colour": new GameText("Piggy_Bank"),
            "index": 90
        }),
        new GuildIconBase(91, <GuildIconModel>{
            "shape": new GameText("Celestial"),
            "colour": new GameText("Crescent"),
            "index": 91
        }),
        new GuildIconBase(92, <GuildIconModel>{
            "shape": new GameText("Celestial"),
            "colour": new GameText("Moon"),
            "index": 92
        }),
        new GuildIconBase(93, <GuildIconModel>{
            "shape": new GameText("Celestial"),
            "colour": new GameText("Sun"),
            "index": 93
        }),
        new GuildIconBase(94, <GuildIconModel>{
            "shape": new GameText("Celestial"),
            "colour": new GameText("Cloud"),
            "index": 94
        }),
        new GuildIconBase(95, <GuildIconModel>{
            "shape": new GameText("Celestial"),
            "colour": new GameText("Lightning"),
            "index": 95
        }),
        new GuildIconBase(96, <GuildIconModel>{
            "shape": new GameText("Celestial"),
            "colour": new GameText("Rain"),
            "index": 96
        }),
        new GuildIconBase(97, <GuildIconModel>{
            "shape": new GameText("Celestial"),
            "colour": new GameText("Earth"),
            "index": 97
        }),
        new GuildIconBase(98, <GuildIconModel>{
            "shape": new GameText("Celestial"),
            "colour": new GameText("Snowflake"),
            "index": 98
        }),
        new GuildIconBase(99, <GuildIconModel>{
            "shape": new GameText("Celestial"),
            "colour": new GameText("Fireflake"),
            "index": 99
        }),
        new GuildIconBase(100, <GuildIconModel>{
            "shape": new GameText("Paint_Glob"),
            "colour": new GameText("Sunset"),
            "index": 100
        }),
        new GuildIconBase(101, <GuildIconModel>{
            "shape": new GameText("Paint_Glob"),
            "colour": new GameText("Iridium"),
            "index": 101
        }),
        new GuildIconBase(102, <GuildIconModel>{
            "shape": new GameText("Paint_Glob"),
            "colour": new GameText("Malestrom"),
            "index": 102
        }),
        new GuildIconBase(103, <GuildIconModel>{
            "shape": new GameText("Paint_Glob"),
            "colour": new GameText("Greyscale"),
            "index": 103
        }),
        new GuildIconBase(104, <GuildIconModel>{
            "shape": new GameText("Treasures"),
            "colour": new GameText("Angry_Traveler"),
            "index": 104
        }),
        new GuildIconBase(105, <GuildIconModel>{
            "shape": new GameText("Treasures"),
            "colour": new GameText("Meh_Traveler"),
            "index": 105
        }),
        new GuildIconBase(106, <GuildIconModel>{
            "shape": new GameText("Treasures"),
            "colour": new GameText("Happy_Traveler"),
            "index": 106
        }),
        new GuildIconBase(107, <GuildIconModel>{
            "shape": new GameText("Treasures"),
            "colour": new GameText("Rupee"),
            "index": 107
        }),
        new GuildIconBase(108, <GuildIconModel>{
            "shape": new GameText("Treasures"),
            "colour": new GameText("Blupee"),
            "index": 108
        }),
        new GuildIconBase(109, <GuildIconModel>{
            "shape": new GameText("Treasures"),
            "colour": new GameText("Greepee"),
            "index": 109
        }),
        new GuildIconBase(110, <GuildIconModel>{
            "shape": new GameText("Treasures"),
            "colour": new GameText("Idle"),
            "index": 110
        }),
        new GuildIconBase(111, <GuildIconModel>{
            "shape": new GameText("Treasures"),
            "colour": new GameText("Bar"),
            "index": 111
        }),
        new GuildIconBase(112, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Tree"),
            "index": 113
        }),
        new GuildIconBase(113, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Bonsai"),
            "index": 114
        }),
        new GuildIconBase(114, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Alchemy"),
            "index": 115
        }),
        new GuildIconBase(115, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Leaf"),
            "index": 116
        }),
        new GuildIconBase(116, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Leafhole"),
            "index": 117
        }),
        new GuildIconBase(117, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Rose"),
            "index": 118
        }),
        new GuildIconBase(118, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Frose"),
            "index": 119
        }),
        new GuildIconBase(119, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Bobjoepickle"),
            "index": 120
        }),
        new GuildIconBase(120, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Gem_Pls_Buy"),
            "index": 121
        }),
        new GuildIconBase(121, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Thingy"),
            "index": 122
        }),
        new GuildIconBase(122, <GuildIconModel>{
            "shape": new GameText("ETC"),
            "colour": new GameText("Lucky_Clover"),
            "index": 123
        })    
]
}

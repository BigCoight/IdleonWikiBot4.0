import { ButtonTaskModel } from '../model/buttonTaskModel';

export class ButtonTaskBase { constructor(public index: number, public data: ButtonTaskModel) { } }



export const initButtonTaskRepo = () => {
    return [    
        new ButtonTaskBase(0, <ButtonTaskModel>{
            "index": 0,
            "description": "Have a total of { STR or more",
            "target": 1000,
            "scaling": "exponent",
            "scalingRate": 1.045,
            "x1": 0,
            "cycles": [
                34,
                56
            ]
        }),
        new ButtonTaskBase(1, <ButtonTaskModel>{
            "index": 1,
            "description": "Have a total of { AGI or more",
            "target": 1000,
            "scaling": "exponent",
            "scalingRate": 1.045,
            "x1": 0,
            "cycles": [
                15,
                73
            ]
        }),
        new ButtonTaskBase(2, <ButtonTaskModel>{
            "index": 2,
            "description": "Have a total of { WIS or more",
            "target": 1000,
            "scaling": "exponent",
            "scalingRate": 1.045,
            "x1": 0,
            "cycles": [
                16,
                48
            ]
        }),
        new ButtonTaskBase(3, <ButtonTaskModel>{
            "index": 3,
            "description": "Have a total of { LUK or more",
            "target": 400,
            "scaling": "exponent",
            "scalingRate": 1.04,
            "x1": 0,
            "cycles": [
                6,
                86
            ]
        }),
        new ButtonTaskBase(4, <ButtonTaskModel>{
            "index": 4,
            "description": "Have { of the 1st type of Deathbringer Bones in your Grimoire",
            "target": 5000,
            "scaling": "exponent",
            "scalingRate": 1.18,
            "x1": 0,
            "cycles": [
                29,
                61
            ]
        }),
        new ButtonTaskBase(5, <ButtonTaskModel>{
            "index": 5,
            "description": "Have { of the 2nd type of Windwalker Dust in your Compass",
            "target": 3000,
            "scaling": "exponent",
            "scalingRate": 1.16,
            "x1": 0,
            "cycles": [
                26,
                69
            ]
        }),
        new ButtonTaskBase(6, <ButtonTaskModel>{
            "index": 6,
            "description": "Have { of the 3rd type of Arcane Cultist Tachyon in your Tesseract",
            "target": 1500,
            "scaling": "exponent",
            "scalingRate": 1.14,
            "x1": 0,
            "cycles": [
                3,
                55
            ]
        }),
        new ButtonTaskBase(7, <ButtonTaskModel>{
            "index": 7,
            "description": "Have { of the 4rd type of Arcane Cultist Tachyon in your Tesseract",
            "target": 1000,
            "scaling": "exponent",
            "scalingRate": 1.12,
            "x1": 0,
            "cycles": [
                41,
                81
            ]
        }),
        new ButtonTaskBase(8, <ButtonTaskModel>{
            "index": 8,
            "description": "Level up your DRAGON Statue to at least LV {",
            "target": 100,
            "scaling": "linear",
            "scalingRate": 1.5,
            "x1": 1,
            "cycles": [
                42,
                77
            ]
        }),
        new ButtonTaskBase(9, <ButtonTaskModel>{
            "index": 9,
            "description": "Level up your MINING Statue to at least LV {",
            "target": 100,
            "scaling": "linear",
            "scalingRate": 1.5,
            "x1": 1,
            "cycles": [
                20,
                21
            ]
        }),
        new ButtonTaskBase(10, <ButtonTaskModel>{
            "index": 10,
            "description": "Level up your LUMBERBOB Statue to at least LV {",
            "target": 100,
            "scaling": "linear",
            "scalingRate": 1.5,
            "x1": 1,
            "cycles": [
                60,
                68
            ]
        }),
        new ButtonTaskBase(11, <ButtonTaskModel>{
            "index": 11,
            "description": "Level up your OCEANMAN Statue to at least LV {",
            "target": 100,
            "scaling": "linear",
            "scalingRate": 1.5,
            "x1": 1,
            "cycles": [
                9,
                10
            ]
        }),
        new ButtonTaskBase(12, <ButtonTaskModel>{
            "index": 12,
            "description": "Level up your OL RELIABLE Statue to at least LV {",
            "target": 100,
            "scaling": "linear",
            "scalingRate": 1.5,
            "x1": 1,
            "cycles": [
                47,
                51
            ]
        }),
        new ButtonTaskBase(13, <ButtonTaskModel>{
            "index": 13,
            "description": "Level up your BOX Statue to at least LV {",
            "target": 100,
            "scaling": "linear",
            "scalingRate": 1.5,
            "x1": 1,
            "cycles": [
                25,
                36
            ]
        }),
        new ButtonTaskBase(14, <ButtonTaskModel>{
            "index": 14,
            "description": "Level up your TWOSOUL Statue to at least LV {",
            "target": 100,
            "scaling": "linear",
            "scalingRate": 1.5,
            "x1": 1,
            "cycles": [
                19,
                82
            ]
        }),
        new ButtonTaskBase(15, <ButtonTaskModel>{
            "index": 15,
            "description": "Have a {x Class EXP multi or higher",
            "target": 100,
            "scaling": "exponent",
            "scalingRate": 1.15,
            "x1": 0,
            "cycles": [
                2,
                33
            ]
        }),
        new ButtonTaskBase(16, <ButtonTaskModel>{
            "index": 16,
            "description": "Have a {x Drop Rate multi or higher",
            "target": 25,
            "scaling": "exponent",
            "scalingRate": 1.031,
            "x1": 0,
            "cycles": [
                18,
                76
            ]
        }),
        new ButtonTaskBase(17, <ButtonTaskModel>{
            "index": 17,
            "description": "Level up your Crystallin Stamp to at least LV {",
            "target": 25,
            "scaling": "linear",
            "scalingRate": 1.6,
            "x1": 1,
            "cycles": [
                46,
                65
            ]
        }),
        new ButtonTaskBase(18, <ButtonTaskModel>{
            "index": 18,
            "description": "Level up your Roid Ragin Bubble to at least LV {",
            "target": 200,
            "scaling": "exponent",
            "scalingRate": 1.035,
            "x1": 0,
            "cycles": [
                30,
                92
            ]
        }),
        new ButtonTaskBase(19, <ButtonTaskModel>{
            "index": 19,
            "description": "Level up your Swift Steppin Bubble to at least LV {",
            "target": 200,
            "scaling": "exponent",
            "scalingRate": 1.035,
            "x1": 0,
            "cycles": [
                7,
                64
            ]
        }),
        new ButtonTaskBase(20, <ButtonTaskModel>{
            "index": 20,
            "description": "Level up your Stable Jenius Bubble to at least LV {",
            "target": 200,
            "scaling": "exponent",
            "scalingRate": 1.035,
            "x1": 0,
            "cycles": [
                39,
                85
            ]
        }),
        new ButtonTaskBase(21, <ButtonTaskModel>{
            "index": 21,
            "description": "Have a Construction Build Rate of at least {/hr",
            "target": 50000000,
            "scaling": "exponent",
            "scalingRate": 1.13,
            "x1": 0,
            "cycles": [
                40,
                75
            ]
        }),
        new ButtonTaskBase(22, <ButtonTaskModel>{
            "index": 22,
            "description": "Have a 3d Printer sample of Copper Ore of at least {/hr",
            "target": 100000,
            "scaling": "exponent",
            "scalingRate": 1.15,
            "x1": 0,
            "cycles": [
                17,
                52
            ]
        }),
        new ButtonTaskBase(23, <ButtonTaskModel>{
            "index": 23,
            "description": "Save up { Feathers for your pal Orion",
            "target": 1000000000,
            "scaling": "exponent",
            "scalingRate": 1.5,
            "x1": 0,
            "cycles": [
                14,
                72
            ]
        }),
        new ButtonTaskBase(24, <ButtonTaskModel>{
            "index": 24,
            "description": "Have a total of { Waves, according to your Miniature Soul Apparatus",
            "target": 500,
            "scaling": "linear",
            "scalingRate": 3.5,
            "x1": 1,
            "cycles": [
                11,
                58
            ]
        }),
        new ButtonTaskBase(25, <ButtonTaskModel>{
            "index": 25,
            "description": "Have a Breeding Mob with at least { power in your 1st storage slot",
            "target": 25000,
            "scaling": "exponent",
            "scalingRate": 1.023,
            "x1": 0,
            "cycles": [
                57,
                88
            ]
        }),
        new ButtonTaskBase(26, <ButtonTaskModel>{
            "index": 26,
            "description": "Have a Foraging Speed of at least { in the Desert Oasis Breeding grounds",
            "target": 100000,
            "scaling": "exponent",
            "scalingRate": 1.047,
            "x1": 0,
            "cycles": [
                22,
                28
            ]
        }),
        new ButtonTaskBase(27, <ButtonTaskModel>{
            "index": 27,
            "description": "Put a Tier { or better Ribbon on Yumi Peachring in Cooking",
            "target": 5,
            "scaling": "step",
            "scalingRate": 20,
            "x1": 1,
            "cycles": [
                79,
                80
            ]
        }),
        new ButtonTaskBase(28, <ButtonTaskModel>{
            "index": 28,
            "description": "Level up your Sausy Sausage meal to at least LV {",
            "target": 25,
            "scaling": "step",
            "scalingRate": 2.5,
            "x1": 1,
            "cycles": [
                4,
                31
            ]
        }),
        new ButtonTaskBase(29, <ButtonTaskModel>{
            "index": 29,
            "description": "Have a Tome Score of at least { PTS",
            "target": 5000,
            "scaling": "exponent",
            "scalingRate": 1.011,
            "x1": 0,
            "cycles": [
                66,
                94
            ]
        }),
        new ButtonTaskBase(30, <ButtonTaskModel>{
            "index": 30,
            "description": "Reach Laboratory LV { or higher",
            "target": 100,
            "scaling": "linear",
            "scalingRate": 3,
            "x1": 1,
            "cycles": [
                44,
                67
            ]
        }),
        new ButtonTaskBase(31, <ButtonTaskModel>{
            "index": 31,
            "description": "Reach Sneaking LV { or higher",
            "target": 200,
            "scaling": "linear",
            "scalingRate": 4.3,
            "x1": 1,
            "cycles": [
                23,
                49
            ]
        }),
        new ButtonTaskBase(32, <ButtonTaskModel>{
            "index": 32,
            "description": "Reach Spelunking LV { or higher",
            "target": 25,
            "scaling": "linear",
            "scalingRate": 1.3,
            "x1": 1,
            "cycles": [
                1,
                78
            ]
        }),
        new ButtonTaskBase(33, <ButtonTaskModel>{
            "index": 33,
            "description": "Reach Mining LV { or higher",
            "target": 75,
            "scaling": "step",
            "scalingRate": 2,
            "x1": 1,
            "cycles": [
                53,
                62
            ]
        }),
        new ButtonTaskBase(34, <ButtonTaskModel>{
            "index": 34,
            "description": "Reach Choppin LV { or higher",
            "target": 75,
            "scaling": "step",
            "scalingRate": 2,
            "x1": 1,
            "cycles": [
                5,
                32
            ]
        }),
        new ButtonTaskBase(35, <ButtonTaskModel>{
            "index": 35,
            "description": "Reach Divinity LV { or higher",
            "target": 100,
            "scaling": "linear",
            "scalingRate": 2.5,
            "x1": 1,
            "cycles": [
                37,
                87
            ]
        }),
        new ButtonTaskBase(36, <ButtonTaskModel>{
            "index": 36,
            "description": "Save up { Divinity PTS",
            "target": 1000000,
            "scaling": "exponent",
            "scalingRate": 1.1,
            "x1": 0,
            "cycles": [
                70,
                84
            ]
        }),
        new ButtonTaskBase(37, <ButtonTaskModel>{
            "index": 37,
            "description": "Save up { bars of gold in Sailing",
            "target": 1000000,
            "scaling": "exponent",
            "scalingRate": 1.13,
            "x1": 0,
            "cycles": [
                13,
                54
            ]
        }),
        new ButtonTaskBase(38, <ButtonTaskModel>{
            "index": 38,
            "description": "Have a total Artifact Find Chance multi of {x or higher in Sailing",
            "target": 1000,
            "scaling": "exponent",
            "scalingRate": 1.037,
            "x1": 0,
            "cycles": [
                12,
                91
            ]
        }),
        new ButtonTaskBase(39, <ButtonTaskModel>{
            "index": 39,
            "description": "Save up { Gaming Bits",
            "target": 1000000000,
            "scaling": "exponent",
            "scalingRate": 3,
            "x1": 0,
            "cycles": [
                59,
                71
            ]
        }),
        new ButtonTaskBase(40, <ButtonTaskModel>{
            "index": 40,
            "description": "Evolve a total of { Plants in Gaming, as shown by your Elegant Seashell",
            "target": 1000,
            "scaling": "exponent",
            "scalingRate": 1.042,
            "x1": 0,
            "cycles": [
                38,
                90
            ]
        }),
        new ButtonTaskBase(41, <ButtonTaskModel>{
            "index": 41,
            "description": "Have a total Palette Multi of {x or higher in Gaming",
            "target": 10,
            "scaling": "exponent",
            "scalingRate": 1.021,
            "x1": 0,
            "cycles": [
                27,
                74
            ]
        }),
        new ButtonTaskBase(42, <ButtonTaskModel>{
            "index": 42,
            "description": "Find at least { items, as shown by the Slab",
            "target": 500,
            "scaling": "linear",
            "scalingRate": 6,
            "x1": 1,
            "cycles": [
                0,
                43
            ]
        }),
        new ButtonTaskBase(43, <ButtonTaskModel>{
            "index": 43,
            "description": "Save up { White Essence in Summoning",
            "target": 1000000000,
            "scaling": "exponent",
            "scalingRate": 1.3,
            "x1": 0,
            "cycles": [
                95
            ]
        }),
        new ButtonTaskBase(44, <ButtonTaskModel>{
            "index": 44,
            "description": "Reach a total of { Total Career Wins in Summoning",
            "target": 50,
            "scaling": "linear",
            "scalingRate": 2,
            "x1": 1,
            "cycles": [
                83
            ]
        }),
        new ButtonTaskBase(45, <ButtonTaskModel>{
            "index": 45,
            "description": "Check a Crop Transfer Ticket worth at least { Magic Beans",
            "target": 10000,
            "scaling": "exponent",
            "scalingRate": 1.06,
            "x1": 0,
            "cycles": [
                50
            ]
        }),
        new ButtonTaskBase(46, <ButtonTaskModel>{
            "index": 46,
            "description": "Save up { Jade from the Ninja Castle",
            "target": 1000000,
            "scaling": "exponent",
            "scalingRate": 2.5,
            "x1": 0,
            "cycles": [
                98
            ]
        }),
        new ButtonTaskBase(47, <ButtonTaskModel>{
            "index": 47,
            "description": "Have a total of {% Golden Food Bonus, as shown by The Beanstalk",
            "target": 500,
            "scaling": "linear",
            "scalingRate": 100,
            "x1": 1,
            "cycles": [
                24
            ]
        }),
        new ButtonTaskBase(48, <ButtonTaskModel>{
            "index": 48,
            "description": "Find a total of { Crops, as shown by your Crop Scientist",
            "target": 70,
            "scaling": "linear",
            "scalingRate": 1,
            "x1": 1,
            "cycles": [
                89
            ]
        }),
        new ButtonTaskBase(49, <ButtonTaskModel>{
            "index": 49,
            "description": "Have a max damage range of { crystal damage, as shown in Player Info",
            "target": 100,
            "scaling": "exponent",
            "scalingRate": 1.09,
            "x1": 0,
            "cycles": [
                97
            ]
        }),
        new ButtonTaskBase(50, <ButtonTaskModel>{
            "index": 50,
            "description": "Have a total Spelunking POW of { or more",
            "target": 1000000000,
            "scaling": "exponent",
            "scalingRate": 1.22,
            "x1": 0,
            "cycles": [
                93
            ]
        }),
        new ButtonTaskBase(51, <ButtonTaskModel>{
            "index": 51,
            "description": "Have a Best Depth of at least { in Chucklemire",
            "target": 40,
            "scaling": "step",
            "scalingRate": 2,
            "x1": 1,
            "cycles": [
                99
            ]
        }),
        new ButtonTaskBase(52, <ButtonTaskModel>{
            "index": 52,
            "description": "Save up { Coins in your inventory... like, money, those coins",
            "target": 1000000000,
            "scaling": "exponent",
            "scalingRate": 1.55,
            "x1": 0,
            "cycles": [
                45
            ]
        }),
        new ButtonTaskBase(53, <ButtonTaskModel>{
            "index": 53,
            "description": "Reach Showdown { or higher at the Emperor's Castle in World 6",
            "target": 25,
            "scaling": "step",
            "scalingRate": 2,
            "x1": 0,
            "cycles": [
                63
            ]
        }),
        new ButtonTaskBase(54, <ButtonTaskModel>{
            "index": 54,
            "description": "Save up { Bucks at your Sushi Station",
            "target": 1000000,
            "scaling": "exponent",
            "scalingRate": 1.34,
            "x1": 0,
            "cycles": [
                8
            ]
        }),
        new ButtonTaskBase(55, <ButtonTaskModel>{
            "index": 55,
            "description": "Save up { Fish for your pal Poppy",
            "target": 1000000000,
            "scaling": "exponent",
            "scalingRate": 1.28,
            "x1": 0,
            "cycles": [
                96
            ]
        }),
        new ButtonTaskBase(56, <ButtonTaskModel>{
            "index": 56,
            "description": "Save up { Meat Slices for best friend Bubba",
            "target": 1000000,
            "scaling": "exponent",
            "scalingRate": 1.15,
            "x1": 0,
            "cycles": [
                35
            ]
        })    
]
}

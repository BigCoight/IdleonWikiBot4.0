import { GameText } from '../model/gameText';
import { JadeEmporiumSlotModel } from '../model/jadeEmporiumSlotModel';

export class JadeEmporiumSlotBase { constructor(public index: number, public data: JadeEmporiumSlotModel) { } }



export const initJadeEmporiumOrderRepo = () => {
    return [    
        new JadeEmporiumSlotBase(0, <JadeEmporiumSlotModel>{
            "position": 0,
            "upgradeIndex": 0,
            "upgrade": new GameText("Quick_Ref_Access"),
            "price": 300
        }),
        new JadeEmporiumSlotBase(1, <JadeEmporiumSlotModel>{
            "position": 1,
            "upgradeIndex": 12,
            "upgrade": new GameText("MSA_Expander_I"),
            "price": 2018.52
        }),
        new JadeEmporiumSlotBase(2, <JadeEmporiumSlotModel>{
            "position": 2,
            "upgradeIndex": 5,
            "upgrade": new GameText("Level_Exemption"),
            "price": 8306.3232
        }),
        new JadeEmporiumSlotBase(3, <JadeEmporiumSlotModel>{
            "position": 3,
            "upgradeIndex": 8,
            "upgrade": new GameText("The_Artifact_Matrix"),
            "price": 29237.495616000004
        }),
        new JadeEmporiumSlotBase(4, <JadeEmporiumSlotModel>{
            "position": 4,
            "upgradeIndex": 22,
            "upgrade": new GameText("Crop_Depot_Scientist"),
            "price": 95334.39949824
        }),
        new JadeEmporiumSlotBase(5, <JadeEmporiumSlotModel>{
            "position": 5,
            "upgradeIndex": 27,
            "upgrade": new GameText("Reinforced_Science_Pencil"),
            "price": 297254.59335936
        }),
        new JadeEmporiumSlotBase(6, <JadeEmporiumSlotModel>{
            "position": 6,
            "upgradeIndex": 18,
            "upgrade": new GameText("Essence_Confetti"),
            "price": 900434.4679089931
        }),
        new JadeEmporiumSlotBase(7, <JadeEmporiumSlotModel>{
            "position": 7,
            "upgradeIndex": 1,
            "upgrade": new GameText("Gold_Food_Beanstalk"),
            "price": 2673737.2017572057
        }),
        new JadeEmporiumSlotBase(8, <JadeEmporiumSlotModel>{
            "position": 8,
            "upgradeIndex": 17,
            "upgrade": new GameText("Jade_Coin_Magnetism"),
            "price": 7825821.628152618
        }),
        new JadeEmporiumSlotBase(9, <JadeEmporiumSlotModel>{
            "position": 9,
            "upgradeIndex": 24,
            "upgrade": new GameText("Science_Pen"),
            "price": 22659559.187610283
        }),
        new JadeEmporiumSlotBase(10, <JadeEmporiumSlotModel>{
            "position": 10,
            "upgradeIndex": 19,
            "upgrade": new GameText("Shrine_Collective_Bargaining_Agreement"),
            "price": 65064778.74163517
        }),
        new JadeEmporiumSlotBase(11, <JadeEmporiumSlotModel>{
            "position": 11,
            "upgradeIndex": 25,
            "upgrade": new GameText("Science_Marker"),
            "price": 185590774.88264015
        }),
        new JadeEmporiumSlotBase(12, <JadeEmporiumSlotModel>{
            "position": 12,
            "upgradeIndex": 13,
            "upgrade": new GameText("MSA_Expander_II"),
            "price": 526518764.08774996
        }),
        new JadeEmporiumSlotBase(13, <JadeEmporiumSlotModel>{
            "position": 13,
            "upgradeIndex": 16,
            "upgrade": new GameText("No_Meal_Left_Behind"),
            "price": 1486978710.470063
        }),
        new JadeEmporiumSlotBase(14, <JadeEmporiumSlotModel>{
            "position": 14,
            "upgradeIndex": 26,
            "upgrade": new GameText("Science_Featherpen"),
            "price": 4183254385.157553
        }),
        new JadeEmporiumSlotBase(15, <JadeEmporiumSlotModel>{
            "position": 15,
            "upgradeIndex": 7,
            "upgrade": new GameText("Revenge_of_the_Pickle"),
            "price": 11728855708.922926
        }),
        new JadeEmporiumSlotBase(16, <JadeEmporiumSlotModel>{
            "position": 16,
            "upgradeIndex": 9,
            "upgrade": new GameText("The_Slab_Matrix"),
            "price": 32786134794.351467
        }),
        new JadeEmporiumSlotBase(17, <JadeEmporiumSlotModel>{
            "position": 17,
            "upgradeIndex": 23,
            "upgrade": new GameText("Science_Environmentally_Sourced_Pencil"),
            "price": 91399047387.54865
        }),
        new JadeEmporiumSlotBase(18, <JadeEmporiumSlotModel>{
            "position": 18,
            "upgradeIndex": 14,
            "upgrade": new GameText("MSA_Expander_III"),
            "price": 254159335694.03723
        }),
        new JadeEmporiumSlotBase(19, <JadeEmporiumSlotModel>{
            "position": 19,
            "upgradeIndex": 20,
            "upgrade": new GameText("Papa_Blob's_Quality_Guarantee"),
            "price": 705113781442.2388
        }),
        new JadeEmporiumSlotBase(20, <JadeEmporiumSlotModel>{
            "position": 20,
            "upgradeIndex": 28,
            "upgrade": new GameText("Science_Crayon"),
            "price": 1951919511674.787
        }),
        new JadeEmporiumSlotBase(21, <JadeEmporiumSlotModel>{
            "position": 21,
            "upgradeIndex": 2,
            "upgrade": new GameText("Supersized_Gold_Beanstacking"),
            "price": 5392174451133.548
        }),
        new JadeEmporiumSlotBase(22, <JadeEmporiumSlotModel>{
            "position": 22,
            "upgradeIndex": 3,
            "upgrade": new GameText("Charmed,_I'm_Sure"),
            "price": 14866435423496.701
        }),
        new JadeEmporiumSlotBase(23, <JadeEmporiumSlotModel>{
            "position": 23,
            "upgradeIndex": 15,
            "upgrade": new GameText("Deal_Sweetening"),
            "price": 40909682961694.125
        }),
        new JadeEmporiumSlotBase(24, <JadeEmporiumSlotModel>{
            "position": 24,
            "upgradeIndex": 10,
            "upgrade": new GameText("The_Spirit_Matrix"),
            "price": 112370588116246.05
        }),
        new JadeEmporiumSlotBase(25, <JadeEmporiumSlotModel>{
            "position": 25,
            "upgradeIndex": 11,
            "upgrade": new GameText("The_Crop_Matrix"),
            "price": 308115816772118.4
        }),
        new JadeEmporiumSlotBase(26, <JadeEmporiumSlotModel>{
            "position": 26,
            "upgradeIndex": 6,
            "upgrade": new GameText("Gaming_to_the_MAX"),
            "price": 843402905041792
        }),
        new JadeEmporiumSlotBase(27, <JadeEmporiumSlotModel>{
            "position": 27,
            "upgradeIndex": 21,
            "upgrade": new GameText("Chef_Geustloaf's_Cutting_Edge_Philosophy"),
            "price": 2304830349241355
        }),
        new JadeEmporiumSlotBase(28, <JadeEmporiumSlotModel>{
            "position": 28,
            "upgradeIndex": 35,
            "upgrade": new GameText("Sovereign_Artifacts"),
            "price": 6288500694327210
        }),
        new JadeEmporiumSlotBase(29, <JadeEmporiumSlotModel>{
            "position": 29,
            "upgradeIndex": 30,
            "upgrade": new GameText("New_Critter"),
            "price": 5.259182476889438e+16
        }),
        new JadeEmporiumSlotBase(30, <JadeEmporiumSlotModel>{
            "position": 30,
            "upgradeIndex": 34,
            "upgrade": new GameText("Brighter_Lighthouse_Bulb"),
            "price": 4.391706838630675e+17
        }),
        new JadeEmporiumSlotBase(31, <JadeEmporiumSlotModel>{
            "position": 31,
            "upgradeIndex": 37,
            "upgrade": new GameText("Laboratory_Bling"),
            "price": 3.661938184047181e+18
        }),
        new JadeEmporiumSlotBase(32, <JadeEmporiumSlotModel>{
            "position": 32,
            "upgradeIndex": 29,
            "upgrade": new GameText("Science_Paintbrush"),
            "price": 3.0490824168117137e+19
        }),
        new JadeEmporiumSlotBase(33, <JadeEmporiumSlotModel>{
            "position": 33,
            "upgradeIndex": 31,
            "upgrade": new GameText("Ionized_Sigils"),
            "price": 2.5352754092714095e+20
        }),
        new JadeEmporiumSlotBase(34, <JadeEmporiumSlotModel>{
            "position": 34,
            "upgradeIndex": 32,
            "upgrade": new GameText("The_Endercaptain"),
            "price": 2.1052116356572583e+21
        }),
        new JadeEmporiumSlotBase(35, <JadeEmporiumSlotModel>{
            "position": 35,
            "upgradeIndex": 4,
            "upgrade": new GameText("Mob_Cosplay_Craze"),
            "price": 1.7458114628156054e+22
        }),
        new JadeEmporiumSlotBase(36, <JadeEmporiumSlotModel>{
            "position": 36,
            "upgradeIndex": 36,
            "upgrade": new GameText("New_Bribes"),
            "price": 1.4459249279686715e+23
        }),
        new JadeEmporiumSlotBase(37, <JadeEmporiumSlotModel>{
            "position": 37,
            "upgradeIndex": 33,
            "upgrade": new GameText("True_Godly_Blessings"),
            "price": 1.1960694503439421e+24
        }),
        new JadeEmporiumSlotBase(38, <JadeEmporiumSlotModel>{
            "position": 38,
            "upgradeIndex": 38,
            "upgrade": new GameText("Science_Highlighter"),
            "price": 9.881987361367759e+24
        }),
        new JadeEmporiumSlotBase(39, <JadeEmporiumSlotModel>{
            "position": 39,
            "upgradeIndex": 39,
            "upgrade": new GameText("Emperor_Season_Pass"),
            "price": 1.304800134738075e+28
        }),
        new JadeEmporiumSlotBase(40, <JadeEmporiumSlotModel>{
            "position": 40,
            "upgradeIndex": 40,
            "upgrade": new GameText("Science_Fancy_Pen"),
            "price": 1.7208763928144255e+31
        }),
        new JadeEmporiumSlotBase(41, <JadeEmporiumSlotModel>{
            "position": 41,
            "upgradeIndex": 41,
            "upgrade": new GameText("Palette_Slot"),
            "price": 2.267123124073602e+34
        }),
        new JadeEmporiumSlotBase(42, <JadeEmporiumSlotModel>{
            "position": 42,
            "upgradeIndex": 42,
            "upgrade": new GameText("Another_Gallery_Podium"),
            "price": 2.983552217387991e+37
        }),
        new JadeEmporiumSlotBase(43, <JadeEmporiumSlotModel>{
            "position": 43,
            "upgradeIndex": 43,
            "upgrade": new GameText("Coral_Conservationism"),
            "price": 3.9222769329821743e+40
        }),
        new JadeEmporiumSlotBase(44, <JadeEmporiumSlotModel>{
            "position": 44,
            "upgradeIndex": 44,
            "upgrade": new GameText("Science_Chalk"),
            "price": 5.151118232007698e+43
        }),
        new JadeEmporiumSlotBase(45, <JadeEmporiumSlotModel>{
            "position": 45,
            "upgradeIndex": 45,
            "upgrade": new GameText("Depth_Charge_Disposal"),
            "price": 2.0274814473328748e+49
        }),
        new JadeEmporiumSlotBase(46, <JadeEmporiumSlotModel>{
            "position": 46,
            "upgradeIndex": 46,
            "upgrade": new GameText("Optimal_Optometry"),
            "price": 7.972507451525067e+54
        }),
        new JadeEmporiumSlotBase(47, <JadeEmporiumSlotModel>{
            "position": 47,
            "upgradeIndex": 47,
            "upgrade": new GameText("Menagerie_Maxxing"),
            "price": 3.132038616904392e+60
        }),
        new JadeEmporiumSlotBase(48, <JadeEmporiumSlotModel>{
            "position": 48,
            "upgradeIndex": 48,
            "upgrade": undefined,
            "price": undefined
        }),
        new JadeEmporiumSlotBase(49, <JadeEmporiumSlotModel>{
            "position": 49,
            "upgradeIndex": 49,
            "upgrade": undefined,
            "price": undefined
        }),
        new JadeEmporiumSlotBase(50, <JadeEmporiumSlotModel>{
            "position": 50,
            "upgradeIndex": 50,
            "upgrade": undefined,
            "price": undefined
        }),
        new JadeEmporiumSlotBase(51, <JadeEmporiumSlotModel>{
            "position": 51,
            "upgradeIndex": 51,
            "upgrade": undefined,
            "price": undefined
        }),
        new JadeEmporiumSlotBase(52, <JadeEmporiumSlotModel>{
            "position": 52,
            "upgradeIndex": 52,
            "upgrade": undefined,
            "price": undefined
        }),
        new JadeEmporiumSlotBase(53, <JadeEmporiumSlotModel>{
            "position": 53,
            "upgradeIndex": 53,
            "upgrade": undefined,
            "price": undefined
        }),
        new JadeEmporiumSlotBase(54, <JadeEmporiumSlotModel>{
            "position": 54,
            "upgradeIndex": 54,
            "upgrade": undefined,
            "price": undefined
        }),
        new JadeEmporiumSlotBase(55, <JadeEmporiumSlotModel>{
            "position": 55,
            "upgradeIndex": 55,
            "upgrade": undefined,
            "price": undefined
        })    
]
}

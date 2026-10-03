import { PostOfficeRewardModel } from '../model/postOfficeRewardModel';

export class PostOfficeRewardBase { constructor(public index: number, public data: PostOfficeRewardModel) { } }



export const initPostOfficeRewardRepo = () => {
    return [    
        new PostOfficeRewardBase(0, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 1,
            "item": "StoneA1",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.1362847222222222
        }),
        new PostOfficeRewardBase(1, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 2,
            "item": "StoneW1",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.1362847222222222
        }),
        new PostOfficeRewardBase(2, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 3,
            "item": "StoneT1",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.1362847222222222
        }),
        new PostOfficeRewardBase(3, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 4,
            "item": "FoodG1",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.1362847222222222
        }),
        new PostOfficeRewardBase(4, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 5,
            "item": "Peanut",
            "quantity": 50,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.1362847222222222
        }),
        new PostOfficeRewardBase(5, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 6,
            "item": "EquipmentStatues1",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.1362847222222222
        }),
        new PostOfficeRewardBase(6, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 7,
            "item": "ExpBalloon1",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.05295138888888888
        }),
        new PostOfficeRewardBase(7, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 8,
            "item": "EquipmentStatues4",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.05295138888888888
        }),
        new PostOfficeRewardBase(8, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 9,
            "item": "Key1",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.05295138888888888
        }),
        new PostOfficeRewardBase(9, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 10,
            "item": "Key2",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 0,
            "chance": 0.01128472222222222
        }),
        new PostOfficeRewardBase(10, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 11,
            "item": "StoneHelm1",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 0,
            "chance": 0.01128472222222222
        }),
        new PostOfficeRewardBase(11, <PostOfficeRewardModel>{
            "box": "Simple Shippin",
            "position": 12,
            "item": "PremiumGem",
            "quantity": 1,
            "thrownBack": 3,
            "leastShipments": 0,
            "chance": 0.0008680555555555555
        }),
        new PostOfficeRewardBase(12, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 1,
            "item": "StoneA1",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11804444444444455
        }),
        new PostOfficeRewardBase(13, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 2,
            "item": "StoneW1",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11804444444444442
        }),
        new PostOfficeRewardBase(14, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 3,
            "item": "FoodG4",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11804444444444442
        }),
        new PostOfficeRewardBase(15, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 4,
            "item": "FoodPotGr2",
            "quantity": 100,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11804444444444442
        }),
        new PostOfficeRewardBase(16, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 5,
            "item": "ExpBalloon1",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11804444444444442
        }),
        new PostOfficeRewardBase(17, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 6,
            "item": "EquipmentStatues4",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11804444444444442
        }),
        new PostOfficeRewardBase(18, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 7,
            "item": "StoneA2",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.05137777777777776
        }),
        new PostOfficeRewardBase(19, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 8,
            "item": "StoneT2",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.05137777777777776
        }),
        new PostOfficeRewardBase(20, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 9,
            "item": "EquipmentStatues6",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.05137777777777776
        }),
        new PostOfficeRewardBase(21, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 10,
            "item": "Key1",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.05137777777777776
        }),
        new PostOfficeRewardBase(22, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 11,
            "item": "StoneHelm1",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.05137777777777776
        }),
        new PostOfficeRewardBase(23, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 12,
            "item": "FoodPotYe1",
            "quantity": 100,
            "thrownBack": 2,
            "leastShipments": 0,
            "chance": 0.011377777777777771
        }),
        new PostOfficeRewardBase(24, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 13,
            "item": "Key2",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 0,
            "chance": 0.011377777777777771
        }),
        new PostOfficeRewardBase(25, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 14,
            "item": "StoneW2",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 0,
            "chance": 0.011377777777777771
        }),
        new PostOfficeRewardBase(26, <PostOfficeRewardModel>{
            "box": "Plan-it Express",
            "position": 15,
            "item": "PremiumGem",
            "quantity": 1,
            "thrownBack": 3,
            "leastShipments": 0,
            "chance": 0.0007111111111111107
        }),
        new PostOfficeRewardBase(27, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 1,
            "item": "StoneA1",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11203665139525201
        }),
        new PostOfficeRewardBase(28, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 2,
            "item": "StoneW1",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11203665139525196
        }),
        new PostOfficeRewardBase(29, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 3,
            "item": "FoodG2",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11203665139525196
        }),
        new PostOfficeRewardBase(30, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 4,
            "item": "FoodPotYe2",
            "quantity": 100,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11203665139525196
        }),
        new PostOfficeRewardBase(31, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 5,
            "item": "OilBarrel3",
            "quantity": 20,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11203665139525196
        }),
        new PostOfficeRewardBase(32, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 6,
            "item": "ExpBalloon1",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11203665139525196
        }),
        new PostOfficeRewardBase(33, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 7,
            "item": "StoneA2",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11203665139525196
        }),
        new PostOfficeRewardBase(34, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 8,
            "item": "StoneT2",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.11203665139525196
        }),
        new PostOfficeRewardBase(35, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 9,
            "item": "StoneW2",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.04060807996668054
        }),
        new PostOfficeRewardBase(36, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 10,
            "item": "Key2",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 0,
            "chance": 0.04060807996668054
        }),
        new PostOfficeRewardBase(37, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 11,
            "item": "StoneA2",
            "quantity": 2,
            "thrownBack": 2,
            "leastShipments": 0,
            "chance": 0.00999583506872136
        }),
        new PostOfficeRewardBase(38, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 12,
            "item": "StoneT2",
            "quantity": 2,
            "thrownBack": 2,
            "leastShipments": 0,
            "chance": 0.00999583506872136
        }),
        new PostOfficeRewardBase(39, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 13,
            "item": "StoneW3",
            "quantity": 1,
            "thrownBack": 3,
            "leastShipments": 0,
            "chance": 0.001249479383590171
        }),
        new PostOfficeRewardBase(40, <PostOfficeRewardModel>{
            "box": "Dudes Next Door",
            "position": 14,
            "item": "PremiumGem",
            "quantity": 2,
            "thrownBack": 3,
            "leastShipments": 10,
            "chance": 0.001249479383590171
        }),
        new PostOfficeRewardBase(41, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 1,
            "item": "StoneA2",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.09772392571928007
        }),
        new PostOfficeRewardBase(42, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 2,
            "item": "StoneW2",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.09772392571928021
        }),
        new PostOfficeRewardBase(43, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 3,
            "item": "FoodG5",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 10,
            "chance": 0.09772392571928021
        }),
        new PostOfficeRewardBase(44, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 4,
            "item": "FoodPotGr3",
            "quantity": 100,
            "thrownBack": 0,
            "leastShipments": 30,
            "chance": 0.09772392571928021
        }),
        new PostOfficeRewardBase(45, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 5,
            "item": "OilBarrel3",
            "quantity": 30,
            "thrownBack": 0,
            "leastShipments": 50,
            "chance": 0.09772392571928021
        }),
        new PostOfficeRewardBase(46, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 6,
            "item": "ExpBalloon1",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 70,
            "chance": 0.09772392571928021
        }),
        new PostOfficeRewardBase(47, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 7,
            "item": "EquipmentStatues13",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 90,
            "chance": 0.09772392571928021
        }),
        new PostOfficeRewardBase(48, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 8,
            "item": "EquipmentStatues14",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 110,
            "chance": 0.09772392571928021
        }),
        new PostOfficeRewardBase(49, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 9,
            "item": "StoneA2",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 130,
            "chance": 0.038900396307515496
        }),
        new PostOfficeRewardBase(50, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 10,
            "item": "StoneT2",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 150,
            "chance": 0.038900396307515496
        }),
        new PostOfficeRewardBase(51, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 11,
            "item": "EquipmentStatues15",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 170,
            "chance": 0.038900396307515496
        }),
        new PostOfficeRewardBase(52, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 12,
            "item": "Key1",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 190,
            "chance": 0.038900396307515496
        }),
        new PostOfficeRewardBase(53, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 13,
            "item": "StoneHelm1",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 210,
            "chance": 0.038900396307515496
        }),
        new PostOfficeRewardBase(54, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 14,
            "item": "FoodPotYe2",
            "quantity": 100,
            "thrownBack": 2,
            "leastShipments": 230,
            "chance": 0.007758527795404747
        }),
        new PostOfficeRewardBase(55, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 15,
            "item": "Key2",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 250,
            "chance": 0.007758527795404747
        }),
        new PostOfficeRewardBase(56, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 16,
            "item": "StoneW3",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 270,
            "chance": 0.007758527795404747
        }),
        new PostOfficeRewardBase(57, <PostOfficeRewardModel>{
            "box": "Down Undelivery",
            "position": 17,
            "item": "PremiumGem",
            "quantity": 1,
            "thrownBack": 3,
            "leastShipments": 290,
            "chance": 0.0004310293219669301
        }),
        new PostOfficeRewardBase(58, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 1,
            "item": "StoneA1",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.08764352301767278
        }),
        new PostOfficeRewardBase(59, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 2,
            "item": "StoneW1",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.08764352301767278
        }),
        new PostOfficeRewardBase(60, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 3,
            "item": "FoodG6",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 10,
            "chance": 0.08764352301767278
        }),
        new PostOfficeRewardBase(61, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 4,
            "item": "FoodPotGr3",
            "quantity": 100,
            "thrownBack": 0,
            "leastShipments": 30,
            "chance": 0.08764352301767278
        }),
        new PostOfficeRewardBase(62, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 5,
            "item": "OilBarrel3",
            "quantity": 50,
            "thrownBack": 0,
            "leastShipments": 50,
            "chance": 0.08764352301767278
        }),
        new PostOfficeRewardBase(63, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 6,
            "item": "ExpBalloon1",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 70,
            "chance": 0.08764352301767278
        }),
        new PostOfficeRewardBase(64, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 7,
            "item": "EquipmentStatues18",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 90,
            "chance": 0.08764352301767278
        }),
        new PostOfficeRewardBase(65, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 8,
            "item": "OilBarrel3",
            "quantity": 100,
            "thrownBack": 1,
            "leastShipments": 110,
            "chance": 0.04002447539862516
        }),
        new PostOfficeRewardBase(66, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 9,
            "item": "DesertA3b",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 130,
            "chance": 0.04002447539862516
        }),
        new PostOfficeRewardBase(67, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 10,
            "item": "TreeInterior1b",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 150,
            "chance": 0.04002447539862516
        }),
        new PostOfficeRewardBase(68, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 11,
            "item": "Sewers1b",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 170,
            "chance": 0.04002447539862516
        }),
        new PostOfficeRewardBase(69, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 12,
            "item": "StoneA3",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 190,
            "chance": 0.04002447539862516
        }),
        new PostOfficeRewardBase(70, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 13,
            "item": "StoneT3",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 210,
            "chance": 0.04002447539862516
        }),
        new PostOfficeRewardBase(71, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 14,
            "item": "EquipmentStatues19",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 230,
            "chance": 0.04002447539862516
        }),
        new PostOfficeRewardBase(72, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 15,
            "item": "Key2",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 250,
            "chance": 0.04002447539862516
        }),
        new PostOfficeRewardBase(73, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 16,
            "item": "StoneHelm1",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 270,
            "chance": 0.04002447539862516
        }),
        new PostOfficeRewardBase(74, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 17,
            "item": "FoodPotYe2",
            "quantity": 100,
            "thrownBack": 2,
            "leastShipments": 290,
            "chance": 0.008278443652593294
        }),
        new PostOfficeRewardBase(75, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 18,
            "item": "Key3",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 310,
            "chance": 0.008278443652593294
        }),
        new PostOfficeRewardBase(76, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 19,
            "item": "StoneW3",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 330,
            "chance": 0.008278443652593294
        }),
        new PostOfficeRewardBase(77, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 20,
            "item": "StoneHelm6",
            "quantity": 1,
            "thrownBack": 3,
            "leastShipments": 350,
            "chance": 0.0007198646654428978
        }),
        new PostOfficeRewardBase(78, <PostOfficeRewardModel>{
            "box": "Alpine Suppliers",
            "position": 21,
            "item": "PremiumGem",
            "quantity": 1,
            "thrownBack": 3,
            "leastShipments": 370,
            "chance": 0.0007198646654428978
        }),
        new PostOfficeRewardBase(79, <PostOfficeRewardModel>{
            "box": "Cosmic Carrier",
            "position": 1,
            "item": "StoneA4",
            "quantity": 3,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.17878372199359854
        }),
        new PostOfficeRewardBase(80, <PostOfficeRewardModel>{
            "box": "Cosmic Carrier",
            "position": 2,
            "item": "StoneW4",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.17878372199359854
        }),
        new PostOfficeRewardBase(81, <PostOfficeRewardModel>{
            "box": "Cosmic Carrier",
            "position": 3,
            "item": "StoneT4",
            "quantity": 2,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.17878372199359854
        }),
        new PostOfficeRewardBase(82, <PostOfficeRewardModel>{
            "box": "Cosmic Carrier",
            "position": 4,
            "item": "FoodG7",
            "quantity": 1,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.17878372199359854
        }),
        new PostOfficeRewardBase(83, <PostOfficeRewardModel>{
            "box": "Cosmic Carrier",
            "position": 5,
            "item": "Ladle",
            "quantity": 3,
            "thrownBack": 0,
            "leastShipments": 0,
            "chance": 0.17878372199359854
        }),
        new PostOfficeRewardBase(84, <PostOfficeRewardModel>{
            "box": "Cosmic Carrier",
            "position": 6,
            "item": "ExpBalloon2",
            "quantity": 1,
            "thrownBack": 1,
            "leastShipments": 10,
            "chance": 0.06767261088248742
        }),
        new PostOfficeRewardBase(85, <PostOfficeRewardModel>{
            "box": "Cosmic Carrier",
            "position": 7,
            "item": "TixCol",
            "quantity": 1,
            "thrownBack": 3,
            "leastShipments": 30,
            "chance": 0.0018289894833104703
        }),
        new PostOfficeRewardBase(86, <PostOfficeRewardModel>{
            "box": "Cosmic Carrier",
            "position": 8,
            "item": "StoneA3b",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 50,
            "chance": 0.018289894833104704
        }),
        new PostOfficeRewardBase(87, <PostOfficeRewardModel>{
            "box": "Cosmic Carrier",
            "position": 9,
            "item": "StoneW3b",
            "quantity": 1,
            "thrownBack": 2,
            "leastShipments": 70,
            "chance": 0.018289894833104704
        })    
]
}

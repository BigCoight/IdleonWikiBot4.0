import { GameText } from '../model/gameText';
import { VendorSlotModel } from '../model/vendorSlotModel';

export class VendorSlotBase { constructor(public index: number, public data: VendorSlotModel) { } }



export const initVendorSlotRepo = () => {
    return [    
        new VendorSlotBase(0, <VendorSlotModel>{
            "slot": "Blunder Hills 1",
            "shop": new GameText("Blunder_Hills"),
            "number": 1,
            "item": "FoodHealth1",
            "price": 8,
            "stock": 750
        }),
        new VendorSlotBase(1, <VendorSlotModel>{
            "slot": "Blunder Hills 2",
            "shop": new GameText("Blunder_Hills"),
            "number": 2,
            "item": "FoodHealth3",
            "price": 28,
            "stock": 750
        }),
        new VendorSlotBase(2, <VendorSlotModel>{
            "slot": "Blunder Hills 3",
            "shop": new GameText("Blunder_Hills"),
            "number": 3,
            "item": "FoodHealth2",
            "price": 80,
            "stock": 750
        }),
        new VendorSlotBase(3, <VendorSlotModel>{
            "slot": "Blunder Hills 4",
            "shop": new GameText("Blunder_Hills"),
            "number": 4,
            "item": "CraftMat3",
            "price": 12,
            "stock": 5000
        }),
        new VendorSlotBase(4, <VendorSlotModel>{
            "slot": "Blunder Hills 5",
            "shop": new GameText("Blunder_Hills"),
            "number": 5,
            "item": "FoodPotMana1",
            "price": 20,
            "stock": 500
        }),
        new VendorSlotBase(5, <VendorSlotModel>{
            "slot": "Blunder Hills 6",
            "shop": new GameText("Blunder_Hills"),
            "number": 6,
            "item": "FoodPotOr1",
            "price": 20,
            "stock": 400
        }),
        new VendorSlotBase(6, <VendorSlotModel>{
            "slot": "Blunder Hills 7",
            "shop": new GameText("Blunder_Hills"),
            "number": 7,
            "item": "FoodPotRe1",
            "price": 16,
            "stock": 400
        }),
        new VendorSlotBase(7, <VendorSlotModel>{
            "slot": "Blunder Hills 8",
            "shop": new GameText("Blunder_Hills"),
            "number": 8,
            "item": "FoodPotGr1",
            "price": 28,
            "stock": 400
        }),
        new VendorSlotBase(8, <VendorSlotModel>{
            "slot": "Blunder Hills 9",
            "shop": new GameText("Blunder_Hills"),
            "number": 9,
            "item": "OilBarrel1",
            "price": 32,
            "stock": 1000
        }),
        new VendorSlotBase(9, <VendorSlotModel>{
            "slot": "Blunder Hills 10",
            "shop": new GameText("Blunder_Hills"),
            "number": 10,
            "item": "StoneW1",
            "price": 500,
            "stock": 12
        }),
        new VendorSlotBase(10, <VendorSlotModel>{
            "slot": "Blunder Hills 11",
            "shop": new GameText("Blunder_Hills"),
            "number": 11,
            "item": "StoneA1",
            "price": 400,
            "stock": 24
        }),
        new VendorSlotBase(11, <VendorSlotModel>{
            "slot": "Blunder Hills 12",
            "shop": new GameText("Blunder_Hills"),
            "number": 12,
            "item": "StoneT1",
            "price": 440,
            "stock": 16
        }),
        new VendorSlotBase(12, <VendorSlotModel>{
            "slot": "Blunder Hills 13",
            "shop": new GameText("Blunder_Hills"),
            "number": 13,
            "item": "EquipmentRings7",
            "price": 16000,
            "stock": 1
        }),
        new VendorSlotBase(13, <VendorSlotModel>{
            "slot": "Blunder Hills 14",
            "shop": new GameText("Blunder_Hills"),
            "number": 14,
            "item": "EquipmentStatues1",
            "price": 40,
            "stock": 3
        }),
        new VendorSlotBase(14, <VendorSlotModel>{
            "slot": "Blunder Hills 15",
            "shop": new GameText("Blunder_Hills"),
            "number": 15,
            "item": "SmithingHammerChisel",
            "price": 1600,
            "stock": 4
        }),
        new VendorSlotBase(15, <VendorSlotModel>{
            "slot": "Blunder Hills 16",
            "shop": new GameText("Blunder_Hills"),
            "number": 16,
            "item": "StampA5",
            "price": 400,
            "stock": 1
        }),
        new VendorSlotBase(16, <VendorSlotModel>{
            "slot": "Blunder Hills 17",
            "shop": new GameText("Blunder_Hills"),
            "number": 17,
            "item": "StampA6",
            "price": 1600,
            "stock": 1
        }),
        new VendorSlotBase(17, <VendorSlotModel>{
            "slot": "Blunder Hills 18",
            "shop": new GameText("Blunder_Hills"),
            "number": 18,
            "item": "StampA3",
            "price": 6000,
            "stock": 1
        }),
        new VendorSlotBase(18, <VendorSlotModel>{
            "slot": "Blunder Hills 19",
            "shop": new GameText("Blunder_Hills"),
            "number": 19,
            "item": "InvBag104",
            "price": 96,
            "stock": 1
        }),
        new VendorSlotBase(19, <VendorSlotModel>{
            "slot": "Blunder Hills 20",
            "shop": new GameText("Blunder_Hills"),
            "number": 20,
            "item": "InvStorage2",
            "price": 800,
            "stock": 1
        }),
        new VendorSlotBase(20, <VendorSlotModel>{
            "slot": "Blunder Hills 21",
            "shop": new GameText("Blunder_Hills"),
            "number": 21,
            "item": "InvStorage6",
            "price": 3200,
            "stock": 1
        }),
        new VendorSlotBase(21, <VendorSlotModel>{
            "slot": "Blunder Hills 22",
            "shop": new GameText("Blunder_Hills"),
            "number": 22,
            "item": "InvStorage7",
            "price": 14000,
            "stock": 1
        }),
        new VendorSlotBase(22, <VendorSlotModel>{
            "slot": "Blunder Hills 23",
            "shop": new GameText("Blunder_Hills"),
            "number": 23,
            "item": "Quest86",
            "price": 400,
            "stock": 1
        }),
        new VendorSlotBase(23, <VendorSlotModel>{
            "slot": "Blunder Hills 24",
            "shop": new GameText("Blunder_Hills"),
            "number": 24,
            "item": "Quest104",
            "price": 4000,
            "stock": 1
        }),
        new VendorSlotBase(24, <VendorSlotModel>{
            "slot": "Blunder Hills 25",
            "shop": new GameText("Blunder_Hills"),
            "number": 25,
            "item": "rtt0",
            "price": 200,
            "stock": 50
        }),
        new VendorSlotBase(25, <VendorSlotModel>{
            "slot": "Blunder Hills 26",
            "shop": new GameText("Blunder_Hills"),
            "number": 26,
            "item": "ResetFrag",
            "price": 800,
            "stock": 1
        }),
        new VendorSlotBase(26, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 1",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 1,
            "item": "FoodHealth3",
            "price": 28,
            "stock": 1000
        }),
        new VendorSlotBase(27, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 2",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 2,
            "item": "FoodHealth2",
            "price": 80,
            "stock": 1000
        }),
        new VendorSlotBase(28, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 3",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 3,
            "item": "FoodHealth5",
            "price": 128,
            "stock": 1000
        }),
        new VendorSlotBase(29, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 4",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 4,
            "item": "FoodPotOr2",
            "price": 100,
            "stock": 500
        }),
        new VendorSlotBase(30, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 5",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 5,
            "item": "FoodPotYe1",
            "price": 100,
            "stock": 500
        }),
        new VendorSlotBase(31, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 6",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 6,
            "item": "StoneA2",
            "price": 3400,
            "stock": 6
        }),
        new VendorSlotBase(32, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 7",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 7,
            "item": "StampA12",
            "price": 32000,
            "stock": 1
        }),
        new VendorSlotBase(33, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 8",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 8,
            "item": "EquipmentPendant12",
            "price": 26000,
            "stock": 1
        }),
        new VendorSlotBase(34, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 9",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 9,
            "item": "Quest37",
            "price": 80000,
            "stock": 1
        }),
        new VendorSlotBase(35, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 10",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 10,
            "item": "InvBag105",
            "price": 9996,
            "stock": 2
        }),
        new VendorSlotBase(36, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 11",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 11,
            "item": "InvStorage8",
            "price": 22000,
            "stock": 1
        }),
        new VendorSlotBase(37, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 12",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 12,
            "item": "InvStorage12",
            "price": 28000,
            "stock": 1
        }),
        new VendorSlotBase(38, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 13",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 13,
            "item": "rtt0",
            "price": 200,
            "stock": 30
        }),
        new VendorSlotBase(39, <VendorSlotModel>{
            "slot": "Encroaching Forest Villas 14",
            "shop": new GameText("Encroaching_Forest_Villas"),
            "number": 14,
            "item": "ResetFrag",
            "price": 800,
            "stock": 1
        }),
        new VendorSlotBase(40, <VendorSlotModel>{
            "slot": "YumYum Grotto 1",
            "shop": new GameText("YumYum_Grotto"),
            "number": 1,
            "item": "FoodHealth6",
            "price": 192,
            "stock": 25000
        }),
        new VendorSlotBase(41, <VendorSlotModel>{
            "slot": "YumYum Grotto 2",
            "shop": new GameText("YumYum_Grotto"),
            "number": 2,
            "item": "FoodHealth7",
            "price": 320,
            "stock": 25000
        }),
        new VendorSlotBase(42, <VendorSlotModel>{
            "slot": "YumYum Grotto 3",
            "shop": new GameText("YumYum_Grotto"),
            "number": 3,
            "item": "FoodHealth4",
            "price": 480,
            "stock": 25000
        }),
        new VendorSlotBase(43, <VendorSlotModel>{
            "slot": "YumYum Grotto 4",
            "shop": new GameText("YumYum_Grotto"),
            "number": 4,
            "item": "Quest19",
            "price": 14000,
            "stock": 10000
        }),
        new VendorSlotBase(44, <VendorSlotModel>{
            "slot": "YumYum Grotto 5",
            "shop": new GameText("YumYum_Grotto"),
            "number": 5,
            "item": "BobJoePickle",
            "price": 40000,
            "stock": 1
        }),
        new VendorSlotBase(45, <VendorSlotModel>{
            "slot": "YumYum Grotto 6",
            "shop": new GameText("YumYum_Grotto"),
            "number": 6,
            "item": "StoneW2",
            "price": 6000,
            "stock": 12
        }),
        new VendorSlotBase(46, <VendorSlotModel>{
            "slot": "YumYum Grotto 7",
            "shop": new GameText("YumYum_Grotto"),
            "number": 7,
            "item": "StoneA2",
            "price": 3400,
            "stock": 24
        }),
        new VendorSlotBase(47, <VendorSlotModel>{
            "slot": "YumYum Grotto 8",
            "shop": new GameText("YumYum_Grotto"),
            "number": 8,
            "item": "StoneT2",
            "price": 5000,
            "stock": 16
        }),
        new VendorSlotBase(48, <VendorSlotModel>{
            "slot": "YumYum Grotto 9",
            "shop": new GameText("YumYum_Grotto"),
            "number": 9,
            "item": "FoodPotOr2",
            "price": 100,
            "stock": 20000
        }),
        new VendorSlotBase(49, <VendorSlotModel>{
            "slot": "YumYum Grotto 10",
            "shop": new GameText("YumYum_Grotto"),
            "number": 10,
            "item": "FoodPotGr2",
            "price": 240,
            "stock": 20000
        }),
        new VendorSlotBase(50, <VendorSlotModel>{
            "slot": "YumYum Grotto 11",
            "shop": new GameText("YumYum_Grotto"),
            "number": 11,
            "item": "FoodPotRe2",
            "price": 120,
            "stock": 20000
        }),
        new VendorSlotBase(51, <VendorSlotModel>{
            "slot": "YumYum Grotto 12",
            "shop": new GameText("YumYum_Grotto"),
            "number": 12,
            "item": "InvBag106",
            "price": 999996,
            "stock": 1
        }),
        new VendorSlotBase(52, <VendorSlotModel>{
            "slot": "YumYum Grotto 13",
            "shop": new GameText("YumYum_Grotto"),
            "number": 13,
            "item": "InvStorage9",
            "price": 35600,
            "stock": 1
        }),
        new VendorSlotBase(53, <VendorSlotModel>{
            "slot": "YumYum Grotto 14",
            "shop": new GameText("YumYum_Grotto"),
            "number": 14,
            "item": "InvStorage10",
            "price": 100000,
            "stock": 1
        }),
        new VendorSlotBase(54, <VendorSlotModel>{
            "slot": "YumYum Grotto 15",
            "shop": new GameText("YumYum_Grotto"),
            "number": 15,
            "item": "InvStorage13",
            "price": 240000,
            "stock": 1
        }),
        new VendorSlotBase(55, <VendorSlotModel>{
            "slot": "YumYum Grotto 16",
            "shop": new GameText("YumYum_Grotto"),
            "number": 16,
            "item": "InvStorage15",
            "price": 400000,
            "stock": 1
        }),
        new VendorSlotBase(56, <VendorSlotModel>{
            "slot": "YumYum Grotto 17",
            "shop": new GameText("YumYum_Grotto"),
            "number": 17,
            "item": "SmithingHammerChisel2",
            "price": 50000,
            "stock": 1
        }),
        new VendorSlotBase(57, <VendorSlotModel>{
            "slot": "YumYum Grotto 18",
            "shop": new GameText("YumYum_Grotto"),
            "number": 18,
            "item": "StampC11",
            "price": 400000,
            "stock": 1
        }),
        new VendorSlotBase(58, <VendorSlotModel>{
            "slot": "YumYum Grotto 19",
            "shop": new GameText("YumYum_Grotto"),
            "number": 19,
            "item": "rtt0",
            "price": 200,
            "stock": 40
        }),
        new VendorSlotBase(59, <VendorSlotModel>{
            "slot": "YumYum Grotto 20",
            "shop": new GameText("YumYum_Grotto"),
            "number": 20,
            "item": "ResetFrag",
            "price": 800,
            "stock": 2
        }),
        new VendorSlotBase(60, <VendorSlotModel>{
            "slot": "YumYum Grotto 21",
            "shop": new GameText("YumYum_Grotto"),
            "number": 21,
            "item": "Quest87",
            "price": 40000,
            "stock": 1
        }),
        new VendorSlotBase(61, <VendorSlotModel>{
            "slot": "Faraway Piers 1",
            "shop": new GameText("Faraway_Piers"),
            "number": 1,
            "item": "Line1",
            "price": 14000,
            "stock": 1
        }),
        new VendorSlotBase(62, <VendorSlotModel>{
            "slot": "Faraway Piers 2",
            "shop": new GameText("Faraway_Piers"),
            "number": 2,
            "item": "Weight1",
            "price": 20000,
            "stock": 1
        }),
        new VendorSlotBase(63, <VendorSlotModel>{
            "slot": "Faraway Piers 3",
            "shop": new GameText("Faraway_Piers"),
            "number": 3,
            "item": "Line5",
            "price": 30000,
            "stock": 1
        }),
        new VendorSlotBase(64, <VendorSlotModel>{
            "slot": "Faraway Piers 4",
            "shop": new GameText("Faraway_Piers"),
            "number": 4,
            "item": "Weight5",
            "price": 40000,
            "stock": 1
        }),
        new VendorSlotBase(65, <VendorSlotModel>{
            "slot": "Faraway Piers 5",
            "shop": new GameText("Faraway_Piers"),
            "number": 5,
            "item": "Weight10",
            "price": 70000,
            "stock": 1
        }),
        new VendorSlotBase(66, <VendorSlotModel>{
            "slot": "Faraway Piers 6",
            "shop": new GameText("Faraway_Piers"),
            "number": 6,
            "item": "Line10",
            "price": 60000,
            "stock": 1
        }),
        new VendorSlotBase(67, <VendorSlotModel>{
            "slot": "Faraway Piers 7",
            "shop": new GameText("Faraway_Piers"),
            "number": 7,
            "item": "Weight11",
            "price": 220000,
            "stock": 1
        }),
        new VendorSlotBase(68, <VendorSlotModel>{
            "slot": "Faraway Piers 8",
            "shop": new GameText("Faraway_Piers"),
            "number": 8,
            "item": "StoneT1",
            "price": 440,
            "stock": 2
        }),
        new VendorSlotBase(69, <VendorSlotModel>{
            "slot": "Faraway Piers 9",
            "shop": new GameText("Faraway_Piers"),
            "number": 9,
            "item": "StoneT2",
            "price": 5000,
            "stock": 1
        }),
        new VendorSlotBase(70, <VendorSlotModel>{
            "slot": "Faraway Piers 10",
            "shop": new GameText("Faraway_Piers"),
            "number": 10,
            "item": "StampB8",
            "price": 26800,
            "stock": 1
        }),
        new VendorSlotBase(71, <VendorSlotModel>{
            "slot": "Faraway Piers 11",
            "shop": new GameText("Faraway_Piers"),
            "number": 11,
            "item": "StampA15",
            "price": 48000,
            "stock": 1
        }),
        new VendorSlotBase(72, <VendorSlotModel>{
            "slot": "Faraway Piers 12",
            "shop": new GameText("Faraway_Piers"),
            "number": 12,
            "item": "NPCtoken27",
            "price": 620000,
            "stock": 1
        }),
        new VendorSlotBase(73, <VendorSlotModel>{
            "slot": "Faraway Piers 13",
            "shop": new GameText("Faraway_Piers"),
            "number": 13,
            "item": "ResetFrag",
            "price": 800,
            "stock": 1
        }),
        new VendorSlotBase(74, <VendorSlotModel>{
            "slot": "Frostbite Towndra 1",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 1,
            "item": "FoodHealth10",
            "price": 560,
            "stock": 25000
        }),
        new VendorSlotBase(75, <VendorSlotModel>{
            "slot": "Frostbite Towndra 2",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 2,
            "item": "FoodHealth9",
            "price": 760,
            "stock": 25000
        }),
        new VendorSlotBase(76, <VendorSlotModel>{
            "slot": "Frostbite Towndra 3",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 3,
            "item": "FoodHealth11",
            "price": 1240,
            "stock": 25000
        }),
        new VendorSlotBase(77, <VendorSlotModel>{
            "slot": "Frostbite Towndra 4",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 4,
            "item": "TrapBoxSet1",
            "price": 20000,
            "stock": 99
        }),
        new VendorSlotBase(78, <VendorSlotModel>{
            "slot": "Frostbite Towndra 5",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 5,
            "item": "WorshipSkull1",
            "price": 20000,
            "stock": 99
        }),
        new VendorSlotBase(79, <VendorSlotModel>{
            "slot": "Frostbite Towndra 6",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 6,
            "item": "StoneW3",
            "price": 100000,
            "stock": 12
        }),
        new VendorSlotBase(80, <VendorSlotModel>{
            "slot": "Frostbite Towndra 7",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 7,
            "item": "StoneA3",
            "price": 60000,
            "stock": 30
        }),
        new VendorSlotBase(81, <VendorSlotModel>{
            "slot": "Frostbite Towndra 8",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 8,
            "item": "StoneT3",
            "price": 80000,
            "stock": 21
        }),
        new VendorSlotBase(82, <VendorSlotModel>{
            "slot": "Frostbite Towndra 9",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 9,
            "item": "FoodPotOr3",
            "price": 600,
            "stock": 20000
        }),
        new VendorSlotBase(83, <VendorSlotModel>{
            "slot": "Frostbite Towndra 10",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 10,
            "item": "FoodPotGr3",
            "price": 1600,
            "stock": 20000
        }),
        new VendorSlotBase(84, <VendorSlotModel>{
            "slot": "Frostbite Towndra 11",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 11,
            "item": "FoodPotRe3",
            "price": 800,
            "stock": 20000
        }),
        new VendorSlotBase(85, <VendorSlotModel>{
            "slot": "Frostbite Towndra 12",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 12,
            "item": "InvBag107",
            "price": 99999996,
            "stock": 1
        }),
        new VendorSlotBase(86, <VendorSlotModel>{
            "slot": "Frostbite Towndra 13",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 13,
            "item": "InvStorage16",
            "price": 600000,
            "stock": 1
        }),
        new VendorSlotBase(87, <VendorSlotModel>{
            "slot": "Frostbite Towndra 14",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 14,
            "item": "InvStorage17",
            "price": 800000,
            "stock": 1
        }),
        new VendorSlotBase(88, <VendorSlotModel>{
            "slot": "Frostbite Towndra 15",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 15,
            "item": "InvStorage18",
            "price": 1400000,
            "stock": 1
        }),
        new VendorSlotBase(89, <VendorSlotModel>{
            "slot": "Frostbite Towndra 16",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 16,
            "item": "InvStorage19",
            "price": 2000000,
            "stock": 1
        }),
        new VendorSlotBase(90, <VendorSlotModel>{
            "slot": "Frostbite Towndra 17",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 17,
            "item": "InvStorage20",
            "price": 3200000,
            "stock": 1
        }),
        new VendorSlotBase(91, <VendorSlotModel>{
            "slot": "Frostbite Towndra 18",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 18,
            "item": "InvStorage21",
            "price": 5000000,
            "stock": 1
        }),
        new VendorSlotBase(92, <VendorSlotModel>{
            "slot": "Frostbite Towndra 19",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 19,
            "item": "rtt0",
            "price": 200,
            "stock": 60
        }),
        new VendorSlotBase(93, <VendorSlotModel>{
            "slot": "Frostbite Towndra 20",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 20,
            "item": "ResetFrag",
            "price": 800,
            "stock": 3
        }),
        new VendorSlotBase(94, <VendorSlotModel>{
            "slot": "Frostbite Towndra 21",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 21,
            "item": "Quest57",
            "price": 2000000000,
            "stock": 1
        }),
        new VendorSlotBase(95, <VendorSlotModel>{
            "slot": "Frostbite Towndra 22",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 22,
            "item": "Quest67",
            "price": 4000000,
            "stock": 1
        }),
        new VendorSlotBase(96, <VendorSlotModel>{
            "slot": "Frostbite Towndra 23",
            "shop": new GameText("Frostbite_Towndra"),
            "number": 23,
            "item": "Whetstone",
            "price": 1200000,
            "stock": 1
        }),
        new VendorSlotBase(97, <VendorSlotModel>{
            "slot": "Outer World Town 1",
            "shop": new GameText("Outer_World_Town"),
            "number": 1,
            "item": "Quest65",
            "price": 2500000,
            "stock": 1
        }),
        new VendorSlotBase(98, <VendorSlotModel>{
            "slot": "Outer World Town 2",
            "shop": new GameText("Outer_World_Town"),
            "number": 2,
            "item": "Quest66",
            "price": 10000000,
            "stock": 1
        }),
        new VendorSlotBase(99, <VendorSlotModel>{
            "slot": "Outer World Town 3",
            "shop": new GameText("Outer_World_Town"),
            "number": 3,
            "item": "FoodHealth13",
            "price": 6000,
            "stock": 5000000
        }),
        new VendorSlotBase(100, <VendorSlotModel>{
            "slot": "Outer World Town 4",
            "shop": new GameText("Outer_World_Town"),
            "number": 4,
            "item": "FoodHealth12",
            "price": 16000,
            "stock": 5000000
        }),
        new VendorSlotBase(101, <VendorSlotModel>{
            "slot": "Outer World Town 5",
            "shop": new GameText("Outer_World_Town"),
            "number": 5,
            "item": "DNAgun0",
            "price": 24000000,
            "stock": 10
        }),
        new VendorSlotBase(102, <VendorSlotModel>{
            "slot": "Outer World Town 6",
            "shop": new GameText("Outer_World_Town"),
            "number": 6,
            "item": "StoneW4",
            "price": 2400000,
            "stock": 12
        }),
        new VendorSlotBase(103, <VendorSlotModel>{
            "slot": "Outer World Town 7",
            "shop": new GameText("Outer_World_Town"),
            "number": 7,
            "item": "StoneA4",
            "price": 1800000,
            "stock": 30
        }),
        new VendorSlotBase(104, <VendorSlotModel>{
            "slot": "Outer World Town 8",
            "shop": new GameText("Outer_World_Town"),
            "number": 8,
            "item": "StoneT4",
            "price": 2200000,
            "stock": 21
        }),
        new VendorSlotBase(105, <VendorSlotModel>{
            "slot": "Outer World Town 9",
            "shop": new GameText("Outer_World_Town"),
            "number": 9,
            "item": "FoodPotOr4",
            "price": 10800,
            "stock": 300000
        }),
        new VendorSlotBase(106, <VendorSlotModel>{
            "slot": "Outer World Town 10",
            "shop": new GameText("Outer_World_Town"),
            "number": 10,
            "item": "FoodPotGr4",
            "price": 32000,
            "stock": 300000
        }),
        new VendorSlotBase(107, <VendorSlotModel>{
            "slot": "Outer World Town 11",
            "shop": new GameText("Outer_World_Town"),
            "number": 11,
            "item": "FoodPotRe4",
            "price": 16000,
            "stock": 300000
        }),
        new VendorSlotBase(108, <VendorSlotModel>{
            "slot": "Outer World Town 12",
            "shop": new GameText("Outer_World_Town"),
            "number": 12,
            "item": "FoodPotYe4",
            "price": 120000,
            "stock": 300000
        }),
        new VendorSlotBase(109, <VendorSlotModel>{
            "slot": "Outer World Town 13",
            "shop": new GameText("Outer_World_Town"),
            "number": 13,
            "item": "InvBag108",
            "price": 9999999996,
            "stock": 1
        }),
        new VendorSlotBase(110, <VendorSlotModel>{
            "slot": "Outer World Town 14",
            "shop": new GameText("Outer_World_Town"),
            "number": 14,
            "item": "StampB41",
            "price": 40000000,
            "stock": 1
        }),
        new VendorSlotBase(111, <VendorSlotModel>{
            "slot": "Outer World Town 15",
            "shop": new GameText("Outer_World_Town"),
            "number": 15,
            "item": "StampB38",
            "price": 200000000,
            "stock": 1
        }),
        new VendorSlotBase(112, <VendorSlotModel>{
            "slot": "Outer World Town 16",
            "shop": new GameText("Outer_World_Town"),
            "number": 16,
            "item": "StampC12",
            "price": 2800000000,
            "stock": 1
        }),
        new VendorSlotBase(113, <VendorSlotModel>{
            "slot": "Outer World Town 17",
            "shop": new GameText("Outer_World_Town"),
            "number": 17,
            "item": "Quest83",
            "price": 400000000000,
            "stock": 1
        }),
        new VendorSlotBase(114, <VendorSlotModel>{
            "slot": "Magma Rivertown 1",
            "shop": new GameText("Magma_Rivertown"),
            "number": 1,
            "item": "FoodHealth14",
            "price": 32000,
            "stock": 7500000
        }),
        new VendorSlotBase(115, <VendorSlotModel>{
            "slot": "Magma Rivertown 2",
            "shop": new GameText("Magma_Rivertown"),
            "number": 2,
            "item": "FoodHealth15",
            "price": 64000,
            "stock": 7500000
        }),
        new VendorSlotBase(116, <VendorSlotModel>{
            "slot": "Magma Rivertown 3",
            "shop": new GameText("Magma_Rivertown"),
            "number": 3,
            "item": "OilBarrel6",
            "price": 12000000,
            "stock": 200000
        }),
        new VendorSlotBase(117, <VendorSlotModel>{
            "slot": "Magma Rivertown 4",
            "shop": new GameText("Magma_Rivertown"),
            "number": 4,
            "item": "StoneW5",
            "price": 24000000,
            "stock": 12
        }),
        new VendorSlotBase(118, <VendorSlotModel>{
            "slot": "Magma Rivertown 5",
            "shop": new GameText("Magma_Rivertown"),
            "number": 5,
            "item": "StoneA5",
            "price": 12000000,
            "stock": 30
        }),
        new VendorSlotBase(119, <VendorSlotModel>{
            "slot": "Magma Rivertown 6",
            "shop": new GameText("Magma_Rivertown"),
            "number": 6,
            "item": "StoneT5",
            "price": 16000000,
            "stock": 21
        }),
        new VendorSlotBase(120, <VendorSlotModel>{
            "slot": "Magma Rivertown 7",
            "shop": new GameText("Magma_Rivertown"),
            "number": 7,
            "item": "StampC22",
            "price": 120000000,
            "stock": 1
        }),
        new VendorSlotBase(121, <VendorSlotModel>{
            "slot": "Magma Rivertown 8",
            "shop": new GameText("Magma_Rivertown"),
            "number": 8,
            "item": "InvBag113",
            "price": 1e+18,
            "stock": 1
        }),
        new VendorSlotBase(122, <VendorSlotModel>{
            "slot": "Magma Rivertown 9",
            "shop": new GameText("Magma_Rivertown"),
            "number": 9,
            "item": "Quest84",
            "price": 4000000000000000,
            "stock": 1
        }),
        new VendorSlotBase(123, <VendorSlotModel>{
            "slot": "Spirit Village 1",
            "shop": new GameText("Spirit_Village"),
            "number": 1,
            "item": "BoneJoePickle",
            "price": 16000000000000,
            "stock": 1
        }),
        new VendorSlotBase(124, <VendorSlotModel>{
            "slot": "Spirit Village 2",
            "shop": new GameText("Spirit_Village"),
            "number": 2,
            "item": "Quest80",
            "price": 400000000000000,
            "stock": 1
        }),
        new VendorSlotBase(125, <VendorSlotModel>{
            "slot": "Spirit Village 3",
            "shop": new GameText("Spirit_Village"),
            "number": 3,
            "item": "FoodHealth16",
            "price": 280000,
            "stock": 7500000
        }),
        new VendorSlotBase(126, <VendorSlotModel>{
            "slot": "Spirit Village 4",
            "shop": new GameText("Spirit_Village"),
            "number": 4,
            "item": "FoodHealth17",
            "price": 2000000,
            "stock": 7500000
        }),
        new VendorSlotBase(127, <VendorSlotModel>{
            "slot": "Spirit Village 5",
            "shop": new GameText("Spirit_Village"),
            "number": 5,
            "item": "OilBarrel7",
            "price": 8000000000,
            "stock": 200000
        }),
        new VendorSlotBase(128, <VendorSlotModel>{
            "slot": "Spirit Village 6",
            "shop": new GameText("Spirit_Village"),
            "number": 6,
            "item": "StoneW8",
            "price": 2400000000,
            "stock": 12
        }),
        new VendorSlotBase(129, <VendorSlotModel>{
            "slot": "Spirit Village 7",
            "shop": new GameText("Spirit_Village"),
            "number": 7,
            "item": "StoneA7",
            "price": 180000000,
            "stock": 30
        }),
        new VendorSlotBase(130, <VendorSlotModel>{
            "slot": "Spirit Village 8",
            "shop": new GameText("Spirit_Village"),
            "number": 8,
            "item": "StoneT7",
            "price": 120000000,
            "stock": 21
        }),
        new VendorSlotBase(131, <VendorSlotModel>{
            "slot": "Spirit Village 9",
            "shop": new GameText("Spirit_Village"),
            "number": 9,
            "item": "StampC10",
            "price": 4000000000000,
            "stock": 1
        }),
        new VendorSlotBase(132, <VendorSlotModel>{
            "slot": "Spirit Village 10",
            "shop": new GameText("Spirit_Village"),
            "number": 10,
            "item": "InvBag114",
            "price": 1e+26,
            "stock": 1
        }),
        new VendorSlotBase(133, <VendorSlotModel>{
            "slot": "Spirit Village 11",
            "shop": new GameText("Spirit_Village"),
            "number": 11,
            "item": "InvStorage26",
            "price": 4e+17,
            "stock": 1
        }),
        new VendorSlotBase(134, <VendorSlotModel>{
            "slot": "Spirit Village 12",
            "shop": new GameText("Spirit_Village"),
            "number": 12,
            "item": "InvStorage27",
            "price": 1e+19,
            "stock": 1
        }),
        new VendorSlotBase(135, <VendorSlotModel>{
            "slot": "Spirit Village 13",
            "shop": new GameText("Spirit_Village"),
            "number": 13,
            "item": "InvStorage28",
            "price": 2.8e+22,
            "stock": 1
        }),
        new VendorSlotBase(136, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 1",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 1,
            "item": "TrophyReplica0",
            "price": 40000000000,
            "stock": 10
        }),
        new VendorSlotBase(137, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 2",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 2,
            "item": "EquipmentNametagReplica0",
            "price": 2000000000000,
            "stock": 10
        }),
        new VendorSlotBase(138, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 3",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 3,
            "item": "FoodHealth18",
            "price": 2.4e+26,
            "stock": 9000000
        }),
        new VendorSlotBase(139, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 4",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 4,
            "item": "FoodHealth19",
            "price": 1.2e+29,
            "stock": 9000000
        }),
        new VendorSlotBase(140, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 5",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 5,
            "item": "Quest103",
            "price": 4e+30,
            "stock": 1
        }),
        new VendorSlotBase(141, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 6",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 6,
            "item": "StoneW9",
            "price": 24000000000000,
            "stock": 4
        }),
        new VendorSlotBase(142, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 7",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 7,
            "item": "StoneA8",
            "price": 24000000000000,
            "stock": 4
        }),
        new VendorSlotBase(143, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 8",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 8,
            "item": "StoneT8",
            "price": 24000000000000,
            "stock": 4
        }),
        new VendorSlotBase(144, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 9",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 9,
            "item": "StampC26",
            "price": 4e+19,
            "stock": 1
        }),
        new VendorSlotBase(145, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 10",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 10,
            "item": "InvBag115",
            "price": 1e+36,
            "stock": 1
        }),
        new VendorSlotBase(146, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 11",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 11,
            "item": "InvStorage29",
            "price": 2.8e+30,
            "stock": 1
        }),
        new VendorSlotBase(147, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 12",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 12,
            "item": "InvStorage30",
            "price": 2.8e+34,
            "stock": 1
        }),
        new VendorSlotBase(148, <VendorSlotModel>{
            "slot": "Shimmerfin Grove 13",
            "shop": new GameText("Shimmerfin_Grove"),
            "number": 13,
            "item": "Quest105",
            "price": 4e+32,
            "stock": 1
        })    
]
}

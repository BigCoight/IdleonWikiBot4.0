import { DropKindEnum } from '../enum/dropKindEnum';
import { DropModel } from '../model/dropModel';
import { DropTableModel } from '../model/dropTableModel';

export class DropTableBase { constructor(public index: number, public data: DropTableModel) { } }



export const initDropTableRepo = () => {
    return [    
        new DropTableBase(0, <DropTableModel>{
            "name": "DropTable1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 0.008,
                    "quantity": 27,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats5",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentPants10",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB3",
                    "chance": 0.0012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "ObolBronze0",
                    "chance": 0.001155,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable1",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(1, <DropTableModel>{
            "name": "DropTable2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues1",
                    "chance": 0.12,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotOr2",
                    "chance": 0.2,
                    "quantity": 10,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "rtt0",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentShirts21",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest21",
                    "chance": 0.3,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "Funguy3"
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 4,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "ObolBronze1",
                    "chance": 0.001155,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable1",
                    "chance": 0.0045,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(2, <DropTableModel>{
            "name": "DropTable3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues5",
                    "chance": 0.12,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes1",
                    "chance": 5e-05,
                    "quantity": 39,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "StoneT2",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "rtt0",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 6,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "ObolBronze2",
                    "chance": 0.001155,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable1",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(3, <DropTableModel>{
            "name": "DropTable3b",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotRe1",
                    "chance": 0.4,
                    "quantity": 25,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotMana1",
                    "chance": 0.4,
                    "quantity": 25,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues5",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues4",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable1",
                    "chance": 0.0055,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(4, <DropTableModel>{
            "name": "DropTable3c",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotRe1",
                    "chance": 0.4,
                    "quantity": 25,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotMana1",
                    "chance": 0.4,
                    "quantity": 25,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable1",
                    "chance": 0.0055,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(5, <DropTableModel>{
            "name": "DropTable4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "StoneA1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneT1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB11",
                    "chance": 0.0009,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotGr1",
                    "chance": 0.2,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA13",
                    "chance": 0.00015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolBronze3",
                    "chance": 0.001155,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable1",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(6, <DropTableModel>{
            "name": "DropTable5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Leaf1",
                    "chance": 0.5,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneT1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotOr1",
                    "chance": 0.1,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB9",
                    "chance": 0.0015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolSilver0",
                    "chance": 0.000735,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable1",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(7, <DropTableModel>{
            "name": "SuperDropTable1",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Trophy2",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SilverPen",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.1,
                    "quantity": 3623100,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "ResetFrag",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "TalentBook1",
                    "chance": 0.1,
                    "quantity": 362450,
                    "kind": DropKindEnum.Talent,
                    "questLink": undefined
                },
                {
                    "item": "FoodG4",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolSilverMoney",
                    "chance": 0.0315,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolSilverDamage",
                    "chance": 0.03255,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolBronzeEXP",
                    "chance": 0.03045,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ1",
                    "chance": 0.85,
                    "quantity": 2,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(8, <DropTableModel>{
            "name": "DropTable5b",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues2",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues4",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues14",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues3",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues7",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues15",
                    "chance": 0.02,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(9, <DropTableModel>{
            "name": "DropTable5c",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues8",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues9",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues10",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(10, <DropTableModel>{
            "name": "DropTable6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "InvBag7",
                    "chance": 0.0018,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodHealth6",
                    "chance": 0.42,
                    "quantity": 15,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotGr2",
                    "chance": 0.4,
                    "quantity": 25,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB15",
                    "chance": 0.0006,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues12",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest32",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "XxX_Cattleprod_XxX3"
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 7,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest23",
                    "chance": 0.3,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "ObolSilver1",
                    "chance": 0.000735,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable2",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(11, <DropTableModel>{
            "name": "DropTable7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "InvStorage14",
                    "chance": 0.0012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneA2b",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodHealth7",
                    "chance": 0.42,
                    "quantity": 15,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB16",
                    "chance": 0.0004,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues11",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest32",
                    "chance": 0.9,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": "XxX_Cattleprod_XxX3"
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest23",
                    "chance": 0.3,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "ObolSilver2",
                    "chance": 0.000735,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable2",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(12, <DropTableModel>{
            "name": "DropTable8",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "MidnightCookie",
                    "chance": 0.003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA17",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotRe3",
                    "chance": 0.4,
                    "quantity": 25,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB24",
                    "chance": 0.00015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues13",
                    "chance": 0.07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest23",
                    "chance": 0.3,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "ObolSilver3",
                    "chance": 0.000735,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable2",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(13, <DropTableModel>{
            "name": "DropTable9",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "StampB23",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentHats27",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable2",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(14, <DropTableModel>{
            "name": "DropTable10",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "StoneA2",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneT1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotGr1",
                    "chance": 0.2,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable2",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(15, <DropTableModel>{
            "name": "DropTable11",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Leaf2",
                    "chance": 0.5,
                    "quantity": 4,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneW2",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneT1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotOr1",
                    "chance": 0.07,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB13",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable2",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(16, <DropTableModel>{
            "name": "DropTable12",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "StoneT2",
                    "chance": 0.002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneT1",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA11",
                    "chance": 0.0002,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotOr1",
                    "chance": 0.07,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB21",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable2",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(17, <DropTableModel>{
            "name": "DropTable13",
            "drops": [
                {
                    "item": "ExpBalloon1",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PremiumGem",
                    "chance": 1,
                    "quantity": 4,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy1",
                    "chance": 0.6,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy2",
                    "chance": 0.4,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy3",
                    "chance": 0.1,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy4",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy5",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Timecandy6",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(18, <DropTableModel>{
            "name": "SuperDropTable2",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SilverPen",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Trophy2",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ResetFrag",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG3",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolGold3",
                    "chance": 0.01575,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolSilverLuck",
                    "chance": 0.02625,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolBronzeDef",
                    "chance": 0.03045,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ1",
                    "chance": 0.7,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(19, <DropTableModel>{
            "name": "DropTable14",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "StampB30",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PureWater",
                    "chance": 0.022,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB36",
                    "chance": 0.0006,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues18",
                    "chance": 0.05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues2",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotOr3",
                    "chance": 0.15,
                    "quantity": 25,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest23",
                    "chance": 0.3,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "ObolBronzeWorship",
                    "chance": 0.000945,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable3",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(20, <DropTableModel>{
            "name": "DropTable15",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "StampC19",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PureWater",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA20",
                    "chance": 0.00015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodHealth10",
                    "chance": 0.5,
                    "quantity": 15,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SmithingRecipes3",
                    "chance": 0.002,
                    "quantity": 63,
                    "kind": DropKindEnum.Recipe,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues18",
                    "chance": 0.04,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 9,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest23",
                    "chance": 0.3,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "ObolBronzeTrapping",
                    "chance": 0.000945,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable3",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(21, <DropTableModel>{
            "name": "DropTable16",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "StampB34",
                    "chance": 0.0001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "PureWater",
                    "chance": 0.027,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA27",
                    "chance": 8e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotYe2",
                    "chance": 0.1,
                    "quantity": 25,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues4",
                    "chance": 0.03,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 10,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest23",
                    "chance": 0.3,
                    "quantity": 5,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "ObolBronzeCons",
                    "chance": 0.000945,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable3",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(22, <DropTableModel>{
            "name": "DropTable17",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Leaf3",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB25",
                    "chance": 0.0012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable3",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(23, <DropTableModel>{
            "name": "DropTable18",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "StampB27",
                    "chance": 0.0012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable3",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(24, <DropTableModel>{
            "name": "SuperDropTable3",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SilverPen",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB31",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Trophy2",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ResetFrag",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG5",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG8",
                    "chance": 0.4,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ObolBronzeKill",
                    "chance": 0.03045,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ2",
                    "chance": 0.7,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(25, <DropTableModel>{
            "name": "DropTable19",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues20",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA31",
                    "chance": 0.00027,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Weight7",
                    "chance": 0.00023,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable4",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(26, <DropTableModel>{
            "name": "DropTable20",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues21",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Line8",
                    "chance": 0.00015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotMana4",
                    "chance": 0.15,
                    "quantity": 50,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable4",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(27, <DropTableModel>{
            "name": "DropTable21",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues22",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA32",
                    "chance": 0.00018,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Weight13",
                    "chance": 5e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable4",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(28, <DropTableModel>{
            "name": "DropTable22",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Leaf4",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Weight4",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable4",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(29, <DropTableModel>{
            "name": "DropTable23",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Line13",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable4",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(30, <DropTableModel>{
            "name": "SuperDropTable4",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SilverPen",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Trophy2",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ResetFrag",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG7",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ2",
                    "chance": 0.7,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(31, <DropTableModel>{
            "name": "DropTable25",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues23",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA33",
                    "chance": 0.00017,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG10",
                    "chance": 0.0063,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotYe5",
                    "chance": 0.1,
                    "quantity": 20,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "InvStorage24",
                    "chance": 0.0012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable5",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(32, <DropTableModel>{
            "name": "DropTable26",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues25",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA35",
                    "chance": 0.00015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG9",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotYe5",
                    "chance": 0.14,
                    "quantity": 20,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "InvStorage25",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable5",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(33, <DropTableModel>{
            "name": "DropTable27",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues24",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Weight9",
                    "chance": 0.00023,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG9",
                    "chance": 0.025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG10",
                    "chance": 0.0083,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodPotYe5",
                    "chance": 0.19,
                    "quantity": 20,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable5",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(34, <DropTableModel>{
            "name": "DropTable28",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Leaf5",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Line4",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable5",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(35, <DropTableModel>{
            "name": "SuperDropTable5",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SilverPen",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Trophy2",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "ResetFrag",
                    "chance": 0.15,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG9",
                    "chance": 0.5,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ3",
                    "chance": 0.25,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(36, <DropTableModel>{
            "name": "DropTable29",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "FoodG12",
                    "chance": 0.004,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB52",
                    "chance": 0.00013,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues26",
                    "chance": 0.01,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB50",
                    "chance": 0.00025,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable6",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(37, <DropTableModel>{
            "name": "DropTable30",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues27",
                    "chance": 0.008,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "FoodG11",
                    "chance": 0.0063,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB49",
                    "chance": 0.00017,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable6",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(38, <DropTableModel>{
            "name": "DropTable31",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues28",
                    "chance": 0.007,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampA42",
                    "chance": 0.00012,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable6",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(39, <DropTableModel>{
            "name": "DropTable32",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "FoodG12",
                    "chance": 0.0065,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampB54",
                    "chance": 8e-05,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable6",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(40, <DropTableModel>{
            "name": "DropTable33",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Leaf6",
                    "chance": 0.5,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable6",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(41, <DropTableModel>{
            "name": "SuperDropTable6",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SilverPen",
                    "chance": 0.09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StampC23",
                    "chance": 0.0009,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Trophy2",
                    "chance": 0.0003,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "StoneZ4",
                    "chance": 0.015,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(42, <DropTableModel>{
            "name": "DropTable34",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "FoodG14",
                    "chance": 0.0004,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues31",
                    "chance": 0.0008,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable7",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(43, <DropTableModel>{
            "name": "DropTable35",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable7",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(44, <DropTableModel>{
            "name": "DropTable36",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable7",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(45, <DropTableModel>{
            "name": "DropTable37",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "Quest24",
                    "chance": 0.5,
                    "quantity": 8,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "Quest22",
                    "chance": 0.2,
                    "quantity": 3,
                    "kind": DropKindEnum.Item,
                    "questLink": "Mutton4"
                },
                {
                    "item": "SuperDropTable7",
                    "chance": 0.005,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(46, <DropTableModel>{
            "name": "DropTable38",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "SuperDropTable6",
                    "chance": 0.006,
                    "quantity": 1,
                    "kind": DropKindEnum.SubTable,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(47, <DropTableModel>{
            "name": "SuperDropTable7",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "EquipmentStatues32",
                    "chance": 0.001,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "Trophy25",
                    "chance": 2e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        }),
        new DropTableBase(48, <DropTableModel>{
            "name": "DropTable39",
            "drops": [
                {
                    "item": "COIN",
                    "chance": 0,
                    "quantity": 1,
                    "kind": DropKindEnum.Coin,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape6",
                    "chance": 1e-06,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape7",
                    "chance": 1e-07,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape8",
                    "chance": 1e-08,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape9",
                    "chance": 1e-09,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape10",
                    "chance": 1e-10,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                },
                {
                    "item": "HoleGshape11",
                    "chance": 1e-11,
                    "quantity": 1,
                    "kind": DropKindEnum.Item,
                    "questLink": undefined
                }
            ]
        })    
]
}

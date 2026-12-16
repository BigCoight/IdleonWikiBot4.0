import { DropKindEnum } from '../enum/dropKindEnum';
import { DropEntryModel } from '../model/dropEntryModel';

export class DropEntryBase { constructor(public index: number, public data: DropEntryModel) { } }



export const initDropTableEntryRepo = () => {
    return [    
        new DropEntryBase(0, <DropEntryModel>{
            "kind": DropKindEnum.Recipe,
            "chance": 0.008,
            "table": undefined,
            "rolls": undefined,
            "tab": 1,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable1"
        }),
        new DropEntryBase(1, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.01,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentHats5",
            "quantity": 1,
            "ofTable": "DropTable1"
        }),
        new DropEntryBase(2, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.02,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentPants10",
            "quantity": 1,
            "ofTable": "DropTable1"
        }),
        new DropEntryBase(3, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0012,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB3",
            "quantity": 1,
            "ofTable": "DropTable1"
        }),
        new DropEntryBase(4, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 3,
            "ofTable": "DropTable1"
        }),
        new DropEntryBase(5, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.001155,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronze0",
            "quantity": 1,
            "ofTable": "DropTable1"
        }),
        new DropEntryBase(6, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.004,
            "table": "SuperDropTable1",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable1"
        }),
        new DropEntryBase(7, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.12,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues1",
            "quantity": 1,
            "ofTable": "DropTable2"
        }),
        new DropEntryBase(8, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotOr2",
            "quantity": 10,
            "ofTable": "DropTable2"
        }),
        new DropEntryBase(9, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.02,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "rtt0",
            "quantity": 1,
            "ofTable": "DropTable2"
        }),
        new DropEntryBase(10, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.01,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentShirts21",
            "quantity": 1,
            "ofTable": "DropTable2"
        }),
        new DropEntryBase(11, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.3,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest21",
            "quantity": 1,
            "ofTable": "DropTable2"
        }),
        new DropEntryBase(12, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 4,
            "ofTable": "DropTable2"
        }),
        new DropEntryBase(13, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.001155,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronze1",
            "quantity": 1,
            "ofTable": "DropTable2"
        }),
        new DropEntryBase(14, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.0045,
            "table": "SuperDropTable1",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable2"
        }),
        new DropEntryBase(15, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.12,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues5",
            "quantity": 1,
            "ofTable": "DropTable3"
        }),
        new DropEntryBase(16, <DropEntryModel>{
            "kind": DropKindEnum.Recipe,
            "chance": 5e-05,
            "table": undefined,
            "rolls": undefined,
            "tab": 1,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable3"
        }),
        new DropEntryBase(17, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneT2",
            "quantity": 1,
            "ofTable": "DropTable3"
        }),
        new DropEntryBase(18, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "rtt0",
            "quantity": 1,
            "ofTable": "DropTable3"
        }),
        new DropEntryBase(19, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 6,
            "ofTable": "DropTable3"
        }),
        new DropEntryBase(20, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.001155,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronze2",
            "quantity": 1,
            "ofTable": "DropTable3"
        }),
        new DropEntryBase(21, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable1",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable3"
        }),
        new DropEntryBase(22, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.4,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotRe1",
            "quantity": 25,
            "ofTable": "DropTable3b"
        }),
        new DropEntryBase(23, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.4,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotMana1",
            "quantity": 25,
            "ofTable": "DropTable3b"
        }),
        new DropEntryBase(24, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.09,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues5",
            "quantity": 1,
            "ofTable": "DropTable3b"
        }),
        new DropEntryBase(25, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues4",
            "quantity": 1,
            "ofTable": "DropTable3b"
        }),
        new DropEntryBase(26, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 3,
            "ofTable": "DropTable3b"
        }),
        new DropEntryBase(27, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.0055,
            "table": "SuperDropTable1",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable3b"
        }),
        new DropEntryBase(28, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.4,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotRe1",
            "quantity": 25,
            "ofTable": "DropTable3c"
        }),
        new DropEntryBase(29, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.4,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotMana1",
            "quantity": 25,
            "ofTable": "DropTable3c"
        }),
        new DropEntryBase(30, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 3,
            "ofTable": "DropTable3c"
        }),
        new DropEntryBase(31, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.0055,
            "table": "SuperDropTable1",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable3c"
        }),
        new DropEntryBase(32, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneA1",
            "quantity": 1,
            "ofTable": "DropTable4"
        }),
        new DropEntryBase(33, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneT1",
            "quantity": 1,
            "ofTable": "DropTable4"
        }),
        new DropEntryBase(34, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0009,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB11",
            "quantity": 1,
            "ofTable": "DropTable4"
        }),
        new DropEntryBase(35, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotGr1",
            "quantity": 5,
            "ofTable": "DropTable4"
        }),
        new DropEntryBase(36, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA13",
            "quantity": 1,
            "ofTable": "DropTable4"
        }),
        new DropEntryBase(37, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.001155,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronze3",
            "quantity": 1,
            "ofTable": "DropTable4"
        }),
        new DropEntryBase(38, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable1",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable4"
        }),
        new DropEntryBase(39, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Leaf1",
            "quantity": 5,
            "ofTable": "DropTable5"
        }),
        new DropEntryBase(40, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneW1",
            "quantity": 1,
            "ofTable": "DropTable5"
        }),
        new DropEntryBase(41, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneT1",
            "quantity": 1,
            "ofTable": "DropTable5"
        }),
        new DropEntryBase(42, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.1,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotOr1",
            "quantity": 5,
            "ofTable": "DropTable5"
        }),
        new DropEntryBase(43, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB9",
            "quantity": 1,
            "ofTable": "DropTable5"
        }),
        new DropEntryBase(44, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.000735,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolSilver0",
            "quantity": 1,
            "ofTable": "DropTable5"
        }),
        new DropEntryBase(45, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable1",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable5"
        }),
        new DropEntryBase(46, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Trophy2",
            "quantity": 1,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(47, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.07,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "SilverPen",
            "quantity": 1,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(48, <DropEntryModel>{
            "kind": DropKindEnum.Talent,
            "chance": 0.1,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(49, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.1,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ResetFrag",
            "quantity": 1,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(50, <DropEntryModel>{
            "kind": DropKindEnum.Talent,
            "chance": 0.1,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(51, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG4",
            "quantity": 1,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(52, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0315,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolSilverMoney",
            "quantity": 1,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(53, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03255,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolSilverDamage",
            "quantity": 1,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(54, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03045,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronzeEXP",
            "quantity": 1,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(55, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.85,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneZ1",
            "quantity": 2,
            "ofTable": "SuperDropTable1"
        }),
        new DropEntryBase(56, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.07,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues2",
            "quantity": 1,
            "ofTable": "DropTable5b"
        }),
        new DropEntryBase(57, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues4",
            "quantity": 1,
            "ofTable": "DropTable5b"
        }),
        new DropEntryBase(58, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues14",
            "quantity": 1,
            "ofTable": "DropTable5b"
        }),
        new DropEntryBase(59, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues3",
            "quantity": 1,
            "ofTable": "DropTable5b"
        }),
        new DropEntryBase(60, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues7",
            "quantity": 1,
            "ofTable": "DropTable5b"
        }),
        new DropEntryBase(61, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.02,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues15",
            "quantity": 1,
            "ofTable": "DropTable5b"
        }),
        new DropEntryBase(62, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues8",
            "quantity": 1,
            "ofTable": "DropTable5c"
        }),
        new DropEntryBase(63, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues9",
            "quantity": 1,
            "ofTable": "DropTable5c"
        }),
        new DropEntryBase(64, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues10",
            "quantity": 1,
            "ofTable": "DropTable5c"
        }),
        new DropEntryBase(65, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0018,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "InvBag7",
            "quantity": 1,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(66, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.42,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodHealth6",
            "quantity": 15,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(67, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.4,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotGr2",
            "quantity": 25,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(68, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0006,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB15",
            "quantity": 1,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(69, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.07,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues12",
            "quantity": 1,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(70, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.6,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest32",
            "quantity": 1,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(71, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 7,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(72, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.3,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest23",
            "quantity": 3,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(73, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.000735,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolSilver1",
            "quantity": 1,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(74, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable2",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable6"
        }),
        new DropEntryBase(75, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0012,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "InvStorage14",
            "quantity": 1,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(76, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.005,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneA2b",
            "quantity": 1,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(77, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.42,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodHealth7",
            "quantity": 15,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(78, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0004,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB16",
            "quantity": 1,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(79, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.04,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues11",
            "quantity": 1,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(80, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.9,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest32",
            "quantity": 1,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(81, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(82, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.3,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest23",
            "quantity": 3,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(83, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.000735,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolSilver2",
            "quantity": 1,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(84, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable2",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable7"
        }),
        new DropEntryBase(85, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "MidnightCookie",
            "quantity": 1,
            "ofTable": "DropTable8"
        }),
        new DropEntryBase(86, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.01,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA17",
            "quantity": 1,
            "ofTable": "DropTable8"
        }),
        new DropEntryBase(87, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.4,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotRe3",
            "quantity": 25,
            "ofTable": "DropTable8"
        }),
        new DropEntryBase(88, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB24",
            "quantity": 1,
            "ofTable": "DropTable8"
        }),
        new DropEntryBase(89, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.07,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues13",
            "quantity": 1,
            "ofTable": "DropTable8"
        }),
        new DropEntryBase(90, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable8"
        }),
        new DropEntryBase(91, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.3,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest23",
            "quantity": 3,
            "ofTable": "DropTable8"
        }),
        new DropEntryBase(92, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.000735,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolSilver3",
            "quantity": 1,
            "ofTable": "DropTable8"
        }),
        new DropEntryBase(93, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable2",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable8"
        }),
        new DropEntryBase(94, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.001,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB23",
            "quantity": 1,
            "ofTable": "DropTable9"
        }),
        new DropEntryBase(95, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0001,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentHats27",
            "quantity": 1,
            "ofTable": "DropTable9"
        }),
        new DropEntryBase(96, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable2",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable9"
        }),
        new DropEntryBase(97, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.002,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneA2",
            "quantity": 1,
            "ofTable": "DropTable10"
        }),
        new DropEntryBase(98, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneT1",
            "quantity": 1,
            "ofTable": "DropTable10"
        }),
        new DropEntryBase(99, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotGr1",
            "quantity": 5,
            "ofTable": "DropTable10"
        }),
        new DropEntryBase(100, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable2",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable10"
        }),
        new DropEntryBase(101, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Leaf2",
            "quantity": 4,
            "ofTable": "DropTable11"
        }),
        new DropEntryBase(102, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.002,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneW2",
            "quantity": 1,
            "ofTable": "DropTable11"
        }),
        new DropEntryBase(103, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneT1",
            "quantity": 1,
            "ofTable": "DropTable11"
        }),
        new DropEntryBase(104, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.07,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotOr1",
            "quantity": 5,
            "ofTable": "DropTable11"
        }),
        new DropEntryBase(105, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB13",
            "quantity": 1,
            "ofTable": "DropTable11"
        }),
        new DropEntryBase(106, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable2",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable11"
        }),
        new DropEntryBase(107, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.002,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneT2",
            "quantity": 1,
            "ofTable": "DropTable12"
        }),
        new DropEntryBase(108, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneT1",
            "quantity": 1,
            "ofTable": "DropTable12"
        }),
        new DropEntryBase(109, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0002,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA11",
            "quantity": 1,
            "ofTable": "DropTable12"
        }),
        new DropEntryBase(110, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.07,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotOr1",
            "quantity": 5,
            "ofTable": "DropTable12"
        }),
        new DropEntryBase(111, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0001,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB21",
            "quantity": 1,
            "ofTable": "DropTable12"
        }),
        new DropEntryBase(112, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable2",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable12"
        }),
        new DropEntryBase(113, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ExpBalloon1",
            "quantity": 1,
            "ofTable": "DropTable13"
        }),
        new DropEntryBase(114, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 1,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "PremiumGem",
            "quantity": 4,
            "ofTable": "DropTable13"
        }),
        new DropEntryBase(115, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.6,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Timecandy1",
            "quantity": 1,
            "ofTable": "DropTable13"
        }),
        new DropEntryBase(116, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.4,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Timecandy2",
            "quantity": 1,
            "ofTable": "DropTable13"
        }),
        new DropEntryBase(117, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.1,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Timecandy3",
            "quantity": 1,
            "ofTable": "DropTable13"
        }),
        new DropEntryBase(118, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Timecandy4",
            "quantity": 1,
            "ofTable": "DropTable13"
        }),
        new DropEntryBase(119, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.005,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Timecandy5",
            "quantity": 1,
            "ofTable": "DropTable13"
        }),
        new DropEntryBase(120, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Timecandy6",
            "quantity": 1,
            "ofTable": "DropTable13"
        }),
        new DropEntryBase(121, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.09,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "SilverPen",
            "quantity": 1,
            "ofTable": "SuperDropTable2"
        }),
        new DropEntryBase(122, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Trophy2",
            "quantity": 1,
            "ofTable": "SuperDropTable2"
        }),
        new DropEntryBase(123, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.15,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ResetFrag",
            "quantity": 1,
            "ofTable": "SuperDropTable2"
        }),
        new DropEntryBase(124, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG3",
            "quantity": 1,
            "ofTable": "SuperDropTable2"
        }),
        new DropEntryBase(125, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.01575,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolGold3",
            "quantity": 1,
            "ofTable": "SuperDropTable2"
        }),
        new DropEntryBase(126, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.02625,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolSilverLuck",
            "quantity": 1,
            "ofTable": "SuperDropTable2"
        }),
        new DropEntryBase(127, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03045,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronzeDef",
            "quantity": 1,
            "ofTable": "SuperDropTable2"
        }),
        new DropEntryBase(128, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.7,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneZ1",
            "quantity": 3,
            "ofTable": "SuperDropTable2"
        }),
        new DropEntryBase(129, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.001,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB30",
            "quantity": 1,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(130, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.022,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "PureWater",
            "quantity": 1,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(131, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0006,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB36",
            "quantity": 1,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(132, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues18",
            "quantity": 1,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(133, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues2",
            "quantity": 1,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(134, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.15,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotOr3",
            "quantity": 25,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(135, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(136, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.3,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest23",
            "quantity": 5,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(137, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(138, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.000945,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronzeWorship",
            "quantity": 1,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(139, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable3",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable14"
        }),
        new DropEntryBase(140, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampC19",
            "quantity": 1,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(141, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.025,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "PureWater",
            "quantity": 1,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(142, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA20",
            "quantity": 1,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(143, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodHealth10",
            "quantity": 15,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(144, <DropEntryModel>{
            "kind": DropKindEnum.Recipe,
            "chance": 0.002,
            "table": undefined,
            "rolls": undefined,
            "tab": 3,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(145, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.04,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues18",
            "quantity": 1,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(146, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 9,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(147, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.3,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest23",
            "quantity": 5,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(148, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(149, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.000945,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronzeTrapping",
            "quantity": 1,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(150, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable3",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable15"
        }),
        new DropEntryBase(151, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0001,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB34",
            "quantity": 1,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(152, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.027,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "PureWater",
            "quantity": 1,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(153, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 8e-05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA27",
            "quantity": 1,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(154, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.1,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotYe2",
            "quantity": 25,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(155, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues4",
            "quantity": 1,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(156, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 10,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(157, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(158, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.3,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest23",
            "quantity": 5,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(159, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.000945,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronzeCons",
            "quantity": 1,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(160, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable3",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable16"
        }),
        new DropEntryBase(161, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Leaf3",
            "quantity": 3,
            "ofTable": "DropTable17"
        }),
        new DropEntryBase(162, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0012,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB25",
            "quantity": 1,
            "ofTable": "DropTable17"
        }),
        new DropEntryBase(163, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable3",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable17"
        }),
        new DropEntryBase(164, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0012,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB27",
            "quantity": 1,
            "ofTable": "DropTable18"
        }),
        new DropEntryBase(165, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable3",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable18"
        }),
        new DropEntryBase(166, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.09,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "SilverPen",
            "quantity": 1,
            "ofTable": "SuperDropTable3"
        }),
        new DropEntryBase(167, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB31",
            "quantity": 1,
            "ofTable": "SuperDropTable3"
        }),
        new DropEntryBase(168, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Trophy2",
            "quantity": 1,
            "ofTable": "SuperDropTable3"
        }),
        new DropEntryBase(169, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.15,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ResetFrag",
            "quantity": 1,
            "ofTable": "SuperDropTable3"
        }),
        new DropEntryBase(170, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG5",
            "quantity": 1,
            "ofTable": "SuperDropTable3"
        }),
        new DropEntryBase(171, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.4,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG8",
            "quantity": 1,
            "ofTable": "SuperDropTable3"
        }),
        new DropEntryBase(172, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.03045,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ObolBronzeKill",
            "quantity": 1,
            "ofTable": "SuperDropTable3"
        }),
        new DropEntryBase(173, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.7,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneZ2",
            "quantity": 3,
            "ofTable": "SuperDropTable3"
        }),
        new DropEntryBase(174, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.025,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues20",
            "quantity": 1,
            "ofTable": "DropTable19"
        }),
        new DropEntryBase(175, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00027,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA31",
            "quantity": 1,
            "ofTable": "DropTable19"
        }),
        new DropEntryBase(176, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00023,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Weight7",
            "quantity": 1,
            "ofTable": "DropTable19"
        }),
        new DropEntryBase(177, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable19"
        }),
        new DropEntryBase(178, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable19"
        }),
        new DropEntryBase(179, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable4",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable19"
        }),
        new DropEntryBase(180, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.025,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues21",
            "quantity": 1,
            "ofTable": "DropTable20"
        }),
        new DropEntryBase(181, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Line8",
            "quantity": 1,
            "ofTable": "DropTable20"
        }),
        new DropEntryBase(182, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.15,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotMana4",
            "quantity": 50,
            "ofTable": "DropTable20"
        }),
        new DropEntryBase(183, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable20"
        }),
        new DropEntryBase(184, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable20"
        }),
        new DropEntryBase(185, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable4",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable20"
        }),
        new DropEntryBase(186, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.025,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues22",
            "quantity": 1,
            "ofTable": "DropTable21"
        }),
        new DropEntryBase(187, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00018,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA32",
            "quantity": 1,
            "ofTable": "DropTable21"
        }),
        new DropEntryBase(188, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 5e-05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Weight13",
            "quantity": 1,
            "ofTable": "DropTable21"
        }),
        new DropEntryBase(189, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable21"
        }),
        new DropEntryBase(190, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable21"
        }),
        new DropEntryBase(191, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable4",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable21"
        }),
        new DropEntryBase(192, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Leaf4",
            "quantity": 3,
            "ofTable": "DropTable22"
        }),
        new DropEntryBase(193, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0008,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Weight4",
            "quantity": 1,
            "ofTable": "DropTable22"
        }),
        new DropEntryBase(194, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable4",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable22"
        }),
        new DropEntryBase(195, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0008,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Line13",
            "quantity": 1,
            "ofTable": "DropTable23"
        }),
        new DropEntryBase(196, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable4",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable23"
        }),
        new DropEntryBase(197, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.09,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "SilverPen",
            "quantity": 1,
            "ofTable": "SuperDropTable4"
        }),
        new DropEntryBase(198, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Trophy2",
            "quantity": 1,
            "ofTable": "SuperDropTable4"
        }),
        new DropEntryBase(199, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.15,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ResetFrag",
            "quantity": 1,
            "ofTable": "SuperDropTable4"
        }),
        new DropEntryBase(200, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG7",
            "quantity": 1,
            "ofTable": "SuperDropTable4"
        }),
        new DropEntryBase(201, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.7,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneZ2",
            "quantity": 3,
            "ofTable": "SuperDropTable4"
        }),
        new DropEntryBase(202, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues23",
            "quantity": 1,
            "ofTable": "DropTable25"
        }),
        new DropEntryBase(203, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00017,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA33",
            "quantity": 1,
            "ofTable": "DropTable25"
        }),
        new DropEntryBase(204, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0063,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG10",
            "quantity": 1,
            "ofTable": "DropTable25"
        }),
        new DropEntryBase(205, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.1,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotYe5",
            "quantity": 20,
            "ofTable": "DropTable25"
        }),
        new DropEntryBase(206, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0012,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "InvStorage24",
            "quantity": 1,
            "ofTable": "DropTable25"
        }),
        new DropEntryBase(207, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable25"
        }),
        new DropEntryBase(208, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable25"
        }),
        new DropEntryBase(209, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable5",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable25"
        }),
        new DropEntryBase(210, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues25",
            "quantity": 1,
            "ofTable": "DropTable26"
        }),
        new DropEntryBase(211, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA35",
            "quantity": 1,
            "ofTable": "DropTable26"
        }),
        new DropEntryBase(212, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG9",
            "quantity": 1,
            "ofTable": "DropTable26"
        }),
        new DropEntryBase(213, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.14,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotYe5",
            "quantity": 20,
            "ofTable": "DropTable26"
        }),
        new DropEntryBase(214, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "InvStorage25",
            "quantity": 1,
            "ofTable": "DropTable26"
        }),
        new DropEntryBase(215, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable26"
        }),
        new DropEntryBase(216, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable26"
        }),
        new DropEntryBase(217, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable5",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable26"
        }),
        new DropEntryBase(218, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues24",
            "quantity": 1,
            "ofTable": "DropTable27"
        }),
        new DropEntryBase(219, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00023,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Weight9",
            "quantity": 1,
            "ofTable": "DropTable27"
        }),
        new DropEntryBase(220, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.025,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG9",
            "quantity": 1,
            "ofTable": "DropTable27"
        }),
        new DropEntryBase(221, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0083,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG10",
            "quantity": 1,
            "ofTable": "DropTable27"
        }),
        new DropEntryBase(222, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.19,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodPotYe5",
            "quantity": 20,
            "ofTable": "DropTable27"
        }),
        new DropEntryBase(223, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable27"
        }),
        new DropEntryBase(224, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable27"
        }),
        new DropEntryBase(225, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable5",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable27"
        }),
        new DropEntryBase(226, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Leaf5",
            "quantity": 3,
            "ofTable": "DropTable28"
        }),
        new DropEntryBase(227, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0008,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Line4",
            "quantity": 1,
            "ofTable": "DropTable28"
        }),
        new DropEntryBase(228, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable5",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable28"
        }),
        new DropEntryBase(229, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.09,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "SilverPen",
            "quantity": 1,
            "ofTable": "SuperDropTable5"
        }),
        new DropEntryBase(230, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Trophy2",
            "quantity": 1,
            "ofTable": "SuperDropTable5"
        }),
        new DropEntryBase(231, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.15,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "ResetFrag",
            "quantity": 1,
            "ofTable": "SuperDropTable5"
        }),
        new DropEntryBase(232, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG9",
            "quantity": 1,
            "ofTable": "SuperDropTable5"
        }),
        new DropEntryBase(233, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.25,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneZ3",
            "quantity": 1,
            "ofTable": "SuperDropTable5"
        }),
        new DropEntryBase(234, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.004,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG12",
            "quantity": 1,
            "ofTable": "DropTable29"
        }),
        new DropEntryBase(235, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00013,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB52",
            "quantity": 1,
            "ofTable": "DropTable29"
        }),
        new DropEntryBase(236, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.01,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues26",
            "quantity": 1,
            "ofTable": "DropTable29"
        }),
        new DropEntryBase(237, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00025,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB50",
            "quantity": 1,
            "ofTable": "DropTable29"
        }),
        new DropEntryBase(238, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable29"
        }),
        new DropEntryBase(239, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable29"
        }),
        new DropEntryBase(240, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable6",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable29"
        }),
        new DropEntryBase(241, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.008,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues27",
            "quantity": 1,
            "ofTable": "DropTable30"
        }),
        new DropEntryBase(242, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0063,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG11",
            "quantity": 1,
            "ofTable": "DropTable30"
        }),
        new DropEntryBase(243, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00017,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB49",
            "quantity": 1,
            "ofTable": "DropTable30"
        }),
        new DropEntryBase(244, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable30"
        }),
        new DropEntryBase(245, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable30"
        }),
        new DropEntryBase(246, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable6",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable30"
        }),
        new DropEntryBase(247, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.007,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues28",
            "quantity": 1,
            "ofTable": "DropTable31"
        }),
        new DropEntryBase(248, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.00012,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampA42",
            "quantity": 1,
            "ofTable": "DropTable31"
        }),
        new DropEntryBase(249, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable31"
        }),
        new DropEntryBase(250, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable31"
        }),
        new DropEntryBase(251, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable6",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable31"
        }),
        new DropEntryBase(252, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0065,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG12",
            "quantity": 1,
            "ofTable": "DropTable32"
        }),
        new DropEntryBase(253, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 8e-05,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampB54",
            "quantity": 1,
            "ofTable": "DropTable32"
        }),
        new DropEntryBase(254, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable32"
        }),
        new DropEntryBase(255, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable32"
        }),
        new DropEntryBase(256, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable6",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable32"
        }),
        new DropEntryBase(257, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Leaf6",
            "quantity": 3,
            "ofTable": "DropTable33"
        }),
        new DropEntryBase(258, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable6",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable33"
        }),
        new DropEntryBase(259, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.09,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "SilverPen",
            "quantity": 1,
            "ofTable": "SuperDropTable6"
        }),
        new DropEntryBase(260, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0009,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StampC23",
            "quantity": 1,
            "ofTable": "SuperDropTable6"
        }),
        new DropEntryBase(261, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0003,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Trophy2",
            "quantity": 1,
            "ofTable": "SuperDropTable6"
        }),
        new DropEntryBase(262, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.015,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "StoneZ4",
            "quantity": 1,
            "ofTable": "SuperDropTable6"
        }),
        new DropEntryBase(263, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0004,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "FoodG14",
            "quantity": 1,
            "ofTable": "DropTable34"
        }),
        new DropEntryBase(264, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.0008,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues31",
            "quantity": 1,
            "ofTable": "DropTable34"
        }),
        new DropEntryBase(265, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable34"
        }),
        new DropEntryBase(266, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable34"
        }),
        new DropEntryBase(267, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable7",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable34"
        }),
        new DropEntryBase(268, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable35"
        }),
        new DropEntryBase(269, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable35"
        }),
        new DropEntryBase(270, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable7",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable35"
        }),
        new DropEntryBase(271, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable36"
        }),
        new DropEntryBase(272, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable36"
        }),
        new DropEntryBase(273, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable7",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable36"
        }),
        new DropEntryBase(274, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.5,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest24",
            "quantity": 8,
            "ofTable": "DropTable37"
        }),
        new DropEntryBase(275, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.2,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Quest22",
            "quantity": 3,
            "ofTable": "DropTable37"
        }),
        new DropEntryBase(276, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.005,
            "table": "SuperDropTable7",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable37"
        }),
        new DropEntryBase(277, <DropEntryModel>{
            "kind": DropKindEnum.SubTable,
            "chance": 0.006,
            "table": "SuperDropTable6",
            "rolls": 1,
            "tab": undefined,
            "item": undefined,
            "quantity": undefined,
            "ofTable": "DropTable38"
        }),
        new DropEntryBase(278, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 0.001,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "EquipmentStatues32",
            "quantity": 1,
            "ofTable": "SuperDropTable7"
        }),
        new DropEntryBase(279, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 2e-07,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "Trophy25",
            "quantity": 1,
            "ofTable": "SuperDropTable7"
        }),
        new DropEntryBase(280, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 1e-06,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "HoleGshape6",
            "quantity": 1,
            "ofTable": "DropTable39"
        }),
        new DropEntryBase(281, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 1e-07,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "HoleGshape7",
            "quantity": 1,
            "ofTable": "DropTable39"
        }),
        new DropEntryBase(282, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 1e-08,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "HoleGshape8",
            "quantity": 1,
            "ofTable": "DropTable39"
        }),
        new DropEntryBase(283, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 1e-09,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "HoleGshape9",
            "quantity": 1,
            "ofTable": "DropTable39"
        }),
        new DropEntryBase(284, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 1e-10,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "HoleGshape10",
            "quantity": 1,
            "ofTable": "DropTable39"
        }),
        new DropEntryBase(285, <DropEntryModel>{
            "kind": DropKindEnum.Item,
            "chance": 1e-11,
            "table": undefined,
            "rolls": undefined,
            "tab": undefined,
            "item": "HoleGshape11",
            "quantity": 1,
            "ofTable": "DropTable39"
        })    
]
}

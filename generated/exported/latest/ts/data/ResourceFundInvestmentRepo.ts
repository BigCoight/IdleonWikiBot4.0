import { GameText } from '../model/gameText';
import { ResourceFundInvestmentModel } from '../model/resourceFundInvestmentModel';

export class ResourceFundInvestmentBase { constructor(public index: number, public data: ResourceFundInvestmentModel) { } }



export const initResourceFundInvestmentRepo = () => {
    return [    
        new ResourceFundInvestmentBase(0, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 0,
            "name": new GameText("Starting_Copper_Investment"),
            "resource": "Copper",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 10,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(1, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 1,
            "name": new GameText("Small_Stash_of_Copper"),
            "resource": "Copper",
            "costTier": 1,
            "bonusLine": 0,
            "bonus": 15,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(2, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 2,
            "name": new GameText("Two_Fiddy_Copper"),
            "resource": "Copper",
            "costTier": 2,
            "bonusLine": 0,
            "bonus": 20,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(3, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 3,
            "name": new GameText("Starting_Iron_Investment"),
            "resource": "Iron",
            "costTier": 0,
            "bonusLine": 1,
            "bonus": 10,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(4, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 4,
            "name": new GameText("Grand_Copper_Deposit"),
            "resource": "Copper",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 25,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(5, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 5,
            "name": new GameText("Small_Stash_of_Iron"),
            "resource": "Iron",
            "costTier": 1,
            "bonusLine": 0,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(6, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 6,
            "name": new GameText("Starting_Gold_Investment"),
            "resource": "Gold",
            "costTier": 0,
            "bonusLine": 1,
            "bonus": 15,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(7, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 7,
            "name": new GameText("Equitable_Copper_Stake"),
            "resource": "Copper",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 60,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(8, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 8,
            "name": new GameText("Two_Fiddy_Iron"),
            "resource": "Iron",
            "costTier": 2,
            "bonusLine": 2,
            "bonus": 5,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(9, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 9,
            "name": new GameText("Big_Copper_Business"),
            "resource": "Copper",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 75,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(10, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 10,
            "name": new GameText("Small_Stash_of_Gold"),
            "resource": "Gold",
            "costTier": 1,
            "bonusLine": 0,
            "bonus": 100,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(11, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 11,
            "name": new GameText("Grand_Iron_Deposit"),
            "resource": "Iron",
            "costTier": 3,
            "bonusLine": 6,
            "bonus": 10,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(12, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 12,
            "name": new GameText("Starting_Plat_Investment"),
            "resource": "Plat",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 125,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(13, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 13,
            "name": new GameText("Two_Fiddy_Gold"),
            "resource": "Gold",
            "costTier": 2,
            "bonusLine": 1,
            "bonus": 25,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(14, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 14,
            "name": new GameText("True_Copper_Capitalism"),
            "resource": "Copper",
            "costTier": 6,
            "bonusLine": 3,
            "bonus": 20,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(15, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 15,
            "name": new GameText("Equitable_Iron_Stake"),
            "resource": "Iron",
            "costTier": 4,
            "bonusLine": 1,
            "bonus": 35,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(16, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 16,
            "name": new GameText("Mega_Copper_Magnate"),
            "resource": "Copper",
            "costTier": 7,
            "bonusLine": 0,
            "bonus": 150,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(17, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 17,
            "name": new GameText("Big_Iron_Business"),
            "resource": "Iron",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 40,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(18, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 18,
            "name": new GameText("Ultimate_Copper_Empire"),
            "resource": "Copper",
            "costTier": 8,
            "bonusLine": 3,
            "bonus": 40,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(19, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 19,
            "name": new GameText("Grand_Gold_Deposit"),
            "resource": "Gold",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 250,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(20, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 20,
            "name": new GameText("Small_Stash_of_Plat"),
            "resource": "Plat",
            "costTier": 1,
            "bonusLine": 6,
            "bonus": 20,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(21, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 21,
            "name": new GameText("Equitable_Gold_Stake"),
            "resource": "Gold",
            "costTier": 4,
            "bonusLine": 1,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(22, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 22,
            "name": new GameText("True_Iron_Capitalism"),
            "resource": "Iron",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 520,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(23, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 23,
            "name": new GameText("Two_Fiddy_Plat"),
            "resource": "Plat",
            "costTier": 2,
            "bonusLine": 4,
            "bonus": 30,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(24, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 24,
            "name": new GameText("Mega_Iron_Magnate"),
            "resource": "Iron",
            "costTier": 7,
            "bonusLine": 0,
            "bonus": 700,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(25, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 25,
            "name": new GameText("Starting_Dementia_Investment"),
            "resource": "Dementia",
            "costTier": 0,
            "bonusLine": 1,
            "bonus": 55,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(26, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 26,
            "name": new GameText("Ultimate_Iron_Empire"),
            "resource": "Iron",
            "costTier": 8,
            "bonusLine": 0,
            "bonus": 920,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(27, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 27,
            "name": new GameText("Big_Gold_Business"),
            "resource": "Gold",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 15,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(28, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 28,
            "name": new GameText("Grand_Plat_Deposit"),
            "resource": "Plat",
            "costTier": 3,
            "bonusLine": 6,
            "bonus": 30,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(29, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 29,
            "name": new GameText("Unstoppable_Copper_Billionaire"),
            "resource": "Copper",
            "costTier": 9,
            "bonusLine": 0,
            "bonus": 380,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(30, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 30,
            "name": new GameText("True_Gold_Capitalism"),
            "resource": "Gold",
            "costTier": 6,
            "bonusLine": 5,
            "bonus": 30,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(31, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 31,
            "name": new GameText("Small_Stash_of_Dementia"),
            "resource": "Dementia",
            "costTier": 1,
            "bonusLine": 0,
            "bonus": 1200,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(32, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 32,
            "name": new GameText("Equitable_Plat_Stake"),
            "resource": "Plat",
            "costTier": 4,
            "bonusLine": 6,
            "bonus": 40,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(33, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 33,
            "name": new GameText("Two_Fiddy_Dementia"),
            "resource": "Dementia",
            "costTier": 2,
            "bonusLine": 1,
            "bonus": 60,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(34, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 34,
            "name": new GameText("Big_Plat_Business"),
            "resource": "Plat",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(35, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 35,
            "name": new GameText("Mega_Gold_Magnate"),
            "resource": "Gold",
            "costTier": 7,
            "bonusLine": 6,
            "bonus": 55,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(36, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 36,
            "name": new GameText("Starting_Void_Investment"),
            "resource": "Void",
            "costTier": 0,
            "bonusLine": 7,
            "bonus": 2,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(37, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 37,
            "name": new GameText("Unstoppable_Iron_Billionaire"),
            "resource": "Iron",
            "costTier": 9,
            "bonusLine": 0,
            "bonus": 1600,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(38, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 38,
            "name": new GameText("Ultimate_Gold_Empire"),
            "resource": "Gold",
            "costTier": 8,
            "bonusLine": 2,
            "bonus": 20,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(39, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 39,
            "name": new GameText("True_Plat_Capitalism"),
            "resource": "Plat",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 2000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(40, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 40,
            "name": new GameText("Grand_Dementia_Deposit"),
            "resource": "Dementia",
            "costTier": 3,
            "bonusLine": 4,
            "bonus": 35,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(41, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 41,
            "name": new GameText("Equitable_Dementia_Stake"),
            "resource": "Dementia",
            "costTier": 4,
            "bonusLine": 3,
            "bonus": 70,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(42, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 42,
            "name": new GameText("Mega_Plat_Magnate"),
            "resource": "Plat",
            "costTier": 7,
            "bonusLine": 1,
            "bonus": 70,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(43, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 43,
            "name": new GameText("Small_Stash_of_Void"),
            "resource": "Void",
            "costTier": 1,
            "bonusLine": 0,
            "bonus": 3300,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(44, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 44,
            "name": new GameText("Starting_Lustre_Investment"),
            "resource": "Lustre",
            "costTier": 0,
            "bonusLine": 1,
            "bonus": 75,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(45, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 45,
            "name": new GameText("Two_Fiddy_Void"),
            "resource": "Void",
            "costTier": 2,
            "bonusLine": 0,
            "bonus": 4200,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(46, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 46,
            "name": new GameText("Big_Dementia_Business"),
            "resource": "Dementia",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 85,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(47, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 47,
            "name": new GameText("Unstoppable_Gold_Billionaire"),
            "resource": "Gold",
            "costTier": 9,
            "bonusLine": 0,
            "bonus": 2600,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(48, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 48,
            "name": new GameText("Small_Stash_of_Lustre"),
            "resource": "Lustre",
            "costTier": 1,
            "bonusLine": 5,
            "bonus": 70,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(49, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 49,
            "name": new GameText("Ultimate_Plat_Empire"),
            "resource": "Plat",
            "costTier": 8,
            "bonusLine": 0,
            "bonus": 5300,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(50, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 50,
            "name": new GameText("Grand_Void_Deposit"),
            "resource": "Void",
            "costTier": 3,
            "bonusLine": 6,
            "bonus": 70,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(51, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 51,
            "name": new GameText("True_Dementia_Capitalism"),
            "resource": "Dementia",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 95,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(52, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 52,
            "name": new GameText("Starting_Starfire_Investment"),
            "resource": "Starfire",
            "costTier": 0,
            "bonusLine": 2,
            "bonus": 25,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(53, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 53,
            "name": new GameText("Two_Fiddy_Lustre"),
            "resource": "Lustre",
            "costTier": 2,
            "bonusLine": 3,
            "bonus": 90,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(54, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 54,
            "name": new GameText("Equitable_Void_Stake"),
            "resource": "Void",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 8400,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(55, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 55,
            "name": new GameText("Mega_Dementia_Magnate"),
            "resource": "Dementia",
            "costTier": 7,
            "bonusLine": 1,
            "bonus": 105,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(56, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 56,
            "name": new GameText("Unstoppable_Plat_Billionaire"),
            "resource": "Plat",
            "costTier": 9,
            "bonusLine": 0,
            "bonus": 6700,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(57, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 57,
            "name": new GameText("Big_Void_Business"),
            "resource": "Void",
            "costTier": 5,
            "bonusLine": 7,
            "bonus": 3,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(58, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 58,
            "name": new GameText("Ultimate_Dementia_Empire"),
            "resource": "Dementia",
            "costTier": 8,
            "bonusLine": 0,
            "bonus": 11000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(59, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 59,
            "name": new GameText("Grand_Lustre_Deposit"),
            "resource": "Lustre",
            "costTier": 3,
            "bonusLine": 6,
            "bonus": 90,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(60, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 60,
            "name": new GameText("True_Void_Capitalism"),
            "resource": "Void",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 13000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(61, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 61,
            "name": new GameText("Small_Stash_of_Starfire"),
            "resource": "Starfire",
            "costTier": 1,
            "bonusLine": 4,
            "bonus": 35,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(62, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 62,
            "name": new GameText("Mega_Void_Magnate"),
            "resource": "Void",
            "costTier": 7,
            "bonusLine": 0,
            "bonus": 16000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(63, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 63,
            "name": new GameText("Equitable_Lustre_Stake"),
            "resource": "Lustre",
            "costTier": 4,
            "bonusLine": 3,
            "bonus": 120,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(64, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 64,
            "name": new GameText("Starting_Dreadlo_Investment"),
            "resource": "Dreadlo",
            "costTier": 0,
            "bonusLine": 1,
            "bonus": 125,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(65, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 65,
            "name": new GameText("Two_Fiddy_Starfire"),
            "resource": "Starfire",
            "costTier": 2,
            "bonusLine": 3,
            "bonus": 140,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(66, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 66,
            "name": new GameText("Unstoppable_Dementia_Billionaire"),
            "resource": "Dementia",
            "costTier": 9,
            "bonusLine": 1,
            "bonus": 115,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(67, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 67,
            "name": new GameText("Big_Lustre_Business"),
            "resource": "Lustre",
            "costTier": 5,
            "bonusLine": 6,
            "bonus": 110,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(68, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 68,
            "name": new GameText("Grand_Starfire_Deposit"),
            "resource": "Starfire",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 135,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(69, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 69,
            "name": new GameText("Small_Stash_of_Dreadlo"),
            "resource": "Dreadlo",
            "costTier": 1,
            "bonusLine": 0,
            "bonus": 20000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(70, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 70,
            "name": new GameText("True_Lustre_Capitalism"),
            "resource": "Lustre",
            "costTier": 6,
            "bonusLine": 4,
            "bonus": 40,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(71, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 71,
            "name": new GameText("Ultimate_Void_Empire"),
            "resource": "Void",
            "costTier": 8,
            "bonusLine": 0,
            "bonus": 25000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(72, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 72,
            "name": new GameText("Equitable_Starfire_Stake"),
            "resource": "Starfire",
            "costTier": 4,
            "bonusLine": 6,
            "bonus": 130,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(73, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 73,
            "name": new GameText("Two_Fiddy_Dreadlo"),
            "resource": "Dreadlo",
            "costTier": 2,
            "bonusLine": 4,
            "bonus": 45,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(74, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 74,
            "name": new GameText("Big_Starfire_Business"),
            "resource": "Starfire",
            "costTier": 5,
            "bonusLine": 6,
            "bonus": 155,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(75, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 75,
            "name": new GameText("Mega_Lustre_Magnate"),
            "resource": "Lustre",
            "costTier": 7,
            "bonusLine": 1,
            "bonus": 160,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(76, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 76,
            "name": new GameText("True_Starfire_Capitalism"),
            "resource": "Starfire",
            "costTier": 6,
            "bonusLine": 6,
            "bonus": 180,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(77, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 77,
            "name": new GameText("Unstoppable_Void_Billionaire"),
            "resource": "Void",
            "costTier": 9,
            "bonusLine": 1,
            "bonus": 150,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(78, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 78,
            "name": new GameText("Starting_Godshard_Investment"),
            "resource": "Godshard",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 32000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(79, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 79,
            "name": new GameText("Ultimate_Lustre_Empire"),
            "resource": "Lustre",
            "costTier": 8,
            "bonusLine": 3,
            "bonus": 170,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(80, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 80,
            "name": new GameText("Starting_Sparkie_Investment"),
            "resource": "Ore1",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 39000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(81, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 81,
            "name": new GameText("Grand_Dreadlo_Deposit"),
            "resource": "Dreadlo",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 175,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(82, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 82,
            "name": new GameText("Small_Stash_of_Godshard"),
            "resource": "Godshard",
            "costTier": 1,
            "bonusLine": 0,
            "bonus": 48000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(83, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 83,
            "name": new GameText("Two_Fiddy_Godshard"),
            "resource": "Godshard",
            "costTier": 2,
            "bonusLine": 4,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(84, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 84,
            "name": new GameText("Equitable_Dreadlo_Stake"),
            "resource": "Dreadlo",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 60000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(85, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 85,
            "name": new GameText("Unstoppable_Lustre_Billionaire"),
            "resource": "Lustre",
            "costTier": 9,
            "bonusLine": 3,
            "bonus": 210,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(86, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 86,
            "name": new GameText("Mega_Starfire_Magnate"),
            "resource": "Starfire",
            "costTier": 7,
            "bonusLine": 5,
            "bonus": 140,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(87, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 87,
            "name": new GameText("Grand_Godshard_Deposit"),
            "resource": "Godshard",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 190,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(88, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 88,
            "name": new GameText("Big_Dreadlo_Business"),
            "resource": "Dreadlo",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 73000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(89, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 89,
            "name": new GameText("Small_Stash_of_Sparkie"),
            "resource": "Ore1",
            "costTier": 1,
            "bonusLine": 7,
            "bonus": 4,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(90, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 90,
            "name": new GameText("True_Dreadlo_Capitalism"),
            "resource": "Dreadlo",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 90000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(91, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 91,
            "name": new GameText("Ultimate_Starfire_Empire"),
            "resource": "Starfire",
            "costTier": 8,
            "bonusLine": 2,
            "bonus": 30,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(92, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 92,
            "name": new GameText("Two_Fiddy_Sparkie"),
            "resource": "Ore1",
            "costTier": 2,
            "bonusLine": 1,
            "bonus": 205,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(93, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 93,
            "name": new GameText("Equitable_Godshard_Stake"),
            "resource": "Godshard",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 110000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(94, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 94,
            "name": new GameText("Unstoppable_Starfire_Billionaire"),
            "resource": "Starfire",
            "costTier": 9,
            "bonusLine": 2,
            "bonus": 40,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(95, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 95,
            "name": new GameText("Big_Godshard_Business"),
            "resource": "Godshard",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 140000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(96, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 96,
            "name": new GameText("Mega_Dreadlo_Magnate"),
            "resource": "Dreadlo",
            "costTier": 7,
            "bonusLine": 6,
            "bonus": 210,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(97, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 97,
            "name": new GameText("Grand_Sparkie_Deposit"),
            "resource": "Ore1",
            "costTier": 3,
            "bonusLine": 5,
            "bonus": 230,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(98, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 98,
            "name": new GameText("Starting_Flintil_Investment"),
            "resource": "Ore2",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 170000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(99, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 99,
            "name": new GameText("True_Godshard_Capitalism"),
            "resource": "Godshard",
            "costTier": 6,
            "bonusLine": 3,
            "bonus": 240,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(100, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 100,
            "name": new GameText("Ultimate_Dreadlo_Empire"),
            "resource": "Dreadlo",
            "costTier": 8,
            "bonusLine": 0,
            "bonus": 200000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(101, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 101,
            "name": new GameText("Mega_Godshard_Magnate"),
            "resource": "Godshard",
            "costTier": 7,
            "bonusLine": 6,
            "bonus": 240,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(102, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 102,
            "name": new GameText("Small_Stash_of_Flintil"),
            "resource": "Ore2",
            "costTier": 1,
            "bonusLine": 0,
            "bonus": 250000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(103, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 103,
            "name": new GameText("Equitable_Sparkie_Stake"),
            "resource": "Ore1",
            "costTier": 4,
            "bonusLine": 1,
            "bonus": 220,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(104, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 104,
            "name": new GameText("Unstoppable_Dreadlo_Billionaire"),
            "resource": "Dreadlo",
            "costTier": 9,
            "bonusLine": 0,
            "bonus": 310000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(105, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 105,
            "name": new GameText("Two_Fiddy_Flintil"),
            "resource": "Ore2",
            "costTier": 2,
            "bonusLine": 1,
            "bonus": 240,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(106, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 106,
            "name": new GameText("Starting_Lunarite_Investment"),
            "resource": "Ore3",
            "costTier": 0,
            "bonusLine": 7,
            "bonus": 5,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(107, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 107,
            "name": new GameText("Big_Sparkie_Business"),
            "resource": "Ore1",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 280,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(108, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 108,
            "name": new GameText("Grand_Flintil_Deposit"),
            "resource": "Ore2",
            "costTier": 3,
            "bonusLine": 4,
            "bonus": 55,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(109, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 109,
            "name": new GameText("Ultimate_Godshard_Empire"),
            "resource": "Godshard",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 255,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(110, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 110,
            "name": new GameText("Small_Stash_of_Lunarite"),
            "resource": "Ore3",
            "costTier": 1,
            "bonusLine": 6,
            "bonus": 275,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(111, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 111,
            "name": new GameText("True_Sparkie_Capitalism"),
            "resource": "Ore1",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 370000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(112, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 112,
            "name": new GameText("Equitable_Flintil_Stake"),
            "resource": "Ore2",
            "costTier": 4,
            "bonusLine": 3,
            "bonus": 320,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(113, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 113,
            "name": new GameText("Unstoppable_Godshard_Billionaire"),
            "resource": "Godshard",
            "costTier": 9,
            "bonusLine": 1,
            "bonus": 275,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(114, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 114,
            "name": new GameText("Starting_Celestium_Investment"),
            "resource": "Ore4",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 450000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(115, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 115,
            "name": new GameText("Mega_Sparkie_Magnate"),
            "resource": "Ore1",
            "costTier": 7,
            "bonusLine": 4,
            "bonus": 60,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(116, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 116,
            "name": new GameText("Two_Fiddy_Lunarite"),
            "resource": "Ore3",
            "costTier": 2,
            "bonusLine": 0,
            "bonus": 550000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(117, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 117,
            "name": new GameText("Small_Stash_of_Celestium"),
            "resource": "Ore4",
            "costTier": 1,
            "bonusLine": 2,
            "bonus": 45,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(118, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 118,
            "name": new GameText("Big_Flintil_Business"),
            "resource": "Ore2",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 670000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(119, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 119,
            "name": new GameText("Grand_Lunarite_Deposit"),
            "resource": "Ore3",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 295,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(120, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 120,
            "name": new GameText("Ultimate_Sparkie_Empire"),
            "resource": "Ore1",
            "costTier": 8,
            "bonusLine": 4,
            "bonus": 60,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(121, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 121,
            "name": new GameText("Equitable_Lunarite_Stake"),
            "resource": "Ore3",
            "costTier": 4,
            "bonusLine": 1,
            "bonus": 315,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(122, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 122,
            "name": new GameText("Unstoppable_Sparkie_Billionaire"),
            "resource": "Ore1",
            "costTier": 9,
            "bonusLine": 4,
            "bonus": 65,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(123, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 123,
            "name": new GameText("True_Flintil_Capitalism"),
            "resource": "Ore2",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 820000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(124, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 124,
            "name": new GameText("Two_Fiddy_Celestium"),
            "resource": "Ore4",
            "costTier": 2,
            "bonusLine": 1,
            "bonus": 335,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(125, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 125,
            "name": new GameText("Mega_Flintil_Magnate"),
            "resource": "Ore2",
            "costTier": 7,
            "bonusLine": 2,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(126, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 126,
            "name": new GameText("Grand_Celestium_Deposit"),
            "resource": "Ore4",
            "costTier": 3,
            "bonusLine": 7,
            "bonus": 6,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(127, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 127,
            "name": new GameText("Big_Lunarite_Business"),
            "resource": "Ore3",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 355,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(128, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 128,
            "name": new GameText("Ultimate_Flintil_Empire"),
            "resource": "Ore2",
            "costTier": 8,
            "bonusLine": 0,
            "bonus": 990000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(129, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 129,
            "name": new GameText("Starting_Faberge_Investment"),
            "resource": "Ore5",
            "costTier": 0,
            "bonusLine": 3,
            "bonus": 360,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(130, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 130,
            "name": new GameText("Unstoppable_Flintil_Billionaire"),
            "resource": "Ore2",
            "costTier": 9,
            "bonusLine": 1,
            "bonus": 375,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(131, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 131,
            "name": new GameText("True_Lunarite_Capitalism"),
            "resource": "Ore3",
            "costTier": 6,
            "bonusLine": 2,
            "bonus": 55,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(132, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 132,
            "name": new GameText("Small_Stash_of_Faberge"),
            "resource": "Ore5",
            "costTier": 1,
            "bonusLine": 6,
            "bonus": 305,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(133, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 133,
            "name": new GameText("Starting_Vampirium_Investment"),
            "resource": "Ore6",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 1200000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(134, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 134,
            "name": new GameText("Equitable_Celestium_Stake"),
            "resource": "Ore4",
            "costTier": 4,
            "bonusLine": 1,
            "bonus": 400,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(135, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 135,
            "name": new GameText("Two_Fiddy_Faberge"),
            "resource": "Ore5",
            "costTier": 2,
            "bonusLine": 0,
            "bonus": 1500000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(136, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 136,
            "name": new GameText("Mega_Lunarite_Magnate"),
            "resource": "Ore3",
            "costTier": 7,
            "bonusLine": 3,
            "bonus": 410,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(137, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 137,
            "name": new GameText("Grand_Faberge_Deposit"),
            "resource": "Ore5",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 1800000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(138, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 138,
            "name": new GameText("Big_Celestium_Business"),
            "resource": "Ore4",
            "costTier": 5,
            "bonusLine": 6,
            "bonus": 345,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(139, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 139,
            "name": new GameText("Ultimate_Lunarite_Empire"),
            "resource": "Ore3",
            "costTier": 8,
            "bonusLine": 0,
            "bonus": 2100000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(140, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 140,
            "name": new GameText("Small_Stash_of_Vampirium"),
            "resource": "Ore6",
            "costTier": 1,
            "bonusLine": 6,
            "bonus": 380,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(141, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 141,
            "name": new GameText("Equitable_Faberge_Stake"),
            "resource": "Ore5",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 2600000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(142, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 142,
            "name": new GameText("True_Celestium_Capitalism"),
            "resource": "Ore4",
            "costTier": 6,
            "bonusLine": 5,
            "bonus": 340,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(143, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 143,
            "name": new GameText("Two_Fiddy_Vampirium"),
            "resource": "Ore6",
            "costTier": 2,
            "bonusLine": 0,
            "bonus": 3100000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(144, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 144,
            "name": new GameText("Unstoppable_Lunarite_Billionaire"),
            "resource": "Ore3",
            "costTier": 9,
            "bonusLine": 1,
            "bonus": 420,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(145, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 145,
            "name": new GameText("Big_Faberge_Business"),
            "resource": "Ore5",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 450,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(146, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 146,
            "name": new GameText("Mega_Celestium_Magnate"),
            "resource": "Ore4",
            "costTier": 7,
            "bonusLine": 4,
            "bonus": 70,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(147, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 147,
            "name": new GameText("Grand_Vampirium_Deposit"),
            "resource": "Ore6",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 3800000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(148, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 148,
            "name": new GameText("Ultimate_Celestium_Empire"),
            "resource": "Ore4",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 445,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(149, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 149,
            "name": new GameText("Starting_Glausse_Investment"),
            "resource": "Ore7",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 4600000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(150, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 150,
            "name": new GameText("True_Faberge_Capitalism"),
            "resource": "Ore5",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 470,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(151, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 151,
            "name": new GameText("Equitable_Vampirium_Stake"),
            "resource": "Ore6",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 5500000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(152, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 152,
            "name": new GameText("Mega_Faberge_Magnate"),
            "resource": "Ore5",
            "costTier": 7,
            "bonusLine": 5,
            "bonus": 470,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(153, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 153,
            "name": new GameText("Big_Vampirium_Business"),
            "resource": "Ore6",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 495,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(154, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 154,
            "name": new GameText("Small_Stash_of_Glausse"),
            "resource": "Ore7",
            "costTier": 1,
            "bonusLine": 7,
            "bonus": 7,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(155, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 155,
            "name": new GameText("Unstoppable_Celestium_Billionaire"),
            "resource": "Ore4",
            "costTier": 9,
            "bonusLine": 0,
            "bonus": 6600000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(156, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 156,
            "name": new GameText("Two_Fiddy_Glausse"),
            "resource": "Ore7",
            "costTier": 2,
            "bonusLine": 4,
            "bonus": 75,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(157, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 157,
            "name": new GameText("Starting_Evermere_Investment"),
            "resource": "Ore8",
            "costTier": 0,
            "bonusLine": 1,
            "bonus": 520,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(158, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 158,
            "name": new GameText("Grand_Glausse_Deposit"),
            "resource": "Ore7",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 8000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(159, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 159,
            "name": new GameText("Small_Stash_of_Evermere"),
            "resource": "Ore8",
            "costTier": 1,
            "bonusLine": 6,
            "bonus": 420,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(160, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 160,
            "name": new GameText("Ultimate_Faberge_Empire"),
            "resource": "Ore5",
            "costTier": 8,
            "bonusLine": 2,
            "bonus": 65,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(161, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 161,
            "name": new GameText("True_Vampirium_Capitalism"),
            "resource": "Ore6",
            "costTier": 6,
            "bonusLine": 6,
            "bonus": 465,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(162, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 162,
            "name": new GameText("Unstoppable_Faberge_Billionaire"),
            "resource": "Ore5",
            "costTier": 9,
            "bonusLine": 3,
            "bonus": 500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(163, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 163,
            "name": new GameText("Equitable_Glausse_Stake"),
            "resource": "Ore7",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 9600000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(164, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 164,
            "name": new GameText("Mega_Vampirium_Magnate"),
            "resource": "Ore6",
            "costTier": 7,
            "bonusLine": 3,
            "bonus": 560,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(165, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 165,
            "name": new GameText("Big_Glausse_Business"),
            "resource": "Ore7",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 12000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(166, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 166,
            "name": new GameText("Starting_Molt_Investment"),
            "resource": "Ore9",
            "costTier": 0,
            "bonusLine": 6,
            "bonus": 510,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(167, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 167,
            "name": new GameText("Two_Fiddy_Evermere"),
            "resource": "Ore8",
            "costTier": 2,
            "bonusLine": 0,
            "bonus": 14000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(168, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 168,
            "name": new GameText("Ultimate_Vampirium_Empire"),
            "resource": "Ore6",
            "costTier": 8,
            "bonusLine": 3,
            "bonus": 610,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(169, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 169,
            "name": new GameText("Grand_Evermere_Deposit"),
            "resource": "Ore8",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 17000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(170, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 170,
            "name": new GameText("Small_Stash_of_Molt"),
            "resource": "Ore9",
            "costTier": 1,
            "bonusLine": 1,
            "bonus": 550,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(171, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 171,
            "name": new GameText("Equitable_Evermere_Stake"),
            "resource": "Ore8",
            "costTier": 4,
            "bonusLine": 6,
            "bonus": 555,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(172, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 172,
            "name": new GameText("True_Glausse_Capitalism"),
            "resource": "Ore7",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 20000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(173, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 173,
            "name": new GameText("Unstoppable_Vampirium_Billionaire"),
            "resource": "Ore6",
            "costTier": 9,
            "bonusLine": 2,
            "bonus": 70,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(174, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 174,
            "name": new GameText("Big_Evermere_Business"),
            "resource": "Ore8",
            "costTier": 5,
            "bonusLine": 5,
            "bonus": 620,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(175, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 175,
            "name": new GameText("Mega_Glausse_Magnate"),
            "resource": "Ore7",
            "costTier": 7,
            "bonusLine": 0,
            "bonus": 24000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(176, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 176,
            "name": new GameText("Two_Fiddy_Molt"),
            "resource": "Ore9",
            "costTier": 2,
            "bonusLine": 1,
            "bonus": 575,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(177, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 177,
            "name": new GameText("Ultimate_Glausse_Empire"),
            "resource": "Ore7",
            "costTier": 8,
            "bonusLine": 6,
            "bonus": 605,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(178, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 178,
            "name": new GameText("Starting_Bauble_Investment"),
            "resource": "Ore10",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 29000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(179, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 179,
            "name": new GameText("True_Evermere_Capitalism"),
            "resource": "Ore8",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 605,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(180, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 180,
            "name": new GameText("Grand_Molt_Deposit"),
            "resource": "Ore9",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 35000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(181, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 181,
            "name": new GameText("Small_Stash_of_Bauble"),
            "resource": "Ore10",
            "costTier": 1,
            "bonusLine": 1,
            "bonus": 635,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(182, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 182,
            "name": new GameText("Equitable_Molt_Stake"),
            "resource": "Ore9",
            "costTier": 4,
            "bonusLine": 4,
            "bonus": 80,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(183, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 183,
            "name": new GameText("Unstoppable_Glausse_Billionaire"),
            "resource": "Ore7",
            "costTier": 9,
            "bonusLine": 6,
            "bonus": 655,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(184, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 184,
            "name": new GameText("Mega_Evermere_Magnate"),
            "resource": "Ore8",
            "costTier": 7,
            "bonusLine": 0,
            "bonus": 42000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(185, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 185,
            "name": new GameText("Two_Fiddy_Bauble"),
            "resource": "Ore10",
            "costTier": 2,
            "bonusLine": 4,
            "bonus": 85,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(186, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 186,
            "name": new GameText("Big_Molt_Business"),
            "resource": "Ore9",
            "costTier": 5,
            "bonusLine": 7,
            "bonus": 8,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(187, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 187,
            "name": new GameText("Ultimate_Evermere_Empire"),
            "resource": "Ore8",
            "costTier": 8,
            "bonusLine": 3,
            "bonus": 670,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(188, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 188,
            "name": new GameText("Starting_Gemerald_Investment"),
            "resource": "Ore11",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 50000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(189, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 189,
            "name": new GameText("Unstoppable_Evermere_Billionaire"),
            "resource": "Ore8",
            "costTier": 9,
            "bonusLine": 2,
            "bonus": 75,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(190, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 190,
            "name": new GameText("Small_Stash_of_Gemerald"),
            "resource": "Ore11",
            "costTier": 1,
            "bonusLine": 1,
            "bonus": 665,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(191, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 191,
            "name": new GameText("Grand_Bauble_Deposit"),
            "resource": "Ore10",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 60000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(192, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 192,
            "name": new GameText("True_Molt_Capitalism"),
            "resource": "Ore9",
            "costTier": 6,
            "bonusLine": 4,
            "bonus": 85,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(193, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 193,
            "name": new GameText("Starting_Topazium_Investment"),
            "resource": "Ore12",
            "costTier": 0,
            "bonusLine": 0,
            "bonus": 71000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(194, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 194,
            "name": new GameText("Two_Fiddy_Gemerald"),
            "resource": "Ore11",
            "costTier": 2,
            "bonusLine": 1,
            "bonus": 695,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(195, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 195,
            "name": new GameText("Small_Stash_of_Topazium"),
            "resource": "Ore12",
            "costTier": 1,
            "bonusLine": 3,
            "bonus": 730,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(196, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 196,
            "name": new GameText("Equitable_Bauble_Stake"),
            "resource": "Ore10",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 85000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(197, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 197,
            "name": new GameText("Starting_Quartz_Investment"),
            "resource": "Ore13",
            "costTier": 0,
            "bonusLine": 6,
            "bonus": 705,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(198, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 198,
            "name": new GameText("Mega_Molt_Magnate"),
            "resource": "Ore9",
            "costTier": 7,
            "bonusLine": 0,
            "bonus": 100000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(199, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 199,
            "name": new GameText("Starting_Behemoure_Investment"),
            "resource": "Ore14",
            "costTier": 0,
            "bonusLine": 1,
            "bonus": 725,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(200, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 200,
            "name": new GameText("Big_Bauble_Business"),
            "resource": "Ore10",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 85,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(201, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 201,
            "name": new GameText("Small_Stash_of_Behemoure"),
            "resource": "Ore14",
            "costTier": 1,
            "bonusLine": 1,
            "bonus": 755,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(202, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 202,
            "name": new GameText("Small_Stash_of_Quartz"),
            "resource": "Ore13",
            "costTier": 1,
            "bonusLine": 0,
            "bonus": 120000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(203, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 203,
            "name": new GameText("Two_Fiddy_Topazium"),
            "resource": "Ore12",
            "costTier": 2,
            "bonusLine": 1,
            "bonus": 790,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(204, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 204,
            "name": new GameText("Grand_Gemerald_Deposit"),
            "resource": "Ore11",
            "costTier": 3,
            "bonusLine": 7,
            "bonus": 9,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(205, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 205,
            "name": new GameText("True_Bauble_Capitalism"),
            "resource": "Ore10",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 150000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(206, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 206,
            "name": new GameText("Two_Fiddy_Quartz"),
            "resource": "Ore13",
            "costTier": 2,
            "bonusLine": 5,
            "bonus": 800,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(207, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 207,
            "name": new GameText("Ultimate_Molt_Empire"),
            "resource": "Ore9",
            "costTier": 8,
            "bonusLine": 4,
            "bonus": 90,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(208, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 208,
            "name": new GameText("Equitable_Gemerald_Stake"),
            "resource": "Ore11",
            "costTier": 4,
            "bonusLine": 3,
            "bonus": 790,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(209, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 209,
            "name": new GameText("Mega_Bauble_Magnate"),
            "resource": "Ore10",
            "costTier": 7,
            "bonusLine": 0,
            "bonus": 170000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(210, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 210,
            "name": new GameText("Big_Gemerald_Business"),
            "resource": "Ore11",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 860,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(211, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 211,
            "name": new GameText("Grand_Topazium_Deposit"),
            "resource": "Ore12",
            "costTier": 3,
            "bonusLine": 6,
            "bonus": 760,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(212, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 212,
            "name": new GameText("Grand_Quartz_Deposit"),
            "resource": "Ore13",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 210000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(213, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 213,
            "name": new GameText("Two_Fiddy_Behemoure"),
            "resource": "Ore14",
            "costTier": 2,
            "bonusLine": 1,
            "bonus": 825,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(214, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 214,
            "name": new GameText("Equitable_Topazium_Stake"),
            "resource": "Ore12",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 250000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(215, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 215,
            "name": new GameText("Unstoppable_Molt_Billionaire"),
            "resource": "Ore9",
            "costTier": 9,
            "bonusLine": 6,
            "bonus": 820,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(216, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 216,
            "name": new GameText("Grand_Behemoure_Deposit"),
            "resource": "Ore14",
            "costTier": 3,
            "bonusLine": 5,
            "bonus": 1000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(217, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 217,
            "name": new GameText("True_Gemerald_Capitalism"),
            "resource": "Ore11",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 300000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(218, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 218,
            "name": new GameText("Ultimate_Bauble_Empire"),
            "resource": "Ore10",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 855,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(219, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 219,
            "name": new GameText("Equitable_Quartz_Stake"),
            "resource": "Ore13",
            "costTier": 4,
            "bonusLine": 2,
            "bonus": 90,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(220, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 220,
            "name": new GameText("Unstoppable_Bauble_Billionaire"),
            "resource": "Ore10",
            "costTier": 9,
            "bonusLine": 0,
            "bonus": 350000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(221, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 221,
            "name": new GameText("Big_Quartz_Business"),
            "resource": "Ore13",
            "costTier": 5,
            "bonusLine": 4,
            "bonus": 95,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(222, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 222,
            "name": new GameText("Big_Topazium_Business"),
            "resource": "Ore12",
            "costTier": 5,
            "bonusLine": 6,
            "bonus": 875,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(223, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 223,
            "name": new GameText("Equitable_Behemoure_Stake"),
            "resource": "Ore14",
            "costTier": 4,
            "bonusLine": 0,
            "bonus": 420000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(224, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 224,
            "name": new GameText("Mega_Gemerald_Magnate"),
            "resource": "Ore11",
            "costTier": 7,
            "bonusLine": 2,
            "bonus": 100,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(225, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 225,
            "name": new GameText("Big_Behemoure_Business"),
            "resource": "Ore14",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 500000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(226, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 226,
            "name": new GameText("True_Topazium_Capitalism"),
            "resource": "Ore12",
            "costTier": 6,
            "bonusLine": 6,
            "bonus": 935,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(227, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 227,
            "name": new GameText("True_Quartz_Capitalism"),
            "resource": "Ore13",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 890,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(228, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 228,
            "name": new GameText("True_Behemoure_Capitalism"),
            "resource": "Ore14",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 590000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(229, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 229,
            "name": new GameText("Mega_Topazium_Magnate"),
            "resource": "Ore12",
            "costTier": 7,
            "bonusLine": 3,
            "bonus": 930,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(230, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 230,
            "name": new GameText("Ultimate_Gemerald_Empire"),
            "resource": "Ore11",
            "costTier": 8,
            "bonusLine": 0,
            "bonus": 710000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(231, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 231,
            "name": new GameText("Mega_Quartz_Magnate"),
            "resource": "Ore13",
            "costTier": 7,
            "bonusLine": 4,
            "bonus": 100,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(232, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 232,
            "name": new GameText("Unstoppable_Gemerald_Billionaire"),
            "resource": "Ore11",
            "costTier": 9,
            "bonusLine": 1,
            "bonus": 925,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(233, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 233,
            "name": new GameText("Mega_Behemoure_Magnate"),
            "resource": "Ore14",
            "costTier": 7,
            "bonusLine": 0,
            "bonus": 840000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(234, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 234,
            "name": new GameText("Ultimate_Topazium_Empire"),
            "resource": "Ore12",
            "costTier": 8,
            "bonusLine": 6,
            "bonus": 1000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(235, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 235,
            "name": new GameText("Ultimate_Quartz_Empire"),
            "resource": "Ore13",
            "costTier": 8,
            "bonusLine": 3,
            "bonus": 1000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(236, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 236,
            "name": new GameText("Ultimate_Behemoure_Empire"),
            "resource": "Ore14",
            "costTier": 8,
            "bonusLine": 0,
            "bonus": 1000000000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(237, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 237,
            "name": new GameText("Unstoppable_Topazium_Billionaire"),
            "resource": "Ore12",
            "costTier": 9,
            "bonusLine": 1,
            "bonus": 965,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(238, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 238,
            "name": new GameText("Unstoppable_Quartz_Billionaire"),
            "resource": "Ore13",
            "costTier": 9,
            "bonusLine": 7,
            "bonus": 10,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(239, <ResourceFundInvestmentModel>{
            "fund": 0,
            "index": 239,
            "name": new GameText("Unstoppable_Behemoure_Billionaire"),
            "resource": "Ore14",
            "costTier": 9,
            "bonusLine": 1,
            "bonus": 1000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(240, <ResourceFundInvestmentModel>{
            "fund": 1,
            "index": 0,
            "name": new GameText("First_Tree"),
            "resource": "OakTree",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 30,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(241, <ResourceFundInvestmentModel>{
            "fund": 1,
            "index": 1,
            "name": new GameText("More_Tree"),
            "resource": "Tree8",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 10,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(242, <ResourceFundInvestmentModel>{
            "fund": 1,
            "index": 2,
            "name": new GameText("More_Ore"),
            "resource": "Tree9",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 45,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(243, <ResourceFundInvestmentModel>{
            "fund": 1,
            "index": 3,
            "name": new GameText("More_Ore"),
            "resource": "OakTree",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 25,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(244, <ResourceFundInvestmentModel>{
            "fund": 1,
            "index": 4,
            "name": new GameText("More_Ore"),
            "resource": "OakTree",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(245, <ResourceFundInvestmentModel>{
            "fund": 1,
            "index": 5,
            "name": new GameText("More_Ore"),
            "resource": "OakTree",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 15,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(246, <ResourceFundInvestmentModel>{
            "fund": 1,
            "index": 6,
            "name": new GameText("More_Ore"),
            "resource": "OakTree",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 15,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(247, <ResourceFundInvestmentModel>{
            "fund": 1,
            "index": 7,
            "name": new GameText("More_Ore"),
            "resource": "OakTree",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 40,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(248, <ResourceFundInvestmentModel>{
            "fund": 1,
            "index": 8,
            "name": new GameText("More_Ore"),
            "resource": "OakTree",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 5,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(249, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 0,
            "name": new GameText("First_Fish"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 20,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(250, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 1,
            "name": new GameText("More_Fish"),
            "resource": "Fish2",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 45,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(251, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 2,
            "name": new GameText("More_Ore"),
            "resource": "Fish3",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 35,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(252, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 3,
            "name": new GameText("More_Ore"),
            "resource": "Fish4",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 10,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(253, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 4,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(254, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 5,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 25,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(255, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 6,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 5,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(256, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 7,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 30,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(257, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 8,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 30,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(258, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 9,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 15,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(259, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 10,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 40,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(260, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 11,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 20,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(261, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 12,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(262, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 13,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 5,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(263, <ResourceFundInvestmentModel>{
            "fund": 2,
            "index": 14,
            "name": new GameText("More_Ore"),
            "resource": "Fish1",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 35,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(264, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 0,
            "name": new GameText("First_Bug"),
            "resource": "Bug1",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(265, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 1,
            "name": new GameText("More_Bug"),
            "resource": "Bug2",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 15,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(266, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 2,
            "name": new GameText("More_Ore"),
            "resource": "Bug3",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 25,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(267, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 3,
            "name": new GameText("More_Ore"),
            "resource": "Bug1",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 40,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(268, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 4,
            "name": new GameText("More_Ore"),
            "resource": "Bug1",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 10,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(269, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 5,
            "name": new GameText("More_Ore"),
            "resource": "Bug1",
            "costTier": 5,
            "bonusLine": 2,
            "bonus": 35,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(270, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 6,
            "name": new GameText("More_Ore"),
            "resource": "Bug1",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 35,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(271, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 7,
            "name": new GameText("More_Ore"),
            "resource": "Bug1",
            "costTier": 5,
            "bonusLine": 0,
            "bonus": 5,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(272, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 8,
            "name": new GameText("More_Ore"),
            "resource": "Bug1",
            "costTier": 5,
            "bonusLine": 1,
            "bonus": 45,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(273, <ResourceFundInvestmentModel>{
            "fund": 3,
            "index": 9,
            "name": new GameText("More_Ore"),
            "resource": "Bug1",
            "costTier": 5,
            "bonusLine": 3,
            "bonus": 20,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(274, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 0,
            "name": new GameText("Small_Copper_Class_Grant"),
            "resource": "Copper",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 10,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(275, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 1,
            "name": new GameText("Medium_Copper_Class_Trust"),
            "resource": "Copper",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 25,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(276, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 2,
            "name": new GameText("Large_Copper_Class_Endowment"),
            "resource": "Copper",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 25,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(277, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 3,
            "name": new GameText("Small_Iron_Class_Grant"),
            "resource": "Iron",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(278, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 4,
            "name": new GameText("Medium_Iron_Class_Trust"),
            "resource": "Iron",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 100,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(279, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 5,
            "name": new GameText("Large_Iron_Class_Endowment"),
            "resource": "Iron",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 30,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(280, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 6,
            "name": new GameText("Small_Gold_Class_Grant"),
            "resource": "Gold",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 200,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(281, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 7,
            "name": new GameText("Medium_Gold_Class_Trust"),
            "resource": "Gold",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 350,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(282, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 8,
            "name": new GameText("Large_Gold_Class_Endowment"),
            "resource": "Gold",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 40,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(283, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 9,
            "name": new GameText("Small_Platinum_Class_Grant"),
            "resource": "Plat",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 600,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(284, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 10,
            "name": new GameText("Medium_Platinum_Class_Trust"),
            "resource": "Plat",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 1000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(285, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 11,
            "name": new GameText("Large_Platinum_Class_Endowment"),
            "resource": "Plat",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 50,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(286, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 12,
            "name": new GameText("Small_Dementia_Class_Grant"),
            "resource": "Dementia",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 1500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(287, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 13,
            "name": new GameText("Medium_Dementia_Class_Trust"),
            "resource": "Dementia",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 2000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(288, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 14,
            "name": new GameText("Large_Dementia_Class_Endowment"),
            "resource": "Dementia",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 75,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(289, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 15,
            "name": new GameText("Small_Void_Class_Grant"),
            "resource": "Void",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 3000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(290, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 16,
            "name": new GameText("Medium_Void_Class_Trust"),
            "resource": "Void",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 4000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(291, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 17,
            "name": new GameText("Large_Void_Class_Endowment"),
            "resource": "Void",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 100,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(292, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 18,
            "name": new GameText("Small_Lustre_Class_Grant"),
            "resource": "Lustre",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 5000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(293, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 19,
            "name": new GameText("Medium_Lustre_Class_Trust"),
            "resource": "Lustre",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 7500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(294, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 20,
            "name": new GameText("Large_Lustre_Class_Endowment"),
            "resource": "Lustre",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 150,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(295, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 21,
            "name": new GameText("Small_Starfire_Class_Grant"),
            "resource": "Starfire",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 10000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(296, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 22,
            "name": new GameText("Medium_Starfire_Class_Trust"),
            "resource": "Starfire",
            "costTier": 6,
            "bonusLine": 0,
            "bonus": 15000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(297, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 23,
            "name": new GameText("Large_Starfire_Class_Endowment"),
            "resource": "Starfire",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 200,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(298, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 24,
            "name": new GameText("Small_Dreadlo_Class_Grant"),
            "resource": "Dreadlo",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 20000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(299, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 25,
            "name": new GameText("Medium_Dreadlo_Class_Trust"),
            "resource": "Dreadlo",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 300,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(300, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 26,
            "name": new GameText("Large_Dreadlo_Class_Endowment"),
            "resource": "Dreadlo",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 400,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(301, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 27,
            "name": new GameText("Small_Godshard_Class_Grant"),
            "resource": "Godshard",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 25000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(302, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 28,
            "name": new GameText("Medium_Godshard_Class_Trust"),
            "resource": "Godshard",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(303, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 29,
            "name": new GameText("Large_Godshard_Class_Endowment"),
            "resource": "Godshard",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 600,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(304, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 30,
            "name": new GameText("Small_Sparkie_Class_Grant"),
            "resource": "Ore1",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 32500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(305, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 31,
            "name": new GameText("Medium_Sparkie_Class_Trust"),
            "resource": "Ore1",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 730,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(306, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 32,
            "name": new GameText("Large_Sparkie_Class_Endowment"),
            "resource": "Ore1",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 900,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(307, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 33,
            "name": new GameText("Small_Flintil_Class_Grant"),
            "resource": "Ore2",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 42500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(308, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 34,
            "name": new GameText("Medium_Flintil_Class_Trust"),
            "resource": "Ore2",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 1100,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(309, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 35,
            "name": new GameText("Large_Flintil_Class_Endowment"),
            "resource": "Ore2",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 1300,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(310, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 36,
            "name": new GameText("Small_Lunarite_Class_Grant"),
            "resource": "Ore3",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 55000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(311, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 37,
            "name": new GameText("Medium_Lunarite_Class_Trust"),
            "resource": "Ore3",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 1500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(312, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 38,
            "name": new GameText("Large_Lunarite_Class_Endowment"),
            "resource": "Ore3",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 1750,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(313, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 39,
            "name": new GameText("Small_Celestium_Class_Grant"),
            "resource": "Ore4",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 70000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(314, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 40,
            "name": new GameText("Medium_Celestium_Class_Trust"),
            "resource": "Ore4",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 2000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(315, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 41,
            "name": new GameText("Large_Celestium_Class_Endowment"),
            "resource": "Ore4",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 2500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(316, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 42,
            "name": new GameText("Small_Faberge_Class_Grant"),
            "resource": "Ore5",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 87500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(317, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 43,
            "name": new GameText("Medium_Faberge_Class_Trust"),
            "resource": "Ore5",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 3000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(318, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 44,
            "name": new GameText("Large_Faberge_Class_Endowment"),
            "resource": "Ore5",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 3500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(319, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 45,
            "name": new GameText("Small_Vampirium_Class_Grant"),
            "resource": "Ore6",
            "costTier": 3,
            "bonusLine": 0,
            "bonus": 115000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(320, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 46,
            "name": new GameText("Medium_Vampirium_Class_Trust"),
            "resource": "Ore6",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 4250,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(321, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 47,
            "name": new GameText("Large_Vampirium_Class_Endowment"),
            "resource": "Ore6",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 5000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(322, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 48,
            "name": new GameText("Small_Glausse_Class_Grant"),
            "resource": "Ore7",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 6000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(323, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 49,
            "name": new GameText("Medium_Glausse_Class_Trust"),
            "resource": "Ore7",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 7500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(324, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 50,
            "name": new GameText("Large_Glausse_Class_Endowment"),
            "resource": "Ore7",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 9000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(325, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 51,
            "name": new GameText("Small_Evermere_Class_Grant"),
            "resource": "Ore8",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 11000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(326, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 52,
            "name": new GameText("Medium_Evermere_Class_Trust"),
            "resource": "Ore8",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 13000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(327, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 53,
            "name": new GameText("Large_Evermere_Class_Endowment"),
            "resource": "Ore8",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 16000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(328, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 54,
            "name": new GameText("Small_Molt_Class_Grant"),
            "resource": "Ore9",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 20000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(329, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 55,
            "name": new GameText("Medium_Molt_Class_Trust"),
            "resource": "Ore9",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 25000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(330, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 56,
            "name": new GameText("Large_Molt_Class_Endowment"),
            "resource": "Ore9",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 30000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(331, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 57,
            "name": new GameText("Small_Bauble_Class_Grant"),
            "resource": "Ore10",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 37500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(332, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 58,
            "name": new GameText("Medium_Bauble_Class_Trust"),
            "resource": "Ore10",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 45000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(333, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 59,
            "name": new GameText("Large_Bauble_Class_Endowment"),
            "resource": "Ore10",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 55000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(334, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 60,
            "name": new GameText("Small_Gemerald_Class_Grant"),
            "resource": "Ore11",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 67500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(335, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 61,
            "name": new GameText("Medium_Gemerald_Class_Trust"),
            "resource": "Ore11",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 82500,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(336, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 62,
            "name": new GameText("Large_Gemerald_Class_Endowment"),
            "resource": "Ore11",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 100000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(337, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 63,
            "name": new GameText("Small_Topazium_Class_Grant"),
            "resource": "Ore12",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 125000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(338, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 64,
            "name": new GameText("Medium_Topazium_Class_Trust"),
            "resource": "Ore12",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 150000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(339, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 65,
            "name": new GameText("Large_Topazium_Class_Endowment"),
            "resource": "Ore12",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 180000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(340, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 66,
            "name": new GameText("Small_Quartz_Class_Grant"),
            "resource": "Ore13",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 210000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(341, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 67,
            "name": new GameText("Medium_Quartz_Class_Trust"),
            "resource": "Ore13",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 250000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(342, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 68,
            "name": new GameText("Large_Quartz_Class_Endowment"),
            "resource": "Ore13",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 300000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(343, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 69,
            "name": new GameText("Small_Behemoure_Class_Grant"),
            "resource": "Ore14",
            "costTier": 3,
            "bonusLine": 1,
            "bonus": 350000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(344, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 70,
            "name": new GameText("Medium_Behemoure_Class_Trust"),
            "resource": "Ore14",
            "costTier": 6,
            "bonusLine": 1,
            "bonus": 405000,
            "unreadColumn5": new GameText("_")
        }),
        new ResourceFundInvestmentBase(345, <ResourceFundInvestmentModel>{
            "fund": 4,
            "index": 71,
            "name": new GameText("Large_Behemoure_Class_Endowment"),
            "resource": "Ore14",
            "costTier": 8,
            "bonusLine": 1,
            "bonus": 475000,
            "unreadColumn5": new GameText("_")
        })    
]
}

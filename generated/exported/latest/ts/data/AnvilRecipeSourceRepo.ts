import { RecipeSourceKindEnum } from '../enum/recipeSourceKindEnum';
import { AnvilRecipeSourcesModel } from '../model/anvilRecipeSourcesModel';
import { RecipeSourceModel } from '../model/recipeSourceModel';

export class AnvilRecipeSourcesBase { constructor(public index: number, public data: AnvilRecipeSourcesModel) { } }



export const initAnvilRecipeSourceRepo = () => {
    return [    
        new AnvilRecipeSourcesBase(0, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 0,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(1, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 1,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(2, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 2,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(3, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 3,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(4, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 4,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(5, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 5,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(6, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 6,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Crafting,
                    "reference": "EquipmentShirts1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(7, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 7,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Crafting,
                    "reference": "EquipmentPants1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(8, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 8,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(9, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 9,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Crafting,
                    "reference": "EquipmentTools2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(10, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 10,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(11, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 11,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Crafting,
                    "reference": "EquipmentToolsHatchet3",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(12, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 12,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(13, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 13,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Crafting,
                    "reference": "EquipmentHats15",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(14, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 14,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(15, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 15,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Crafting,
                    "reference": "MaxCapBag8",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(16, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 16,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(17, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 17,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Crafting,
                    "reference": "EquipmentHats17",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(18, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 18,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Crafting,
                    "reference": "EquipmentShirts11",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(19, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 19,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Crafting,
                    "reference": "EquipmentPants2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(20, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 20,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 0,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(21, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 21,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(22, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 22,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(23, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 23,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Item,
                    "reference": "Quest25",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.013333333333333334
                }
            ]
        }),
        new AnvilRecipeSourcesBase(24, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 24,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 0,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(25, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 25,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(26, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 26,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(27, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 27,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Table,
                    "reference": "DropTable1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.008
                }
            ]
        }),
        new AnvilRecipeSourcesBase(28, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 28,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(29, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 29,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(30, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 30,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(31, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 31,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(32, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 32,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(33, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 33,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(34, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 34,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(35, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 35,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(36, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 36,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Scripticus",
                    "quest": "Scripticus7",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(37, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 37,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 11,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(38, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 38,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "ChestB1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(39, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 39,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Table,
                    "reference": "DropTable3",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 5e-05
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 11,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(40, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 40,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Hamish",
                    "quest": "Hamish2",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(41, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 41,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(42, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 42,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(43, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 43,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "slimeG",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 3e-05
                }
            ]
        }),
        new AnvilRecipeSourcesBase(44, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 44,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "goblinG",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 3e-05
                },
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Funguy",
                    "quest": "Funguy2",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(45, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 45,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 9,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(46, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 46,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 12,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(47, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 47,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "slimeG",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2e-05
                }
            ]
        }),
        new AnvilRecipeSourcesBase(48, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 48,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "plank",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 3e-05
                }
            ]
        }),
        new AnvilRecipeSourcesBase(49, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 49,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 10,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(50, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 50,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Picnic_Stowaway",
                    "quest": "Picnic_Stowaway5",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(51, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 51,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Rocklyte",
                    "quest": "Rocklyte1",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(52, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 52,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 8,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(53, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 53,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 13,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(54, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 54,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 13,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(55, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 55,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 14,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(56, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 56,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Scripticus",
                    "quest": "Scripticus12",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(57, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 57,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Scripticus",
                    "quest": "Scripticus12",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(58, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 58,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Scripticus",
                    "quest": "Scripticus12",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(59, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 59,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Achievement,
                    "reference": "Based_Roots",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(60, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 60,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Scripticus",
                    "quest": "Scripticus12",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(61, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 61,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Scripticus",
                    "quest": "Scripticus12",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(62, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 62,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Scripticus",
                    "quest": "Scripticus12",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(63, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 63,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "babayaga",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(64, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 64,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(65, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 65,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(66, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 66,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(67, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 67,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(68, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 68,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "branch",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.0002
                }
            ]
        }),
        new AnvilRecipeSourcesBase(69, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 69,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "poopSmall",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.0001
                }
            ]
        }),
        new AnvilRecipeSourcesBase(70, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 70,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "snakeG",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.0005
                }
            ]
        }),
        new AnvilRecipeSourcesBase(71, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 71,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(72, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 72,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(73, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 73,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(74, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 74,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(75, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 75,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(76, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 76,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 6,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(77, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 77,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 6,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(78, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 78,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 7,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(79, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 79,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 0,
                    "order": 7,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(80, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 80,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Map,
                    "reference": "ySnowaTown",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(81, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 81,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Map,
                    "reference": "ySnowaTown",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(82, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 82,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Map,
                    "reference": "ySnowaTown",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(83, <AnvilRecipeSourcesModel>{
            "tab": 0,
            "recipe": 83,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Map,
                    "reference": "ySnowaTown",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(84, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 0,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(85, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 1,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(86, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 2,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(87, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 3,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(88, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 4,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 8,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(89, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 5,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 0,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(90, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 6,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(91, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 7,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(92, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 8,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(93, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 9,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(94, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 10,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(95, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 11,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(96, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 12,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 6,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(97, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 13,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 6,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(98, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 14,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 7,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(99, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 15,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 7,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(100, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 16,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "mimicA",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 5e-06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(101, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 17,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "coconut",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2e-06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(102, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 18,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(103, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 19,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(104, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 20,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(105, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 21,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(106, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 22,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(107, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 23,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(108, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 24,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "poopBig",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(109, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 25,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 9,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(110, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 26,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 10,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(111, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 27,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 11,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(112, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 28,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 20,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(113, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 29,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 20,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(114, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 30,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 21,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(115, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 31,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 21,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(116, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 32,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 22,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(117, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 33,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 22,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(118, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 34,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 23,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(119, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 35,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 23,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(120, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 36,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 25,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(121, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 37,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 25,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(122, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 38,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "sandcastle",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.0008
                }
            ]
        }),
        new AnvilRecipeSourcesBase(123, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 39,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(124, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 40,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(125, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 41,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "crabcake",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2.5e-05
                }
            ]
        }),
        new AnvilRecipeSourcesBase(126, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 42,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(127, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 43,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(128, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 44,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Achievement,
                    "reference": "Nuget_Nightmare",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(129, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 45,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 13,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(130, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 46,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 14,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(131, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 47,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 15,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(132, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 48,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "Gold",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.005
                }
            ]
        }),
        new AnvilRecipeSourcesBase(133, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 49,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 13,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(134, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 50,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 14,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(135, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 51,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 15,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(136, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 52,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 16,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(137, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 53,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 17,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(138, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 54,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 18,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(139, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 55,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 19,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(140, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 56,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 24,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(141, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 57,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 24,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(142, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 58,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "sandgiant",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 1.7e-05
                }
            ]
        }),
        new AnvilRecipeSourcesBase(143, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 59,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 12,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(144, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 60,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(145, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 61,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(146, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 62,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(147, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 63,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(148, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 64,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 1,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(149, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 65,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "babaMummy",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(150, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 66,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "babaHour",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(151, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 67,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "Bug2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.005
                }
            ]
        }),
        new AnvilRecipeSourcesBase(152, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 68,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Map,
                    "reference": "ySnowaTown",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(153, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 69,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Map,
                    "reference": "ySnowaTown",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(154, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 70,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Map,
                    "reference": "ySnowaTown",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(155, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 71,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Map,
                    "reference": "ySnowaTown",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(156, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 72,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Cowbo_Jones",
                    "quest": "Cowbo_Jones15",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(157, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 73,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Cowbo_Jones",
                    "quest": "Cowbo_Jones15",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(158, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 74,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Cowbo_Jones",
                    "quest": "Cowbo_Jones15",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(159, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 75,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "babaHour",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.06
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "Boss2A",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.04
                }
            ]
        }),
        new AnvilRecipeSourcesBase(160, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 76,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Cowbo_Jones",
                    "quest": "Cowbo_Jones15",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(161, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 77,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Cowbo_Jones",
                    "quest": "Cowbo_Jones15",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(162, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 78,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Cowbo_Jones",
                    "quest": "Cowbo_Jones15",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(163, <AnvilRecipeSourcesModel>{
            "tab": 1,
            "recipe": 79,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "steak",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.0001
                }
            ]
        }),
        new AnvilRecipeSourcesBase(164, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 0,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(165, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 1,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(166, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 2,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(167, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 3,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(168, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 4,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 12,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(169, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 5,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 0,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(170, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 6,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(171, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 7,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(172, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 8,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(173, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 9,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(174, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 10,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(175, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 11,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(176, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 12,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 6,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(177, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 13,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 6,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(178, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 14,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 7,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(179, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 15,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 7,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(180, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 16,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 8,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(181, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 17,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 8,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(182, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 18,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 9,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(183, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 19,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 9,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(184, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 20,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "mini3a",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(185, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 21,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "mini4a",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.02
                }
            ]
        }),
        new AnvilRecipeSourcesBase(186, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 22,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(187, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 23,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(188, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 24,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(189, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 25,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(190, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 26,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(191, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 27,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(192, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 28,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 12,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(193, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 29,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 13,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(194, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 30,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 14,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(195, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 31,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 15,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(196, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 32,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 20,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(197, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 33,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 20,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(198, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 34,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 21,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(199, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 35,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 21,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(200, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 36,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 22,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(201, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 37,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 22,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(202, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 38,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 23,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(203, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 39,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 23,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(204, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 40,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 10,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(205, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 41,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 10,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(206, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 42,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 11,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(207, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 43,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 11,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(208, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 44,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 25,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(209, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 45,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 25,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(210, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 46,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Equinox,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": 17,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(211, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 47,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(212, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 48,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 16,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(213, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 49,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 17,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(214, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 50,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 18,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(215, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 51,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 19,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(216, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 52,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 16,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(217, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 53,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 17,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(218, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 54,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 18,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(219, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 55,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 19,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(220, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 56,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(221, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 57,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(222, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 58,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 24,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(223, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 59,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Achievement,
                    "reference": "The_Goose_is_Loose",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(224, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 60,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Hoggindaz",
                    "quest": "Hoggindaz10",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(225, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 61,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Hoggindaz",
                    "quest": "Hoggindaz10",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(226, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 62,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Hoggindaz",
                    "quest": "Hoggindaz10",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(227, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 63,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Table,
                    "reference": "DropTable15",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.002
                }
            ]
        }),
        new AnvilRecipeSourcesBase(228, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 64,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Hoggindaz",
                    "quest": "Hoggindaz10",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(229, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 65,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Hoggindaz",
                    "quest": "Hoggindaz10",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(230, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 66,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Quest,
                    "reference": "Hoggindaz",
                    "quest": "Hoggindaz10",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(231, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 67,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(232, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 68,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(233, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 69,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(234, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 70,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(235, <AnvilRecipeSourcesModel>{
            "tab": 2,
            "recipe": 71,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(236, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 0,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(237, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 1,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(238, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 2,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(239, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 3,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(240, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 4,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 0,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(241, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 5,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(242, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 6,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(243, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 7,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(244, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 8,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(245, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 9,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(246, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 10,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(247, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 11,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(248, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 12,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 6,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(249, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 13,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 6,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(250, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 14,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 7,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(251, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 15,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 7,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(252, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 16,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 8,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(253, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 17,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 8,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(254, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 18,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 9,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(255, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 19,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 9,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(256, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 20,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 12,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(257, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 21,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 13,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(258, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 22,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 14,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(259, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 23,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 15,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(260, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 24,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 28,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(261, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 25,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 29,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(262, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 26,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(263, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 27,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(264, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 28,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 16,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(265, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 29,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 17,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(266, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 30,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 18,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(267, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 31,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 19,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(268, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 32,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 20,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(269, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 33,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 21,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(270, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 34,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 22,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(271, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 35,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 23,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(272, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 36,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 24,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(273, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 37,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 24,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(274, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 38,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 25,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(275, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 39,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 25,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(276, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 40,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 26,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(277, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 41,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 26,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(278, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 42,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 27,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(279, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 43,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 27,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(280, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 44,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 10,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(281, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 45,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 10,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(282, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 46,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 11,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(283, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 47,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 11,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(284, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 48,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 30,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(285, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 49,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 30,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(286, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 50,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "mini4a",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.008
                }
            ]
        }),
        new AnvilRecipeSourcesBase(287, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 51,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(288, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 52,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 31,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(289, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 53,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "pincermin",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 3e-06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(290, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 54,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "thermostat",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(291, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 55,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w4c2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 3e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(292, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 56,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 0,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(293, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 57,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(294, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 58,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(295, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 59,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(296, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 60,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(297, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 61,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(298, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 62,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(299, <AnvilRecipeSourcesModel>{
            "tab": 3,
            "recipe": 63,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(300, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 0,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5a4",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 1e-06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(301, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 1,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5a5",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 6e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(302, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 2,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5b1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 4e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(303, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 3,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5b2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(304, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 4,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5a1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2e-08
                }
            ]
        }),
        new AnvilRecipeSourcesBase(305, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 5,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5b3",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 1e-06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(306, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 6,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5b4",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 1e-06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(307, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 7,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5b5",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 1e-06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(308, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 8,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(309, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 9,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(310, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 10,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(311, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 11,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(312, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 12,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(313, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 13,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(314, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 14,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(315, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 15,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(316, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 16,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(317, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 17,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(318, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 18,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(319, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 19,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(320, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 20,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5a2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 1e-05
                }
            ]
        }),
        new AnvilRecipeSourcesBase(321, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 21,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5a3",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 4e-06
                }
            ]
        }),
        new AnvilRecipeSourcesBase(322, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 22,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w5b6",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 5e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(323, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 23,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(324, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 24,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(325, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 25,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(326, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 26,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(327, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 27,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(328, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 28,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 8,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(329, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 29,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 5,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(330, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 30,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 6,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(331, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 31,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 7,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(332, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 32,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 4,
                    "order": 9,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(333, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 33,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "mini5a",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.001
                }
            ]
        }),
        new AnvilRecipeSourcesBase(334, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 34,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "mini5a",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.002
                }
            ]
        }),
        new AnvilRecipeSourcesBase(335, <AnvilRecipeSourcesModel>{
            "tab": 4,
            "recipe": 35,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "mini5a",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.0005
                }
            ]
        }),
        new AnvilRecipeSourcesBase(336, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 0,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 26,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 2,
                    "order": 27,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 0,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 1,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 2,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 3,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 12,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 13,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 14,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 15,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 16,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 17,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 18,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 19,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 20,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 21,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 22,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 23,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 28,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 29,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 3,
                    "order": 31,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 5,
                    "order": 1,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 6,
                    "order": 0,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 6,
                    "order": 1,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 6,
                    "order": 2,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 6,
                    "order": 3,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 6,
                    "order": 4,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 6,
                    "order": 5,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 6,
                    "order": 6,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 6,
                    "order": 7,
                    "chance": undefined
                },
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(337, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 1,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(338, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 2,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(339, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 3,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(340, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 4,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6a1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2e-08
                }
            ]
        }),
        new AnvilRecipeSourcesBase(341, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 5,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6a2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 6e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(342, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 6,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6a3",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 5e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(343, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 7,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6a4",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 4e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(344, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 8,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(345, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 9,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(346, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 10,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(347, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 11,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(348, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 12,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(349, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 13,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(350, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 14,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(351, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 15,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(352, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 16,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(353, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 17,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(354, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 18,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(355, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 19,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(356, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 20,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(357, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 21,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(358, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 22,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "mini6a",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.0008
                }
            ]
        }),
        new AnvilRecipeSourcesBase(359, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 23,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.TaskUnlock,
                    "reference": "",
                    "quest": "",
                    "world": 5,
                    "order": 0,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(360, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 24,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6d2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 1e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(361, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 25,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6c1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2.5e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(362, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 26,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6b4",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2.5e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(363, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 27,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6b3",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 3.4e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(364, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 28,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6b2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 5e-09
                }
            ]
        }),
        new AnvilRecipeSourcesBase(365, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 29,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6c2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2.5e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(366, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 30,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6c2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2.5e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(367, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 31,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w6c2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 2.5e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(368, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 32,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(369, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 33,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(370, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 34,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(371, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 35,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(372, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 36,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(373, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 37,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(374, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 38,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(375, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 39,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(376, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 40,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(377, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 41,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(378, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 42,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(379, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 43,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(380, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 44,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(381, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 45,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(382, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 46,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "mini6a",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 0.0008
                }
            ]
        }),
        new AnvilRecipeSourcesBase(383, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 47,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(384, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 48,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 5,
                    "order": 4,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(385, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 49,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 5,
                    "order": 3,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(386, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 50,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 5,
                    "order": 2,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(387, <AnvilRecipeSourcesModel>{
            "tab": 5,
            "recipe": 51,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.MeritShop,
                    "reference": "",
                    "quest": "",
                    "world": 5,
                    "order": 1,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(388, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 0,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7a1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b1",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b3",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b4",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b5",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b6",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b7",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b8",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b9",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b10",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b11",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7b12",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                },
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7c3",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 8e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(389, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 1,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7a7",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 4e-08
                }
            ]
        }),
        new AnvilRecipeSourcesBase(390, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 2,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7a5",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 5e-08
                }
            ]
        }),
        new AnvilRecipeSourcesBase(391, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 3,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7a11",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 1e-08
                }
            ]
        }),
        new AnvilRecipeSourcesBase(392, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 4,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7a12",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 5e-09
                }
            ]
        }),
        new AnvilRecipeSourcesBase(393, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 5,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7a2",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 5e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(394, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 6,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7a3",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 3e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(395, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 7,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Monster,
                    "reference": "w7a4",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": 1e-07
                }
            ]
        }),
        new AnvilRecipeSourcesBase(396, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 8,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(397, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 9,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(398, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 10,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(399, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 11,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(400, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 12,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(401, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 13,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(402, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 14,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(403, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 15,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(404, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 16,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(405, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 17,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(406, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 18,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(407, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 19,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(408, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 20,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(409, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 21,
            "sources": [
                {
                    "kind": RecipeSourceKindEnum.Start,
                    "reference": "",
                    "quest": "",
                    "world": undefined,
                    "order": undefined,
                    "chance": undefined
                }
            ]
        }),
        new AnvilRecipeSourcesBase(410, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 22,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(411, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 23,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(412, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 24,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(413, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 25,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(414, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 26,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(415, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 27,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(416, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 28,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(417, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 29,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(418, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 30,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(419, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 31,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(420, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 32,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(421, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 33,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(422, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 34,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(423, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 35,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(424, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 36,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(425, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 37,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(426, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 38,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(427, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 39,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(428, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 40,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(429, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 41,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(430, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 42,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(431, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 43,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(432, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 44,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(433, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 45,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(434, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 46,
            "sources": []
        }),
        new AnvilRecipeSourcesBase(435, <AnvilRecipeSourcesModel>{
            "tab": 6,
            "recipe": 47,
            "sources": []
        })    
]
}

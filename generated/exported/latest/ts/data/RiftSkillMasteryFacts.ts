import { GameText } from '../model/gameText';
import { RiftSkillMasteryModel } from '../model/riftSkillMasteryModel';

export class RiftSkillMasteryBase { constructor(public index: number, public data: RiftSkillMasteryModel) { } }



export const initRiftSkillMasteryFacts = () => {
    return [    
        new RiftSkillMasteryBase(0, <RiftSkillMasteryModel>{
            "skill": 0,
            "skillWord": new GameText("MINING"),
            "skillName": new GameText("Mining"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_MINING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(1, <RiftSkillMasteryModel>{
            "skill": 0,
            "skillWord": new GameText("MINING"),
            "skillName": new GameText("Mining"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+10%_MINING_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(2, <RiftSkillMasteryModel>{
            "skill": 0,
            "skillWord": new GameText("MINING"),
            "skillName": new GameText("Mining"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("ALL_MINING_CARDS_ARE_NOW_PASSIVE")
        }),
        new RiftSkillMasteryBase(3, <RiftSkillMasteryModel>{
            "skill": 0,
            "skillWord": new GameText("MINING"),
            "skillName": new GameText("Mining"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(4, <RiftSkillMasteryModel>{
            "skill": 0,
            "skillWord": new GameText("MINING"),
            "skillName": new GameText("Mining"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(5, <RiftSkillMasteryModel>{
            "skill": 0,
            "skillWord": new GameText("MINING"),
            "skillName": new GameText("Mining"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(6, <RiftSkillMasteryModel>{
            "skill": 0,
            "skillWord": new GameText("MINING"),
            "skillName": new GameText("Mining"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(7, <RiftSkillMasteryModel>{
            "skill": 1,
            "skillWord": new GameText("SMITHING"),
            "skillName": new GameText("Smithing"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_SMITHING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(8, <RiftSkillMasteryModel>{
            "skill": 1,
            "skillWord": new GameText("SMITHING"),
            "skillName": new GameText("Smithing"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+25%_FORGE_ORE_CAPACITY")
        }),
        new RiftSkillMasteryBase(9, <RiftSkillMasteryModel>{
            "skill": 1,
            "skillWord": new GameText("SMITHING"),
            "skillName": new GameText("Smithing"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(10, <RiftSkillMasteryModel>{
            "skill": 1,
            "skillWord": new GameText("SMITHING"),
            "skillName": new GameText("Smithing"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(11, <RiftSkillMasteryModel>{
            "skill": 1,
            "skillWord": new GameText("SMITHING"),
            "skillName": new GameText("Smithing"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(12, <RiftSkillMasteryModel>{
            "skill": 1,
            "skillWord": new GameText("SMITHING"),
            "skillName": new GameText("Smithing"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(13, <RiftSkillMasteryModel>{
            "skill": 1,
            "skillWord": new GameText("SMITHING"),
            "skillName": new GameText("Smithing"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(14, <RiftSkillMasteryModel>{
            "skill": 2,
            "skillWord": new GameText("CHOPPING"),
            "skillName": new GameText("Chopping"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_CHOPPING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(15, <RiftSkillMasteryModel>{
            "skill": 2,
            "skillWord": new GameText("CHOPPING"),
            "skillName": new GameText("Chopping"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+10%_CHOPPING_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(16, <RiftSkillMasteryModel>{
            "skill": 2,
            "skillWord": new GameText("CHOPPING"),
            "skillName": new GameText("Chopping"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("ALL_CHOPPING_CARDS_ARE_NOW_PASSIVE")
        }),
        new RiftSkillMasteryBase(17, <RiftSkillMasteryModel>{
            "skill": 2,
            "skillWord": new GameText("CHOPPING"),
            "skillName": new GameText("Chopping"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(18, <RiftSkillMasteryModel>{
            "skill": 2,
            "skillWord": new GameText("CHOPPING"),
            "skillName": new GameText("Chopping"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(19, <RiftSkillMasteryModel>{
            "skill": 2,
            "skillWord": new GameText("CHOPPING"),
            "skillName": new GameText("Chopping"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(20, <RiftSkillMasteryModel>{
            "skill": 2,
            "skillWord": new GameText("CHOPPING"),
            "skillName": new GameText("Chopping"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(21, <RiftSkillMasteryModel>{
            "skill": 3,
            "skillWord": new GameText("FISHING"),
            "skillName": new GameText("Fishing"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_FISHING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(22, <RiftSkillMasteryModel>{
            "skill": 3,
            "skillWord": new GameText("FISHING"),
            "skillName": new GameText("Fishing"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+10%_FISHING_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(23, <RiftSkillMasteryModel>{
            "skill": 3,
            "skillWord": new GameText("FISHING"),
            "skillName": new GameText("Fishing"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("ALL_FISHING_CARDS_ARE_NOW_PASSIVE")
        }),
        new RiftSkillMasteryBase(24, <RiftSkillMasteryModel>{
            "skill": 3,
            "skillWord": new GameText("FISHING"),
            "skillName": new GameText("Fishing"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(25, <RiftSkillMasteryModel>{
            "skill": 3,
            "skillWord": new GameText("FISHING"),
            "skillName": new GameText("Fishing"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(26, <RiftSkillMasteryModel>{
            "skill": 3,
            "skillWord": new GameText("FISHING"),
            "skillName": new GameText("Fishing"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(27, <RiftSkillMasteryModel>{
            "skill": 3,
            "skillWord": new GameText("FISHING"),
            "skillName": new GameText("Fishing"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(28, <RiftSkillMasteryModel>{
            "skill": 4,
            "skillWord": new GameText("ALCHEMY"),
            "skillName": new GameText("Alchemy"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_ALCHEMY_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(29, <RiftSkillMasteryModel>{
            "skill": 4,
            "skillWord": new GameText("ALCHEMY"),
            "skillName": new GameText("Alchemy"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+5%_ALL_LIQUID_CAP")
        }),
        new RiftSkillMasteryBase(30, <RiftSkillMasteryModel>{
            "skill": 4,
            "skillWord": new GameText("ALCHEMY"),
            "skillName": new GameText("Alchemy"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(31, <RiftSkillMasteryModel>{
            "skill": 4,
            "skillWord": new GameText("ALCHEMY"),
            "skillName": new GameText("Alchemy"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(32, <RiftSkillMasteryModel>{
            "skill": 4,
            "skillWord": new GameText("ALCHEMY"),
            "skillName": new GameText("Alchemy"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(33, <RiftSkillMasteryModel>{
            "skill": 4,
            "skillWord": new GameText("ALCHEMY"),
            "skillName": new GameText("Alchemy"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(34, <RiftSkillMasteryModel>{
            "skill": 4,
            "skillWord": new GameText("ALCHEMY"),
            "skillName": new GameText("Alchemy"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(35, <RiftSkillMasteryModel>{
            "skill": 5,
            "skillWord": new GameText("CATCHING"),
            "skillName": new GameText("Catching"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_CATCHING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(36, <RiftSkillMasteryModel>{
            "skill": 5,
            "skillWord": new GameText("CATCHING"),
            "skillName": new GameText("Catching"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+10%_CATCHING_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(37, <RiftSkillMasteryModel>{
            "skill": 5,
            "skillWord": new GameText("CATCHING"),
            "skillName": new GameText("Catching"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("ALL_CATCHING_CARDS_ARE_NOW_PASSIVE")
        }),
        new RiftSkillMasteryBase(38, <RiftSkillMasteryModel>{
            "skill": 5,
            "skillWord": new GameText("CATCHING"),
            "skillName": new GameText("Catching"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(39, <RiftSkillMasteryModel>{
            "skill": 5,
            "skillWord": new GameText("CATCHING"),
            "skillName": new GameText("Catching"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(40, <RiftSkillMasteryModel>{
            "skill": 5,
            "skillWord": new GameText("CATCHING"),
            "skillName": new GameText("Catching"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(41, <RiftSkillMasteryModel>{
            "skill": 5,
            "skillWord": new GameText("CATCHING"),
            "skillName": new GameText("Catching"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(42, <RiftSkillMasteryModel>{
            "skill": 6,
            "skillWord": new GameText("TRAPPING"),
            "skillName": new GameText("Trapping"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_TRAPPING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(43, <RiftSkillMasteryModel>{
            "skill": 6,
            "skillWord": new GameText("TRAPPING"),
            "skillName": new GameText("Trapping"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+10%_TRAPPING_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(44, <RiftSkillMasteryModel>{
            "skill": 6,
            "skillWord": new GameText("TRAPPING"),
            "skillName": new GameText("Trapping"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("ALL_TRAPPING_CARDS_ARE_NOW_PASSIVE")
        }),
        new RiftSkillMasteryBase(45, <RiftSkillMasteryModel>{
            "skill": 6,
            "skillWord": new GameText("TRAPPING"),
            "skillName": new GameText("Trapping"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(46, <RiftSkillMasteryModel>{
            "skill": 6,
            "skillWord": new GameText("TRAPPING"),
            "skillName": new GameText("Trapping"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(47, <RiftSkillMasteryModel>{
            "skill": 6,
            "skillWord": new GameText("TRAPPING"),
            "skillName": new GameText("Trapping"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(48, <RiftSkillMasteryModel>{
            "skill": 6,
            "skillWord": new GameText("TRAPPING"),
            "skillName": new GameText("Trapping"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(49, <RiftSkillMasteryModel>{
            "skill": 7,
            "skillWord": new GameText("CONSTRUCTION"),
            "skillName": new GameText("Construction"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_CONSTRUCTION_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(50, <RiftSkillMasteryModel>{
            "skill": 7,
            "skillWord": new GameText("CONSTRUCTION"),
            "skillName": new GameText("Construction"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+15%_SHRINE_LV_UP_RATE")
        }),
        new RiftSkillMasteryBase(51, <RiftSkillMasteryModel>{
            "skill": 7,
            "skillWord": new GameText("CONSTRUCTION"),
            "skillName": new GameText("Construction"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(52, <RiftSkillMasteryModel>{
            "skill": 7,
            "skillWord": new GameText("CONSTRUCTION"),
            "skillName": new GameText("Construction"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(53, <RiftSkillMasteryModel>{
            "skill": 7,
            "skillWord": new GameText("CONSTRUCTION"),
            "skillName": new GameText("Construction"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(54, <RiftSkillMasteryModel>{
            "skill": 7,
            "skillWord": new GameText("CONSTRUCTION"),
            "skillName": new GameText("Construction"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(55, <RiftSkillMasteryModel>{
            "skill": 7,
            "skillWord": new GameText("CONSTRUCTION"),
            "skillName": new GameText("Construction"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(56, <RiftSkillMasteryModel>{
            "skill": 8,
            "skillWord": new GameText("WORSHIP"),
            "skillName": new GameText("Worship"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_WORSHIP_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(57, <RiftSkillMasteryModel>{
            "skill": 8,
            "skillWord": new GameText("WORSHIP"),
            "skillName": new GameText("Worship"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+10%_WORSHIP_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(58, <RiftSkillMasteryModel>{
            "skill": 8,
            "skillWord": new GameText("WORSHIP"),
            "skillName": new GameText("Worship"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("ALL_WORSHIP_CARDS_ARE_NOW_PASSIVE")
        }),
        new RiftSkillMasteryBase(59, <RiftSkillMasteryModel>{
            "skill": 8,
            "skillWord": new GameText("WORSHIP"),
            "skillName": new GameText("Worship"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(60, <RiftSkillMasteryModel>{
            "skill": 8,
            "skillWord": new GameText("WORSHIP"),
            "skillName": new GameText("Worship"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(61, <RiftSkillMasteryModel>{
            "skill": 8,
            "skillWord": new GameText("WORSHIP"),
            "skillName": new GameText("Worship"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(62, <RiftSkillMasteryModel>{
            "skill": 8,
            "skillWord": new GameText("WORSHIP"),
            "skillName": new GameText("Worship"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(63, <RiftSkillMasteryModel>{
            "skill": 9,
            "skillWord": new GameText("COOKING"),
            "skillName": new GameText("Cooking"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_COOKING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(64, <RiftSkillMasteryModel>{
            "skill": 9,
            "skillWord": new GameText("COOKING"),
            "skillName": new GameText("Cooking"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+10%_COOKING_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(65, <RiftSkillMasteryModel>{
            "skill": 9,
            "skillWord": new GameText("COOKING"),
            "skillName": new GameText("Cooking"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(66, <RiftSkillMasteryModel>{
            "skill": 9,
            "skillWord": new GameText("COOKING"),
            "skillName": new GameText("Cooking"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(67, <RiftSkillMasteryModel>{
            "skill": 9,
            "skillWord": new GameText("COOKING"),
            "skillName": new GameText("Cooking"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(68, <RiftSkillMasteryModel>{
            "skill": 9,
            "skillWord": new GameText("COOKING"),
            "skillName": new GameText("Cooking"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(69, <RiftSkillMasteryModel>{
            "skill": 9,
            "skillWord": new GameText("COOKING"),
            "skillName": new GameText("Cooking"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(70, <RiftSkillMasteryModel>{
            "skill": 10,
            "skillWord": new GameText("BREEDING"),
            "skillName": new GameText("Breeding"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_BREEDING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(71, <RiftSkillMasteryModel>{
            "skill": 10,
            "skillWord": new GameText("BREEDING"),
            "skillName": new GameText("Breeding"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+15%_EGG_INCUBATION_SPEED")
        }),
        new RiftSkillMasteryBase(72, <RiftSkillMasteryModel>{
            "skill": 10,
            "skillWord": new GameText("BREEDING"),
            "skillName": new GameText("Breeding"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(73, <RiftSkillMasteryModel>{
            "skill": 10,
            "skillWord": new GameText("BREEDING"),
            "skillName": new GameText("Breeding"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(74, <RiftSkillMasteryModel>{
            "skill": 10,
            "skillWord": new GameText("BREEDING"),
            "skillName": new GameText("Breeding"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(75, <RiftSkillMasteryModel>{
            "skill": 10,
            "skillWord": new GameText("BREEDING"),
            "skillName": new GameText("Breeding"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(76, <RiftSkillMasteryModel>{
            "skill": 10,
            "skillWord": new GameText("BREEDING"),
            "skillName": new GameText("Breeding"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(77, <RiftSkillMasteryModel>{
            "skill": 11,
            "skillWord": new GameText("LABORATORY"),
            "skillName": new GameText("Laboratory"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_LABORATORY_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(78, <RiftSkillMasteryModel>{
            "skill": 11,
            "skillWord": new GameText("LABORATORY"),
            "skillName": new GameText("Laboratory"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+10%_LABORATORY_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(79, <RiftSkillMasteryModel>{
            "skill": 11,
            "skillWord": new GameText("LABORATORY"),
            "skillName": new GameText("Laboratory"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(80, <RiftSkillMasteryModel>{
            "skill": 11,
            "skillWord": new GameText("LABORATORY"),
            "skillName": new GameText("Laboratory"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(81, <RiftSkillMasteryModel>{
            "skill": 11,
            "skillWord": new GameText("LABORATORY"),
            "skillName": new GameText("Laboratory"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(82, <RiftSkillMasteryModel>{
            "skill": 11,
            "skillWord": new GameText("LABORATORY"),
            "skillName": new GameText("Laboratory"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(83, <RiftSkillMasteryModel>{
            "skill": 11,
            "skillWord": new GameText("LABORATORY"),
            "skillName": new GameText("Laboratory"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(84, <RiftSkillMasteryModel>{
            "skill": 12,
            "skillWord": new GameText("SAILING"),
            "skillName": new GameText("Sailing"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_SAILING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(85, <RiftSkillMasteryModel>{
            "skill": 12,
            "skillWord": new GameText("SAILING"),
            "skillName": new GameText("Sailing"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+15%_BOAT_SAILING_SPEED")
        }),
        new RiftSkillMasteryBase(86, <RiftSkillMasteryModel>{
            "skill": 12,
            "skillWord": new GameText("SAILING"),
            "skillName": new GameText("Sailing"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(87, <RiftSkillMasteryModel>{
            "skill": 12,
            "skillWord": new GameText("SAILING"),
            "skillName": new GameText("Sailing"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(88, <RiftSkillMasteryModel>{
            "skill": 12,
            "skillWord": new GameText("SAILING"),
            "skillName": new GameText("Sailing"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(89, <RiftSkillMasteryModel>{
            "skill": 12,
            "skillWord": new GameText("SAILING"),
            "skillName": new GameText("Sailing"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(90, <RiftSkillMasteryModel>{
            "skill": 12,
            "skillWord": new GameText("SAILING"),
            "skillName": new GameText("Sailing"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(91, <RiftSkillMasteryModel>{
            "skill": 13,
            "skillWord": new GameText("DIVINITY"),
            "skillName": new GameText("Divinity"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_DIVINITY_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(92, <RiftSkillMasteryModel>{
            "skill": 13,
            "skillWord": new GameText("DIVINITY"),
            "skillName": new GameText("Divinity"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+15%_DIVINITY_PTS_GAINED")
        }),
        new RiftSkillMasteryBase(93, <RiftSkillMasteryModel>{
            "skill": 13,
            "skillWord": new GameText("DIVINITY"),
            "skillName": new GameText("Divinity"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(94, <RiftSkillMasteryModel>{
            "skill": 13,
            "skillWord": new GameText("DIVINITY"),
            "skillName": new GameText("Divinity"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(95, <RiftSkillMasteryModel>{
            "skill": 13,
            "skillWord": new GameText("DIVINITY"),
            "skillName": new GameText("Divinity"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(96, <RiftSkillMasteryModel>{
            "skill": 13,
            "skillWord": new GameText("DIVINITY"),
            "skillName": new GameText("Divinity"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(97, <RiftSkillMasteryModel>{
            "skill": 13,
            "skillWord": new GameText("DIVINITY"),
            "skillName": new GameText("Divinity"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(98, <RiftSkillMasteryModel>{
            "skill": 14,
            "skillWord": new GameText("GAMING"),
            "skillName": new GameText("Gaming"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_GAMING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(99, <RiftSkillMasteryModel>{
            "skill": 14,
            "skillWord": new GameText("GAMING"),
            "skillName": new GameText("Gaming"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("1.15X_GAMING_BITS_GAINED")
        }),
        new RiftSkillMasteryBase(100, <RiftSkillMasteryModel>{
            "skill": 14,
            "skillWord": new GameText("GAMING"),
            "skillName": new GameText("Gaming"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(101, <RiftSkillMasteryModel>{
            "skill": 14,
            "skillWord": new GameText("GAMING"),
            "skillName": new GameText("Gaming"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(102, <RiftSkillMasteryModel>{
            "skill": 14,
            "skillWord": new GameText("GAMING"),
            "skillName": new GameText("Gaming"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(103, <RiftSkillMasteryModel>{
            "skill": 14,
            "skillWord": new GameText("GAMING"),
            "skillName": new GameText("Gaming"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(104, <RiftSkillMasteryModel>{
            "skill": 14,
            "skillWord": new GameText("GAMING"),
            "skillName": new GameText("Gaming"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(105, <RiftSkillMasteryModel>{
            "skill": 15,
            "skillWord": new GameText("FARMING"),
            "skillName": new GameText("Farming"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_FARMING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(106, <RiftSkillMasteryModel>{
            "skill": 15,
            "skillWord": new GameText("FARMING"),
            "skillName": new GameText("Farming"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("1.15X_CROP_EVO_CHANCE")
        }),
        new RiftSkillMasteryBase(107, <RiftSkillMasteryModel>{
            "skill": 15,
            "skillWord": new GameText("FARMING"),
            "skillName": new GameText("Farming"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(108, <RiftSkillMasteryModel>{
            "skill": 15,
            "skillWord": new GameText("FARMING"),
            "skillName": new GameText("Farming"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(109, <RiftSkillMasteryModel>{
            "skill": 15,
            "skillWord": new GameText("FARMING"),
            "skillName": new GameText("Farming"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(110, <RiftSkillMasteryModel>{
            "skill": 15,
            "skillWord": new GameText("FARMING"),
            "skillName": new GameText("Farming"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(111, <RiftSkillMasteryModel>{
            "skill": 15,
            "skillWord": new GameText("FARMING"),
            "skillName": new GameText("Farming"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(112, <RiftSkillMasteryModel>{
            "skill": 16,
            "skillWord": new GameText("SNEAKING"),
            "skillName": new GameText("Sneaking"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_SNEAKING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(113, <RiftSkillMasteryModel>{
            "skill": 16,
            "skillWord": new GameText("SNEAKING"),
            "skillName": new GameText("Sneaking"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("1.10X_JADE_COIN_GAIN")
        }),
        new RiftSkillMasteryBase(114, <RiftSkillMasteryModel>{
            "skill": 16,
            "skillWord": new GameText("SNEAKING"),
            "skillName": new GameText("Sneaking"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(115, <RiftSkillMasteryModel>{
            "skill": 16,
            "skillWord": new GameText("SNEAKING"),
            "skillName": new GameText("Sneaking"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(116, <RiftSkillMasteryModel>{
            "skill": 16,
            "skillWord": new GameText("SNEAKING"),
            "skillName": new GameText("Sneaking"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(117, <RiftSkillMasteryModel>{
            "skill": 16,
            "skillWord": new GameText("SNEAKING"),
            "skillName": new GameText("Sneaking"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(118, <RiftSkillMasteryModel>{
            "skill": 16,
            "skillWord": new GameText("SNEAKING"),
            "skillName": new GameText("Sneaking"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(119, <RiftSkillMasteryModel>{
            "skill": 17,
            "skillWord": new GameText("SUMMONING"),
            "skillName": new GameText("Summoning"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_SUMMONING_EXP_GAIN")
        }),
        new RiftSkillMasteryBase(120, <RiftSkillMasteryModel>{
            "skill": 17,
            "skillWord": new GameText("SUMMONING"),
            "skillName": new GameText("Summoning"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("1.10X_ESSENCE_GAIN")
        }),
        new RiftSkillMasteryBase(121, <RiftSkillMasteryModel>{
            "skill": 17,
            "skillWord": new GameText("SUMMONING"),
            "skillName": new GameText("Summoning"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+5%_TOTAL_DAMAGE")
        }),
        new RiftSkillMasteryBase(122, <RiftSkillMasteryModel>{
            "skill": 17,
            "skillWord": new GameText("SUMMONING"),
            "skillName": new GameText("Summoning"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+10%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(123, <RiftSkillMasteryModel>{
            "skill": 17,
            "skillWord": new GameText("SUMMONING"),
            "skillName": new GameText("Summoning"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+5%_ALL_SKILL_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(124, <RiftSkillMasteryModel>{
            "skill": 17,
            "skillWord": new GameText("SUMMONING"),
            "skillName": new GameText("Summoning"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+1%_PRINTER_OUTPUT")
        }),
        new RiftSkillMasteryBase(125, <RiftSkillMasteryModel>{
            "skill": 17,
            "skillWord": new GameText("SUMMONING"),
            "skillName": new GameText("Summoning"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+25%_ALL_SKILL_EXP")
        }),
        new RiftSkillMasteryBase(126, <RiftSkillMasteryModel>{
            "skill": 18,
            "skillWord": undefined,
            "skillName": new GameText("Spelunking"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+25%_SPELUNKING_EXP")
        }),
        new RiftSkillMasteryBase(127, <RiftSkillMasteryModel>{
            "skill": 18,
            "skillWord": undefined,
            "skillName": new GameText("Spelunking"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+30%_SPELUNKING_EFFICIENCY")
        }),
        new RiftSkillMasteryBase(128, <RiftSkillMasteryModel>{
            "skill": 18,
            "skillWord": undefined,
            "skillName": new GameText("Spelunking"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("ALL_SPELUNKING_CARDS_ARE_NOW_PASSIVE")
        }),
        new RiftSkillMasteryBase(129, <RiftSkillMasteryModel>{
            "skill": 18,
            "skillWord": undefined,
            "skillName": new GameText("Spelunking"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+15_MAX_STAMINA_FOR_EVERYONE")
        }),
        new RiftSkillMasteryBase(130, <RiftSkillMasteryModel>{
            "skill": 18,
            "skillWord": undefined,
            "skillName": new GameText("Spelunking"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+3_DAILY_PAGE_READS")
        }),
        new RiftSkillMasteryBase(131, <RiftSkillMasteryModel>{
            "skill": 18,
            "skillWord": undefined,
            "skillName": new GameText("Spelunking"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("+10%_STAMINA_REGEN_RATE")
        }),
        new RiftSkillMasteryBase(132, <RiftSkillMasteryModel>{
            "skill": 18,
            "skillWord": undefined,
            "skillName": new GameText("Spelunking"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("1.50X_ALL_AMBER_GAIN")
        }),
        new RiftSkillMasteryBase(133, <RiftSkillMasteryModel>{
            "skill": 19,
            "skillWord": undefined,
            "skillName": new GameText("Research"),
            "line": 0,
            "levelRequired": 150,
            "bonus": new GameText("+10%_RESEARCH_EXP")
        }),
        new RiftSkillMasteryBase(134, <RiftSkillMasteryModel>{
            "skill": 19,
            "skillWord": undefined,
            "skillName": new GameText("Research"),
            "line": 1,
            "levelRequired": 200,
            "bonus": new GameText("+1_MINIMUM_ROLL_FOR_OBSERVATIONS")
        }),
        new RiftSkillMasteryBase(135, <RiftSkillMasteryModel>{
            "skill": 19,
            "skillWord": undefined,
            "skillName": new GameText("Research"),
            "line": 2,
            "levelRequired": 300,
            "bonus": new GameText("+1_RESEARCH_PTS")
        }),
        new RiftSkillMasteryBase(136, <RiftSkillMasteryModel>{
            "skill": 19,
            "skillWord": undefined,
            "skillName": new GameText("Research"),
            "line": 3,
            "levelRequired": 400,
            "bonus": new GameText("+15%_RESEARCH_EXP")
        }),
        new RiftSkillMasteryBase(137, <RiftSkillMasteryModel>{
            "skill": 19,
            "skillWord": undefined,
            "skillName": new GameText("Research"),
            "line": 4,
            "levelRequired": 500,
            "bonus": new GameText("+1_RESEARCH_PTS")
        }),
        new RiftSkillMasteryBase(138, <RiftSkillMasteryModel>{
            "skill": 19,
            "skillWord": undefined,
            "skillName": new GameText("Research"),
            "line": 5,
            "levelRequired": 750,
            "bonus": new GameText("1.10X_RESEARCH_EXP")
        }),
        new RiftSkillMasteryBase(139, <RiftSkillMasteryModel>{
            "skill": 19,
            "skillWord": undefined,
            "skillName": new GameText("Research"),
            "line": 6,
            "levelRequired": 1000,
            "bonus": new GameText("+1_MAX_ROLL_FOR_OBSERVATIONS")
        })    
]
}

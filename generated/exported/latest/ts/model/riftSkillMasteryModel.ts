import { GameText } from './gameText';

export interface RiftSkillMasteryModel {
    skill: number,
    skillWord?: string,
    skillName: GameText,
    line: number,
    levelRequired: number,
    bonus: GameText
}

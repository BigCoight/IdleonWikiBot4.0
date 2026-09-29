import { GameText } from './gameText';

export interface RiftSkillMasteryModel {
    skill: number,
    skillWord?: string,
    line: number,
    levelRequired: number,
    bonus: GameText
}

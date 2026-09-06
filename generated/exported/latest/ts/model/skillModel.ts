import { GameText } from './gameText';

export interface SkillModel {
    index: number,
    name: GameText,
    statistics?: GameText[]
}

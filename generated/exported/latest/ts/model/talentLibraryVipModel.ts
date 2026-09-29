import { GameText } from './gameText';

export interface TalentLibraryVipModel {
    index: number,
    talentId: number,
    talentName: GameText,
    membershipRequired: number
}

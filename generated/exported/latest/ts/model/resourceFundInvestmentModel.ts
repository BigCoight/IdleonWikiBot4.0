import { GameText } from './gameText';

export interface ResourceFundInvestmentModel {
    fund: number,
    index: number,
    name: GameText,
    resource: string,
    costTier: number,
    bonusLine: number,
    bonus: number,
    unreadColumn5: GameText
}

import { GameText } from './gameText';

export interface ExoticMarketUpgradeModel {
    name: GameText,
    bonus: GameText,
    costType: number,
    bonusValue: number,
    diminishing: number,
    unreadColumn5: number
}

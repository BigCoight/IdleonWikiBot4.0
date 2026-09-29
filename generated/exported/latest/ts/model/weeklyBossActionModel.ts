import { ActionTypeEnum } from '../enum/actionTypeEnum';
import { GameText } from './gameText';

export interface WeeklyBossActionModel {
    actionType: ActionTypeEnum,
    description: GameText,
    scaling: number,
    max: number,
    key: string
}

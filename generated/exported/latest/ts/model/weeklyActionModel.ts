import { ActionTypeEnum } from '../enum/actionTypeEnum';
import { GameText } from './gameText';

export interface WeeklyActionModel {
    actionType: ActionTypeEnum,
    description: GameText,
    scaling: number,
    max: number,
    key: string
}

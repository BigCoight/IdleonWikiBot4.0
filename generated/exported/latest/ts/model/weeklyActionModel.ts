import { ActionTypeEnum } from '../enum/actionTypeEnum';

export interface WeeklyActionModel {
    actionType: ActionTypeEnum,
    description: string,
    scaling: number,
    max: number,
    key: string
}

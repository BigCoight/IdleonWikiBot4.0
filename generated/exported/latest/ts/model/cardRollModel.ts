import { TrapRollModel } from './trapRollModel';

export interface CardRollModel {
    kind: string,
    group: string,
    chance?: number,
    trap?: TrapRollModel
}

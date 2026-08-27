import { DropModel } from './dropModel';

export interface EnemyTableModel {
    monster: string,
    drops: DropModel[],
    displayName?: string
}

import { ColosseumEnemyModel } from './colosseumEnemyModel';

export interface ColosseumModel {
    name: string,
    x1: number,
    x2: number,
    x3: number,
    x4: number,
    x5: number,
    x6: number,
    reward1: number,
    reward2: number,
    reward3: number,
    x7: number,
    x8: number,
    x9: number,
    x10: number,
    x11: number,
    x12: number,
    waves?: ColosseumEnemyModel[][]
}

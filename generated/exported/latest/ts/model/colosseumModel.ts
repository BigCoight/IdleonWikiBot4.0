import { ColosseumEnemyModel } from './colosseumEnemyModel';

export interface ColosseumModel {
    name: string,
    entryMap: number,
    entryNode: number,
    arenaMap: number,
    keyCost: number,
    infoX: number,
    infoY: number,
    bronzeScore: number,
    silverScore: number,
    goldScore: number,
    c1Node: number,
    c2Node: number,
    c3Node: number,
    c1X: number,
    c2X: number,
    c3X: number,
    waves?: ColosseumEnemyModel[][]
}

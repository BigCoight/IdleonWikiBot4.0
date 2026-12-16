import { BraveryFoeLineModel } from './braveryFoeLineModel';
import { GameText } from './gameText';

export interface BraveryScriptModel {
    foes: BraveryFoeLineModel[],
    defeat: GameText[],
    fled: GameText[]
}

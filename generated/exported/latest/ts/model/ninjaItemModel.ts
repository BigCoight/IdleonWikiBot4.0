import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';
import { NinjaCharmModel } from './ninjaCharmModel';
import { NinjaGemstoneModel } from './ninjaGemstoneModel';
import { NinjaHandItemModel } from './ninjaHandItemModel';
import { NinjaHatModel } from './ninjaHatModel';
import { NinjaPristineCharmModel } from './ninjaPristineCharmModel';
import { NinjaSymbolModel } from './ninjaSymbolModel';

export interface NinjaItemModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText
}

export type AnyNinjaItemModel = NinjaItemModel | NinjaCharmModel | NinjaGemstoneModel | NinjaHandItemModel | NinjaHatModel | NinjaPristineCharmModel | NinjaSymbolModel;

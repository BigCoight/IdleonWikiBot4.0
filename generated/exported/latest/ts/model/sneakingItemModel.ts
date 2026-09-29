import { NinjaItemKindEnum } from '../enum/ninjaItemKindEnum';
import { GameText } from './gameText';
import { SneakingCharmModel } from './sneakingCharmModel';
import { SneakingGemstoneModel } from './sneakingGemstoneModel';
import { SneakingHandItemModel } from './sneakingHandItemModel';
import { SneakingHatModel } from './sneakingHatModel';
import { SneakingPristineCharmModel } from './sneakingPristineCharmModel';
import { SneakingSymbolModel } from './sneakingSymbolModel';

export interface SneakingItemModel {
    internalName: string,
    kind: NinjaItemKindEnum,
    name: GameText
}

export type AnySneakingItemModel = SneakingItemModel | SneakingCharmModel | SneakingGemstoneModel | SneakingHandItemModel | SneakingHatModel | SneakingPristineCharmModel | SneakingSymbolModel;

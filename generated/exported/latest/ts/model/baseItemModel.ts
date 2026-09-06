import { TypeGenEnum } from '../enum/typeGenEnum';
import { ArmourItemModel } from './armourItemModel';
import { CardItemModel } from './cardItemModel';
import { CarryBagItemModel } from './carryBagItemModel';
import { ChestItemModel } from './chestItemModel';
import { DescItemModel } from './descItemModel';
import { FishingToolkitItemModel } from './fishingToolkitItemModel';
import { FoodItemModel } from './foodItemModel';
import { GameText } from './gameText';
import { GoldenFoodItemModel } from './goldenFoodItemModel';
import { InvBagItemModel } from './invBagItemModel';
import { KeychainItemModel } from './keychainItemModel';
import { ObolItemModel } from './obolItemModel';
import { OreItemModel } from './oreItemModel';
import { SkullItemModel } from './skullItemModel';
import { StampItemModel } from './stampItemModel';
import { StatueItemModel } from './statueItemModel';
import { StoneItemModel } from './stoneItemModel';
import { ToolItemModel } from './toolItemModel';
import { TrapBoxItemModel } from './trapBoxItemModel';
import { WeaponItemModel } from './weaponItemModel';

export interface BaseItemModel {
    internalName: string,
    displayName: GameText,
    sellPrice: number,
    typeGen: TypeGenEnum,
    Type: string,
    kind?: string,
    craftCategory?: string
}

export type AnyBaseItemModel = BaseItemModel | ArmourItemModel | CardItemModel | CarryBagItemModel | ChestItemModel | DescItemModel | FishingToolkitItemModel | FoodItemModel | GoldenFoodItemModel | InvBagItemModel | KeychainItemModel | ObolItemModel | OreItemModel | SkullItemModel | StampItemModel | StatueItemModel | StoneItemModel | ToolItemModel | TrapBoxItemModel | WeaponItemModel;

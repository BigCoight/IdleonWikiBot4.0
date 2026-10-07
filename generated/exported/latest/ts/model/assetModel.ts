import { AssetKindEnum } from '../enum/assetKindEnum';
import { NamedByEnum } from '../enum/namedByEnum';

export interface AssetModel {
    path: string,
    name: string,
    kind: AssetKindEnum,
    size: number,
    preload: boolean,
    displayName?: string,
    namedBy?: NamedByEnum,
    family?: string,
    index?: number,
    frames?: number,
    monster?: string
}

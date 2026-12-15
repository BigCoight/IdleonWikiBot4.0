import { DoublerModel } from './doublerModel';
import { OwnCapModel } from './ownCapModel';
import { UpgradeCapModel } from './upgradeCapModel';

export interface UpgradeCapsModel {
    caps: UpgradeCapModel[],
    own: OwnCapModel[],
    doublers: Record<string, DoublerModel>
}

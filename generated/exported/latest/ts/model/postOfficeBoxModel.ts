import { PostOfficeUpgradeModel } from './postOfficeUpgradeModel';

export interface PostOfficeBoxModel {
    name: string,
    bonuses?: PostOfficeUpgradeModel[],
    maxLevel: number
}

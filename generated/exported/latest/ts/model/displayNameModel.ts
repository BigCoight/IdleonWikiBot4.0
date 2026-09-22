import { DecidedByEnum } from '../enum/decidedByEnum';

export interface DisplayNameModel {
    key: string,
    namespace: string,
    internalName: string,
    displayName: string,
    decidedBy: DecidedByEnum
}

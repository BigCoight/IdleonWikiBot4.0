import { PlacementEvidenceEnum } from '../enum/placementEvidenceEnum';

export interface NpcPlaceModel {
    internalName: string,
    name?: string,
    evidence: PlacementEvidenceEnum
}

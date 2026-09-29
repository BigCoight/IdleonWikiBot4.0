import { EventEpochModel } from './eventEpochModel';
import { EventJackpotPityStartModel } from './eventJackpotPityStartModel';

export interface RunningEventModel {
    key?: string,
    serverKeys?: string[],
    epochs?: EventEpochModel[],
    names?: Record<string, string>,
    pityStarts?: EventJackpotPityStartModel[],
    pityCountsDownIn?: string[]
}

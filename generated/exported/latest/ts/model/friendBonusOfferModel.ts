export interface FriendBonusOfferModel {
    index: number,
    name: string,
    text: string,
    base: number,
    most: number,
    published?: string,
    first: string,
    until?: string,
    untilBuild?: string,
    server: boolean,
    serverRead?: string,
    inServerList?: boolean,
    lastListed?: string,
    unlistedSince?: string,
    formula: string
}

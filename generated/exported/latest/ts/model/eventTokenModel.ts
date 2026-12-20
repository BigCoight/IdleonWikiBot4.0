export interface EventTokenModel {
    item: string,
    unless?: string,
    when?: string,
    sets?: Record<string, number>
}

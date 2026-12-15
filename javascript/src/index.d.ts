import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class LimitlessClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  card(params: OperationParamsMap["limitless-card"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardPage(params: OperationParamsMap["limitless-card-page"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cards(params: OperationParamsMap["limitless-cards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  deck(params: OperationParamsMap["limitless-deck"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  deckCards(params: OperationParamsMap["limitless-deck-cards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  decklist(params: OperationParamsMap["limitless-decklist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  decklists(params?: OperationParamsMap["limitless-decklists"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  decks(params?: OperationParamsMap["limitless-decks"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params?: OperationParamsMap["limitless-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  games(params?: OperationParamsMap["limitless-games"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onepieceCard(params: OperationParamsMap["limitless-onepiece-card"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onepieceCards(params: OperationParamsMap["limitless-onepiece-cards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineMetagame(params?: OperationParamsMap["limitless-online-metagame"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineMetagameFilters(params?: OperationParamsMap["limitless-online-metagame-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineOrganizer(params: OperationParamsMap["limitless-online-organizer"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlinePairings(params: OperationParamsMap["limitless-online-pairings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineSchedule(params?: OperationParamsMap["limitless-online-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineStandings(params: OperationParamsMap["limitless-online-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineTournament(params: OperationParamsMap["limitless-online-tournament"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineTournaments(params?: OperationParamsMap["limitless-online-tournaments"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  player(params: OperationParamsMap["limitless-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  players(params?: OperationParamsMap["limitless-players"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pocketCard(params: OperationParamsMap["limitless-pocket-card"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pocketCards(params: OperationParamsMap["limitless-pocket-cards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournament(params: OperationParamsMap["limitless-tournament"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentCards(params: OperationParamsMap["limitless-tournament-cards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentStatistics(params: OperationParamsMap["limitless-tournament-statistics"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournaments(params?: OperationParamsMap["limitless-tournaments"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentsJapan(params?: OperationParamsMap["limitless-tournaments-japan"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentsUpcoming(params?: OperationParamsMap["limitless-tournaments-upcoming"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  card(params: OperationParamsMap["limitless-card"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardPage(params: OperationParamsMap["limitless-card-page"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cards(params: OperationParamsMap["limitless-cards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  deck(params: OperationParamsMap["limitless-deck"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  deckCards(params: OperationParamsMap["limitless-deck-cards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  decklist(params: OperationParamsMap["limitless-decklist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  decklists(params?: OperationParamsMap["limitless-decklists"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  decks(params?: OperationParamsMap["limitless-decks"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params?: OperationParamsMap["limitless-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  games(params?: OperationParamsMap["limitless-games"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onepieceCard(params: OperationParamsMap["limitless-onepiece-card"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onepieceCards(params: OperationParamsMap["limitless-onepiece-cards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineMetagame(params?: OperationParamsMap["limitless-online-metagame"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineMetagameFilters(params?: OperationParamsMap["limitless-online-metagame-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineOrganizer(params: OperationParamsMap["limitless-online-organizer"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlinePairings(params: OperationParamsMap["limitless-online-pairings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineSchedule(params?: OperationParamsMap["limitless-online-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineStandings(params: OperationParamsMap["limitless-online-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineTournament(params: OperationParamsMap["limitless-online-tournament"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineTournaments(params?: OperationParamsMap["limitless-online-tournaments"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  player(params: OperationParamsMap["limitless-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  players(params?: OperationParamsMap["limitless-players"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pocketCard(params: OperationParamsMap["limitless-pocket-card"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pocketCards(params: OperationParamsMap["limitless-pocket-cards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournament(params: OperationParamsMap["limitless-tournament"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentCards(params: OperationParamsMap["limitless-tournament-cards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentStatistics(params: OperationParamsMap["limitless-tournament-statistics"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournaments(params?: OperationParamsMap["limitless-tournaments"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentsJapan(params?: OperationParamsMap["limitless-tournaments-japan"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentsUpcoming(params?: OperationParamsMap["limitless-tournaments-upcoming"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  card(...args: OperationRequestArgs<"limitless-card">): Promise<OperationResponseMap["limitless-card"]>;
  cardPage(...args: OperationRequestArgs<"limitless-card-page">): Promise<OperationResponseMap["limitless-card-page"]>;
  cards(...args: OperationRequestArgs<"limitless-cards">): Promise<OperationResponseMap["limitless-cards"]>;
  deck(...args: OperationRequestArgs<"limitless-deck">): Promise<OperationResponseMap["limitless-deck"]>;
  deckCards(...args: OperationRequestArgs<"limitless-deck-cards">): Promise<OperationResponseMap["limitless-deck-cards"]>;
  decklist(...args: OperationRequestArgs<"limitless-decklist">): Promise<OperationResponseMap["limitless-decklist"]>;
  decklists(...args: OperationRequestArgs<"limitless-decklists">): Promise<OperationResponseMap["limitless-decklists"]>;
  decks(...args: OperationRequestArgs<"limitless-decks">): Promise<OperationResponseMap["limitless-decks"]>;
  filters(...args: OperationRequestArgs<"limitless-filters">): Promise<OperationResponseMap["limitless-filters"]>;
  games(...args: OperationRequestArgs<"limitless-games">): Promise<OperationResponseMap["limitless-games"]>;
  onepieceCard(...args: OperationRequestArgs<"limitless-onepiece-card">): Promise<OperationResponseMap["limitless-onepiece-card"]>;
  onepieceCards(...args: OperationRequestArgs<"limitless-onepiece-cards">): Promise<OperationResponseMap["limitless-onepiece-cards"]>;
  onlineMetagame(...args: OperationRequestArgs<"limitless-online-metagame">): Promise<OperationResponseMap["limitless-online-metagame"]>;
  onlineMetagameFilters(...args: OperationRequestArgs<"limitless-online-metagame-filters">): Promise<OperationResponseMap["limitless-online-metagame-filters"]>;
  onlineOrganizer(...args: OperationRequestArgs<"limitless-online-organizer">): Promise<OperationResponseMap["limitless-online-organizer"]>;
  onlinePairings(...args: OperationRequestArgs<"limitless-online-pairings">): Promise<OperationResponseMap["limitless-online-pairings"]>;
  onlineSchedule(...args: OperationRequestArgs<"limitless-online-schedule">): Promise<OperationResponseMap["limitless-online-schedule"]>;
  onlineStandings(...args: OperationRequestArgs<"limitless-online-standings">): Promise<OperationResponseMap["limitless-online-standings"]>;
  onlineTournament(...args: OperationRequestArgs<"limitless-online-tournament">): Promise<OperationResponseMap["limitless-online-tournament"]>;
  onlineTournaments(...args: OperationRequestArgs<"limitless-online-tournaments">): Promise<OperationResponseMap["limitless-online-tournaments"]>;
  player(...args: OperationRequestArgs<"limitless-player">): Promise<OperationResponseMap["limitless-player"]>;
  players(...args: OperationRequestArgs<"limitless-players">): Promise<OperationResponseMap["limitless-players"]>;
  pocketCard(...args: OperationRequestArgs<"limitless-pocket-card">): Promise<OperationResponseMap["limitless-pocket-card"]>;
  pocketCards(...args: OperationRequestArgs<"limitless-pocket-cards">): Promise<OperationResponseMap["limitless-pocket-cards"]>;
  tournament(...args: OperationRequestArgs<"limitless-tournament">): Promise<OperationResponseMap["limitless-tournament"]>;
  tournamentCards(...args: OperationRequestArgs<"limitless-tournament-cards">): Promise<OperationResponseMap["limitless-tournament-cards"]>;
  tournamentStatistics(...args: OperationRequestArgs<"limitless-tournament-statistics">): Promise<OperationResponseMap["limitless-tournament-statistics"]>;
  tournaments(...args: OperationRequestArgs<"limitless-tournaments">): Promise<OperationResponseMap["limitless-tournaments"]>;
  tournamentsJapan(...args: OperationRequestArgs<"limitless-tournaments-japan">): Promise<OperationResponseMap["limitless-tournaments-japan"]>;
  tournamentsUpcoming(...args: OperationRequestArgs<"limitless-tournaments-upcoming">): Promise<OperationResponseMap["limitless-tournaments-upcoming"]>;
}
export { LimitlessClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default LimitlessClient;

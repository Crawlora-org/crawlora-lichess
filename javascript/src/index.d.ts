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

export class LichessClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcast(params: OperationParamsMap["lichess-broadcast"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcastPgn(params: OperationParamsMap["lichess-broadcast-pgn"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcastPlayer(params: OperationParamsMap["lichess-broadcast-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcastPlayers(params: OperationParamsMap["lichess-broadcast-players"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcastRound(params: OperationParamsMap["lichess-broadcast-round"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcastRoundPgn(params: OperationParamsMap["lichess-broadcast-round-pgn"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcastTeams(params: OperationParamsMap["lichess-broadcast-teams"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcasts(params?: OperationParamsMap["lichess-broadcasts"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcastsByUser(params: OperationParamsMap["lichess-broadcasts-by-user"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcastsSearch(params: OperationParamsMap["lichess-broadcasts-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  broadcastsTop(params?: OperationParamsMap["lichess-broadcasts-top"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cloudEval(params: OperationParamsMap["lichess-cloud-eval"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  crosstable(params: OperationParamsMap["lichess-crosstable"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  enums(params?: OperationParamsMap["lichess-enums"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fidePlayer(params: OperationParamsMap["lichess-fide-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fideRatings(params: OperationParamsMap["lichess-fide-ratings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fideSearch(params: OperationParamsMap["lichess-fide-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  game(params: OperationParamsMap["lichess-game"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leaderboard(params: OperationParamsMap["lichess-leaderboard"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leaderboards(params?: OperationParamsMap["lichess-leaderboards"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  openingMasters(params?: OperationParamsMap["lichess-opening-masters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerAutocomplete(params: OperationParamsMap["lichess-player-autocomplete"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  puzzle(params: OperationParamsMap["lichess-puzzle"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  puzzleBatch(params: OperationParamsMap["lichess-puzzle-batch"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  puzzleDaily(params?: OperationParamsMap["lichess-puzzle-daily"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  puzzleMany(params: OperationParamsMap["lichess-puzzle-many"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  puzzleNext(params?: OperationParamsMap["lichess-puzzle-next"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  puzzleThemes(params?: OperationParamsMap["lichess-puzzle-themes"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  simuls(params?: OperationParamsMap["lichess-simuls"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  streamers(params?: OperationParamsMap["lichess-streamers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  studies(params: OperationParamsMap["lichess-studies"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  studyChapterPgn(params: OperationParamsMap["lichess-study-chapter-pgn"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  studyPgn(params: OperationParamsMap["lichess-study-pgn"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  swiss(params: OperationParamsMap["lichess-swiss"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  swissGames(params: OperationParamsMap["lichess-swiss-games"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  swissResults(params: OperationParamsMap["lichess-swiss-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  swissTrf(params: OperationParamsMap["lichess-swiss-trf"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tablebase(params: OperationParamsMap["lichess-tablebase"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["lichess-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamArena(params: OperationParamsMap["lichess-team-arena"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamSwiss(params: OperationParamsMap["lichess-team-swiss"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teams(params?: OperationParamsMap["lichess-teams"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamsSearch(params: OperationParamsMap["lichess-teams-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournament(params: OperationParamsMap["lichess-tournament"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentGames(params: OperationParamsMap["lichess-tournament-games"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentResults(params: OperationParamsMap["lichess-tournament-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournamentTeams(params: OperationParamsMap["lichess-tournament-teams"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournaments(params?: OperationParamsMap["lichess-tournaments"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tvChannels(params?: OperationParamsMap["lichess-tv-channels"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tvGames(params: OperationParamsMap["lichess-tv-games"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  user(params: OperationParamsMap["lichess-user"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userActivity(params: OperationParamsMap["lichess-user-activity"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userCurrentGame(params: OperationParamsMap["lichess-user-current-game"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userGames(params: OperationParamsMap["lichess-user-games"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userPerf(params: OperationParamsMap["lichess-user-perf"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userRatingHistory(params: OperationParamsMap["lichess-user-rating-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userTournamentsCreated(params: OperationParamsMap["lichess-user-tournaments-created"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userTournamentsPlayed(params: OperationParamsMap["lichess-user-tournaments-played"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  usersStatus(params: OperationParamsMap["lichess-users-status"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  version(params?: OperationParamsMap["lichess-version"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcast(params: OperationParamsMap["lichess-broadcast"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcastPgn(params: OperationParamsMap["lichess-broadcast-pgn"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcastPlayer(params: OperationParamsMap["lichess-broadcast-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcastPlayers(params: OperationParamsMap["lichess-broadcast-players"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcastRound(params: OperationParamsMap["lichess-broadcast-round"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcastRoundPgn(params: OperationParamsMap["lichess-broadcast-round-pgn"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcastTeams(params: OperationParamsMap["lichess-broadcast-teams"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcasts(params?: OperationParamsMap["lichess-broadcasts"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcastsByUser(params: OperationParamsMap["lichess-broadcasts-by-user"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcastsSearch(params: OperationParamsMap["lichess-broadcasts-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  broadcastsTop(params?: OperationParamsMap["lichess-broadcasts-top"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cloudEval(params: OperationParamsMap["lichess-cloud-eval"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  crosstable(params: OperationParamsMap["lichess-crosstable"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  enums(params?: OperationParamsMap["lichess-enums"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fidePlayer(params: OperationParamsMap["lichess-fide-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fideRatings(params: OperationParamsMap["lichess-fide-ratings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fideSearch(params: OperationParamsMap["lichess-fide-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  game(params: OperationParamsMap["lichess-game"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leaderboard(params: OperationParamsMap["lichess-leaderboard"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leaderboards(params?: OperationParamsMap["lichess-leaderboards"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  openingMasters(params?: OperationParamsMap["lichess-opening-masters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerAutocomplete(params: OperationParamsMap["lichess-player-autocomplete"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  puzzle(params: OperationParamsMap["lichess-puzzle"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  puzzleBatch(params: OperationParamsMap["lichess-puzzle-batch"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  puzzleDaily(params?: OperationParamsMap["lichess-puzzle-daily"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  puzzleMany(params: OperationParamsMap["lichess-puzzle-many"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  puzzleNext(params?: OperationParamsMap["lichess-puzzle-next"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  puzzleThemes(params?: OperationParamsMap["lichess-puzzle-themes"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  simuls(params?: OperationParamsMap["lichess-simuls"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  streamers(params?: OperationParamsMap["lichess-streamers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  studies(params: OperationParamsMap["lichess-studies"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  studyChapterPgn(params: OperationParamsMap["lichess-study-chapter-pgn"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  studyPgn(params: OperationParamsMap["lichess-study-pgn"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  swiss(params: OperationParamsMap["lichess-swiss"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  swissGames(params: OperationParamsMap["lichess-swiss-games"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  swissResults(params: OperationParamsMap["lichess-swiss-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  swissTrf(params: OperationParamsMap["lichess-swiss-trf"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tablebase(params: OperationParamsMap["lichess-tablebase"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["lichess-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamArena(params: OperationParamsMap["lichess-team-arena"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamSwiss(params: OperationParamsMap["lichess-team-swiss"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teams(params?: OperationParamsMap["lichess-teams"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamsSearch(params: OperationParamsMap["lichess-teams-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournament(params: OperationParamsMap["lichess-tournament"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentGames(params: OperationParamsMap["lichess-tournament-games"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentResults(params: OperationParamsMap["lichess-tournament-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournamentTeams(params: OperationParamsMap["lichess-tournament-teams"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournaments(params?: OperationParamsMap["lichess-tournaments"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tvChannels(params?: OperationParamsMap["lichess-tv-channels"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tvGames(params: OperationParamsMap["lichess-tv-games"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  user(params: OperationParamsMap["lichess-user"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userActivity(params: OperationParamsMap["lichess-user-activity"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userCurrentGame(params: OperationParamsMap["lichess-user-current-game"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userGames(params: OperationParamsMap["lichess-user-games"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userPerf(params: OperationParamsMap["lichess-user-perf"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userRatingHistory(params: OperationParamsMap["lichess-user-rating-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userTournamentsCreated(params: OperationParamsMap["lichess-user-tournaments-created"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userTournamentsPlayed(params: OperationParamsMap["lichess-user-tournaments-played"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  usersStatus(params: OperationParamsMap["lichess-users-status"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  version(params?: OperationParamsMap["lichess-version"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  broadcast(...args: OperationRequestArgs<"lichess-broadcast">): Promise<OperationResponseMap["lichess-broadcast"]>;
  broadcastPgn(...args: OperationRequestArgs<"lichess-broadcast-pgn">): Promise<OperationResponseMap["lichess-broadcast-pgn"]>;
  broadcastPlayer(...args: OperationRequestArgs<"lichess-broadcast-player">): Promise<OperationResponseMap["lichess-broadcast-player"]>;
  broadcastPlayers(...args: OperationRequestArgs<"lichess-broadcast-players">): Promise<OperationResponseMap["lichess-broadcast-players"]>;
  broadcastRound(...args: OperationRequestArgs<"lichess-broadcast-round">): Promise<OperationResponseMap["lichess-broadcast-round"]>;
  broadcastRoundPgn(...args: OperationRequestArgs<"lichess-broadcast-round-pgn">): Promise<OperationResponseMap["lichess-broadcast-round-pgn"]>;
  broadcastTeams(...args: OperationRequestArgs<"lichess-broadcast-teams">): Promise<OperationResponseMap["lichess-broadcast-teams"]>;
  broadcasts(...args: OperationRequestArgs<"lichess-broadcasts">): Promise<OperationResponseMap["lichess-broadcasts"]>;
  broadcastsByUser(...args: OperationRequestArgs<"lichess-broadcasts-by-user">): Promise<OperationResponseMap["lichess-broadcasts-by-user"]>;
  broadcastsSearch(...args: OperationRequestArgs<"lichess-broadcasts-search">): Promise<OperationResponseMap["lichess-broadcasts-search"]>;
  broadcastsTop(...args: OperationRequestArgs<"lichess-broadcasts-top">): Promise<OperationResponseMap["lichess-broadcasts-top"]>;
  cloudEval(...args: OperationRequestArgs<"lichess-cloud-eval">): Promise<OperationResponseMap["lichess-cloud-eval"]>;
  crosstable(...args: OperationRequestArgs<"lichess-crosstable">): Promise<OperationResponseMap["lichess-crosstable"]>;
  enums(...args: OperationRequestArgs<"lichess-enums">): Promise<OperationResponseMap["lichess-enums"]>;
  fidePlayer(...args: OperationRequestArgs<"lichess-fide-player">): Promise<OperationResponseMap["lichess-fide-player"]>;
  fideRatings(...args: OperationRequestArgs<"lichess-fide-ratings">): Promise<OperationResponseMap["lichess-fide-ratings"]>;
  fideSearch(...args: OperationRequestArgs<"lichess-fide-search">): Promise<OperationResponseMap["lichess-fide-search"]>;
  game(...args: OperationRequestArgs<"lichess-game">): Promise<OperationResponseMap["lichess-game"]>;
  leaderboard(...args: OperationRequestArgs<"lichess-leaderboard">): Promise<OperationResponseMap["lichess-leaderboard"]>;
  leaderboards(...args: OperationRequestArgs<"lichess-leaderboards">): Promise<OperationResponseMap["lichess-leaderboards"]>;
  openingMasters(...args: OperationRequestArgs<"lichess-opening-masters">): Promise<OperationResponseMap["lichess-opening-masters"]>;
  playerAutocomplete(...args: OperationRequestArgs<"lichess-player-autocomplete">): Promise<OperationResponseMap["lichess-player-autocomplete"]>;
  puzzle(...args: OperationRequestArgs<"lichess-puzzle">): Promise<OperationResponseMap["lichess-puzzle"]>;
  puzzleBatch(...args: OperationRequestArgs<"lichess-puzzle-batch">): Promise<OperationResponseMap["lichess-puzzle-batch"]>;
  puzzleDaily(...args: OperationRequestArgs<"lichess-puzzle-daily">): Promise<OperationResponseMap["lichess-puzzle-daily"]>;
  puzzleMany(...args: OperationRequestArgs<"lichess-puzzle-many">): Promise<OperationResponseMap["lichess-puzzle-many"]>;
  puzzleNext(...args: OperationRequestArgs<"lichess-puzzle-next">): Promise<OperationResponseMap["lichess-puzzle-next"]>;
  puzzleThemes(...args: OperationRequestArgs<"lichess-puzzle-themes">): Promise<OperationResponseMap["lichess-puzzle-themes"]>;
  simuls(...args: OperationRequestArgs<"lichess-simuls">): Promise<OperationResponseMap["lichess-simuls"]>;
  streamers(...args: OperationRequestArgs<"lichess-streamers">): Promise<OperationResponseMap["lichess-streamers"]>;
  studies(...args: OperationRequestArgs<"lichess-studies">): Promise<OperationResponseMap["lichess-studies"]>;
  studyChapterPgn(...args: OperationRequestArgs<"lichess-study-chapter-pgn">): Promise<OperationResponseMap["lichess-study-chapter-pgn"]>;
  studyPgn(...args: OperationRequestArgs<"lichess-study-pgn">): Promise<OperationResponseMap["lichess-study-pgn"]>;
  swiss(...args: OperationRequestArgs<"lichess-swiss">): Promise<OperationResponseMap["lichess-swiss"]>;
  swissGames(...args: OperationRequestArgs<"lichess-swiss-games">): Promise<OperationResponseMap["lichess-swiss-games"]>;
  swissResults(...args: OperationRequestArgs<"lichess-swiss-results">): Promise<OperationResponseMap["lichess-swiss-results"]>;
  swissTrf(...args: OperationRequestArgs<"lichess-swiss-trf">): Promise<OperationResponseMap["lichess-swiss-trf"]>;
  tablebase(...args: OperationRequestArgs<"lichess-tablebase">): Promise<OperationResponseMap["lichess-tablebase"]>;
  team(...args: OperationRequestArgs<"lichess-team">): Promise<OperationResponseMap["lichess-team"]>;
  teamArena(...args: OperationRequestArgs<"lichess-team-arena">): Promise<OperationResponseMap["lichess-team-arena"]>;
  teamSwiss(...args: OperationRequestArgs<"lichess-team-swiss">): Promise<OperationResponseMap["lichess-team-swiss"]>;
  teams(...args: OperationRequestArgs<"lichess-teams">): Promise<OperationResponseMap["lichess-teams"]>;
  teamsSearch(...args: OperationRequestArgs<"lichess-teams-search">): Promise<OperationResponseMap["lichess-teams-search"]>;
  tournament(...args: OperationRequestArgs<"lichess-tournament">): Promise<OperationResponseMap["lichess-tournament"]>;
  tournamentGames(...args: OperationRequestArgs<"lichess-tournament-games">): Promise<OperationResponseMap["lichess-tournament-games"]>;
  tournamentResults(...args: OperationRequestArgs<"lichess-tournament-results">): Promise<OperationResponseMap["lichess-tournament-results"]>;
  tournamentTeams(...args: OperationRequestArgs<"lichess-tournament-teams">): Promise<OperationResponseMap["lichess-tournament-teams"]>;
  tournaments(...args: OperationRequestArgs<"lichess-tournaments">): Promise<OperationResponseMap["lichess-tournaments"]>;
  tvChannels(...args: OperationRequestArgs<"lichess-tv-channels">): Promise<OperationResponseMap["lichess-tv-channels"]>;
  tvGames(...args: OperationRequestArgs<"lichess-tv-games">): Promise<OperationResponseMap["lichess-tv-games"]>;
  user(...args: OperationRequestArgs<"lichess-user">): Promise<OperationResponseMap["lichess-user"]>;
  userActivity(...args: OperationRequestArgs<"lichess-user-activity">): Promise<OperationResponseMap["lichess-user-activity"]>;
  userCurrentGame(...args: OperationRequestArgs<"lichess-user-current-game">): Promise<OperationResponseMap["lichess-user-current-game"]>;
  userGames(...args: OperationRequestArgs<"lichess-user-games">): Promise<OperationResponseMap["lichess-user-games"]>;
  userPerf(...args: OperationRequestArgs<"lichess-user-perf">): Promise<OperationResponseMap["lichess-user-perf"]>;
  userRatingHistory(...args: OperationRequestArgs<"lichess-user-rating-history">): Promise<OperationResponseMap["lichess-user-rating-history"]>;
  userTournamentsCreated(...args: OperationRequestArgs<"lichess-user-tournaments-created">): Promise<OperationResponseMap["lichess-user-tournaments-created"]>;
  userTournamentsPlayed(...args: OperationRequestArgs<"lichess-user-tournaments-played">): Promise<OperationResponseMap["lichess-user-tournaments-played"]>;
  usersStatus(...args: OperationRequestArgs<"lichess-users-status">): Promise<OperationResponseMap["lichess-users-status"]>;
  version(...args: OperationRequestArgs<"lichess-version">): Promise<OperationResponseMap["lichess-version"]>;
}
export { LichessClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default LichessClient;

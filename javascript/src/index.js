import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class LichessClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-lichess-js/0.3.0" });
    this["broadcast"] = (...args) => this.request("lichess-broadcast", ...args);
    this["broadcastPgn"] = (...args) => this.request("lichess-broadcast-pgn", ...args);
    this["broadcastPlayer"] = (...args) => this.request("lichess-broadcast-player", ...args);
    this["broadcastPlayers"] = (...args) => this.request("lichess-broadcast-players", ...args);
    this["broadcastRound"] = (...args) => this.request("lichess-broadcast-round", ...args);
    this["broadcastRoundPgn"] = (...args) => this.request("lichess-broadcast-round-pgn", ...args);
    this["broadcastTeams"] = (...args) => this.request("lichess-broadcast-teams", ...args);
    this["broadcasts"] = (...args) => this.request("lichess-broadcasts", ...args);
    this["broadcastsByUser"] = (...args) => this.request("lichess-broadcasts-by-user", ...args);
    this["broadcastsSearch"] = (...args) => this.request("lichess-broadcasts-search", ...args);
    this["broadcastsTop"] = (...args) => this.request("lichess-broadcasts-top", ...args);
    this["cloudEval"] = (...args) => this.request("lichess-cloud-eval", ...args);
    this["crosstable"] = (...args) => this.request("lichess-crosstable", ...args);
    this["enums"] = (...args) => this.request("lichess-enums", ...args);
    this["fidePlayer"] = (...args) => this.request("lichess-fide-player", ...args);
    this["fideRatings"] = (...args) => this.request("lichess-fide-ratings", ...args);
    this["fideSearch"] = (...args) => this.request("lichess-fide-search", ...args);
    this["game"] = (...args) => this.request("lichess-game", ...args);
    this["leaderboard"] = (...args) => this.request("lichess-leaderboard", ...args);
    this["leaderboards"] = (...args) => this.request("lichess-leaderboards", ...args);
    this["openingMasters"] = (...args) => this.request("lichess-opening-masters", ...args);
    this["playerAutocomplete"] = (...args) => this.request("lichess-player-autocomplete", ...args);
    this["puzzle"] = (...args) => this.request("lichess-puzzle", ...args);
    this["puzzleBatch"] = (...args) => this.request("lichess-puzzle-batch", ...args);
    this["puzzleDaily"] = (...args) => this.request("lichess-puzzle-daily", ...args);
    this["puzzleMany"] = (...args) => this.request("lichess-puzzle-many", ...args);
    this["puzzleNext"] = (...args) => this.request("lichess-puzzle-next", ...args);
    this["puzzleThemes"] = (...args) => this.request("lichess-puzzle-themes", ...args);
    this["simuls"] = (...args) => this.request("lichess-simuls", ...args);
    this["streamers"] = (...args) => this.request("lichess-streamers", ...args);
    this["studies"] = (...args) => this.request("lichess-studies", ...args);
    this["studyChapterPgn"] = (...args) => this.request("lichess-study-chapter-pgn", ...args);
    this["studyPgn"] = (...args) => this.request("lichess-study-pgn", ...args);
    this["swiss"] = (...args) => this.request("lichess-swiss", ...args);
    this["swissGames"] = (...args) => this.request("lichess-swiss-games", ...args);
    this["swissResults"] = (...args) => this.request("lichess-swiss-results", ...args);
    this["swissTrf"] = (...args) => this.request("lichess-swiss-trf", ...args);
    this["tablebase"] = (...args) => this.request("lichess-tablebase", ...args);
    this["team"] = (...args) => this.request("lichess-team", ...args);
    this["teamArena"] = (...args) => this.request("lichess-team-arena", ...args);
    this["teamSwiss"] = (...args) => this.request("lichess-team-swiss", ...args);
    this["teams"] = (...args) => this.request("lichess-teams", ...args);
    this["teamsSearch"] = (...args) => this.request("lichess-teams-search", ...args);
    this["tournament"] = (...args) => this.request("lichess-tournament", ...args);
    this["tournamentGames"] = (...args) => this.request("lichess-tournament-games", ...args);
    this["tournamentResults"] = (...args) => this.request("lichess-tournament-results", ...args);
    this["tournamentTeams"] = (...args) => this.request("lichess-tournament-teams", ...args);
    this["tournaments"] = (...args) => this.request("lichess-tournaments", ...args);
    this["tvChannels"] = (...args) => this.request("lichess-tv-channels", ...args);
    this["tvGames"] = (...args) => this.request("lichess-tv-games", ...args);
    this["user"] = (...args) => this.request("lichess-user", ...args);
    this["userActivity"] = (...args) => this.request("lichess-user-activity", ...args);
    this["userCurrentGame"] = (...args) => this.request("lichess-user-current-game", ...args);
    this["userGames"] = (...args) => this.request("lichess-user-games", ...args);
    this["userPerf"] = (...args) => this.request("lichess-user-perf", ...args);
    this["userRatingHistory"] = (...args) => this.request("lichess-user-rating-history", ...args);
    this["userTournamentsCreated"] = (...args) => this.request("lichess-user-tournaments-created", ...args);
    this["userTournamentsPlayed"] = (...args) => this.request("lichess-user-tournaments-played", ...args);
    this["usersStatus"] = (...args) => this.request("lichess-users-status", ...args);
    this["version"] = (...args) => this.request("lichess-version", ...args);
  }
}

export { LichessClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.3.0";
export default LichessClient;

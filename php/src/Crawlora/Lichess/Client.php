<?php

declare(strict_types=1);

namespace Crawlora\Lichess;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'lichess';
    public const VERSION = '0.3.0';
    public const OPERATION_COUNT = 60;
    public const OPERATION_IDS = ["lichess-broadcast", "lichess-broadcast-pgn", "lichess-broadcast-player", "lichess-broadcast-players", "lichess-broadcast-round", "lichess-broadcast-round-pgn", "lichess-broadcast-teams", "lichess-broadcasts", "lichess-broadcasts-by-user", "lichess-broadcasts-search", "lichess-broadcasts-top", "lichess-cloud-eval", "lichess-crosstable", "lichess-enums", "lichess-fide-player", "lichess-fide-ratings", "lichess-fide-search", "lichess-game", "lichess-leaderboard", "lichess-leaderboards", "lichess-opening-masters", "lichess-player-autocomplete", "lichess-puzzle", "lichess-puzzle-batch", "lichess-puzzle-daily", "lichess-puzzle-many", "lichess-puzzle-next", "lichess-puzzle-themes", "lichess-simuls", "lichess-streamers", "lichess-studies", "lichess-study-chapter-pgn", "lichess-study-pgn", "lichess-swiss", "lichess-swiss-games", "lichess-swiss-results", "lichess-swiss-trf", "lichess-tablebase", "lichess-team", "lichess-team-arena", "lichess-team-swiss", "lichess-teams", "lichess-teams-search", "lichess-tournament", "lichess-tournament-games", "lichess-tournament-results", "lichess-tournament-teams", "lichess-tournaments", "lichess-tv-channels", "lichess-tv-games", "lichess-user", "lichess-user-activity", "lichess-user-current-game", "lichess-user-games", "lichess-user-perf", "lichess-user-rating-history", "lichess-user-tournaments-created", "lichess-user-tournaments-played", "lichess-users-status", "lichess-version"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"lichess-broadcast": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcast", "method": "GET", "params": [{"description": "Eight-character broadcast tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "2E2GEqyC"}], "path": "/lichess/broadcast", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-broadcast-pgn": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcast-pgn", "method": "GET", "params": [{"description": "Eight-character broadcast tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1V1OT8Fs"}, {"description": "Include [%clk] clock comments; source default true", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include analysis comments such as [%eval]; source default true", "in": "query", "name": "comments", "type": "boolean"}], "path": "/lichess/broadcast/pgn", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "comments", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-broadcast-player": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcast-player", "method": "GET", "params": [{"description": "Eight-character broadcast tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "2E2GEqyC"}, {"description": "Player ID within the broadcast: the FIDE ID, or the name when the player has none", "in": "query", "name": "playerId", "required": true, "type": "string", "x-example": "2801914"}], "path": "/lichess/broadcast/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "playerId", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-broadcast-players": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcast-players", "method": "GET", "params": [{"description": "Eight-character broadcast tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "2E2GEqyC"}], "path": "/lichess/broadcast/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-broadcast-round": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcast-round", "method": "GET", "params": [{"description": "Eight-character broadcast round ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "oDhMWn1x"}], "path": "/lichess/broadcast/round", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-broadcast-round-pgn": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcast-round-pgn", "method": "GET", "params": [{"description": "Eight-character broadcast round ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "oDhMWn1x"}, {"description": "Include clock comments; source default true", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include analysis comments; source default true", "in": "query", "name": "comments", "type": "boolean"}], "path": "/lichess/broadcast/round/pgn", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "comments", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-broadcast-teams": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcast-teams", "method": "GET", "params": [{"description": "Eight-character broadcast tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "MyBFv3Ha"}], "path": "/lichess/broadcast/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-broadcasts": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcasts", "method": "GET", "params": [{"description": "Number of broadcasts, 1 through 100; default 20", "in": "query", "name": "nb", "type": "integer"}, {"description": "Only broadcasts with a round in progress", "in": "query", "name": "live", "type": "boolean"}, {"description": "Convert each description from markdown to HTML", "in": "query", "name": "html", "type": "boolean"}], "path": "/lichess/broadcasts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "nb", "type": "integer"}, {"in": "query", "name": "live", "type": "boolean"}, {"in": "query", "name": "html", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-broadcasts-by-user": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcasts-by-user", "method": "GET", "params": [{"description": "Lichess username who created the broadcasts", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "lichess"}, {"description": "Source page 1 through 20; default 1", "in": "query", "name": "page", "type": "integer"}], "path": "/lichess/broadcasts/by-user", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-broadcasts-search": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcasts-search", "method": "GET", "params": [{"description": "Search term", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "london"}, {"description": "Source page 1 through 20; default 1", "in": "query", "name": "page", "type": "integer"}], "path": "/lichess/broadcasts/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-broadcasts-top": {"bodyParam": null, "bodyRequired": false, "id": "lichess-broadcasts-top", "method": "GET", "params": [{"description": "Source page 1 through 5; default 1. Only page 1 has active broadcasts.", "in": "query", "name": "page", "type": "integer"}], "path": "/lichess/broadcasts/top", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-cloud-eval": {"bodyParam": null, "bodyRequired": false, "id": "lichess-cloud-eval", "method": "GET", "params": [{"description": "X-FEN chess position", "in": "query", "name": "fen", "required": true, "type": "string", "x-example": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"}, {"description": "Number of principal variations requested; source default is 1", "in": "query", "name": "multiPv", "type": "integer"}, {"description": "Source chess variant; defaults to standard", "enum": ["standard", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck", "fromPosition"], "in": "query", "name": "variant", "type": "string"}], "path": "/lichess/cloud-eval", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "fen", "required": true, "type": "string"}, {"in": "query", "name": "multiPv", "type": "integer"}, {"enum": ["standard", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck", "fromPosition"], "in": "query", "name": "variant", "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-crosstable": {"bodyParam": null, "bodyRequired": false, "id": "lichess-crosstable", "method": "GET", "params": [{"description": "First Lichess username", "in": "query", "name": "user1", "required": true, "type": "string", "x-example": "thibault"}, {"description": "Second Lichess username", "in": "query", "name": "user2", "required": true, "type": "string", "x-example": "marshleo"}], "path": "/lichess/crosstable", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user1", "required": true, "type": "string"}, {"in": "query", "name": "user2", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-enums": {"bodyParam": null, "bodyRequired": false, "id": "lichess-enums", "method": "GET", "params": [], "path": "/lichess/enums", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "lichess-fide-player": {"bodyParam": null, "bodyRequired": false, "id": "lichess-fide-player", "method": "GET", "params": [{"description": "Numeric FIDE player ID", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 1503014}], "path": "/lichess/fide/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-fide-ratings": {"bodyParam": null, "bodyRequired": false, "id": "lichess-fide-ratings", "method": "GET", "params": [{"description": "Numeric FIDE player ID", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 1503014}], "path": "/lichess/fide/ratings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-fide-search": {"bodyParam": null, "bodyRequired": false, "id": "lichess-fide-search", "method": "GET", "params": [{"description": "FIDE player name search term", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "carlsen"}], "path": "/lichess/fide/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-game": {"bodyParam": null, "bodyRequired": false, "id": "lichess-game", "method": "GET", "params": [{"description": "Lichess game ID: 8 characters, or the 12-character full ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "RZ00gFaJ"}, {"description": "Include the moves; source default true", "in": "query", "name": "moves", "type": "boolean"}, {"description": "Include the full PGN in a pgn field; source default false", "in": "query", "name": "pgnInJson", "type": "boolean"}, {"description": "Include the PGN tags in the pgn field; source default true", "in": "query", "name": "tags", "type": "boolean"}, {"description": "Include clock times; source default true", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include analysis evaluations when available; source default true", "in": "query", "name": "evals", "type": "boolean"}, {"description": "Include accuracy percent when available; source default false", "in": "query", "name": "accuracy", "type": "boolean"}, {"description": "Include the opening name; source default true", "in": "query", "name": "opening", "type": "boolean"}, {"description": "Include the middlegame and endgame plies; source default true", "in": "query", "name": "division", "type": "boolean"}, {"description": "Insert textual annotations into the pgn field; source default false", "in": "query", "name": "literate", "type": "boolean"}], "path": "/lichess/game", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "moves", "type": "boolean"}, {"in": "query", "name": "pgnInJson", "type": "boolean"}, {"in": "query", "name": "tags", "type": "boolean"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "evals", "type": "boolean"}, {"in": "query", "name": "accuracy", "type": "boolean"}, {"in": "query", "name": "opening", "type": "boolean"}, {"in": "query", "name": "division", "type": "boolean"}, {"in": "query", "name": "literate", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "lichess-leaderboard", "method": "GET", "params": [{"description": "Speed or variant", "enum": ["ultraBullet", "bullet", "blitz", "rapid", "classical", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck"], "in": "query", "name": "perfType", "required": true, "type": "string", "x-example": "blitz"}, {"description": "Number of players 1 through 100", "in": "query", "name": "nb", "required": true, "type": "integer", "x-example": 10}], "path": "/lichess/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ultraBullet", "bullet", "blitz", "rapid", "classical", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck"], "in": "query", "name": "perfType", "required": true, "type": "string"}, {"in": "query", "name": "nb", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-leaderboards": {"bodyParam": null, "bodyRequired": false, "id": "lichess-leaderboards", "method": "GET", "params": [], "path": "/lichess/leaderboards", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "lichess-opening-masters": {"bodyParam": null, "bodyRequired": false, "id": "lichess-opening-masters", "method": "GET", "params": [{"description": "X-FEN root position; default start position", "in": "query", "name": "fen", "type": "string"}, {"description": "Comma-separated UCI moves from fen", "in": "query", "name": "play", "type": "string"}, {"description": "Earliest YYYY or YYYY-MM; default 1952-01", "in": "query", "name": "since", "type": "string"}, {"description": "Latest YYYY or YYYY-MM; default 3000-12", "in": "query", "name": "until", "type": "string"}, {"description": "Most common moves 0 through 256; default 12", "in": "query", "name": "moves", "type": "integer"}, {"description": "Top games 0 through 15; default 15", "in": "query", "name": "topGames", "type": "integer"}], "path": "/lichess/opening-explorer/masters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "fen", "type": "string"}, {"in": "query", "name": "play", "type": "string"}, {"in": "query", "name": "since", "type": "string"}, {"in": "query", "name": "until", "type": "string"}, {"in": "query", "name": "moves", "type": "integer"}, {"in": "query", "name": "topGames", "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-player-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "lichess-player-autocomplete", "method": "GET", "params": [{"description": "Beginning of a username, 1 through 30 characters", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "thib"}, {"description": "Return an object with matching user records instead of usernames; source default false", "in": "query", "name": "object", "type": "boolean"}, {"description": "Return usernames with their preferred casing; source default false", "in": "query", "name": "names", "type": "boolean"}, {"description": "Search within this team (team ID or slug)", "in": "query", "name": "team", "type": "string"}, {"description": "Search within this Arena tournament (eight-character ID)", "in": "query", "name": "tour", "type": "string"}, {"description": "Search within this Swiss tournament (eight-character ID)", "in": "query", "name": "swiss", "type": "string"}, {"description": "Only players who also have a teacher role; source default false", "in": "query", "name": "teacher", "type": "boolean"}], "path": "/lichess/player/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "object", "type": "boolean"}, {"in": "query", "name": "names", "type": "boolean"}, {"in": "query", "name": "team", "type": "string"}, {"in": "query", "name": "tour", "type": "string"}, {"in": "query", "name": "swiss", "type": "string"}, {"in": "query", "name": "teacher", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-puzzle": {"bodyParam": null, "bodyRequired": false, "id": "lichess-puzzle", "method": "GET", "params": [{"description": "Lichess puzzle ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "qbMtk"}], "path": "/lichess/puzzle", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-puzzle-batch": {"bodyParam": null, "bodyRequired": false, "id": "lichess-puzzle-batch", "method": "GET", "params": [{"description": "Open-ended upstream puzzle theme", "in": "query", "name": "angle", "required": true, "type": "string", "x-example": "mix"}, {"description": "Optional source difficulty", "enum": ["easiest", "easier", "normal", "harder", "hardest"], "in": "query", "name": "difficulty", "type": "string"}, {"description": "Number of puzzles, 1 through 50 (default 15)", "in": "query", "name": "nb", "type": "integer"}, {"description": "Optional side to move", "enum": ["white", "black"], "in": "query", "name": "color", "type": "string"}], "path": "/lichess/puzzle/batch", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "angle", "required": true, "type": "string"}, {"enum": ["easiest", "easier", "normal", "harder", "hardest"], "in": "query", "name": "difficulty", "type": "string"}, {"in": "query", "name": "nb", "type": "integer"}, {"enum": ["white", "black"], "in": "query", "name": "color", "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-puzzle-daily": {"bodyParam": null, "bodyRequired": false, "id": "lichess-puzzle-daily", "method": "GET", "params": [], "path": "/lichess/puzzle/daily", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "lichess-puzzle-many": {"bodyParam": null, "bodyRequired": false, "id": "lichess-puzzle-many", "method": "GET", "params": [{"description": "Comma-separated list of 1 to 50 five-character Lichess puzzle IDs", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "qbMtk"}], "path": "/lichess/puzzle/many", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-puzzle-next": {"bodyParam": null, "bodyRequired": false, "id": "lichess-puzzle-next", "method": "GET", "params": [{"description": "Optional upstream puzzle theme/angle; values are open-ended", "in": "query", "name": "angle", "type": "string"}, {"description": "Optional source difficulty", "enum": ["easiest", "easier", "normal", "harder", "hardest"], "in": "query", "name": "difficulty", "type": "string"}, {"description": "Optional side to move", "enum": ["white", "black"], "in": "query", "name": "color", "type": "string"}], "path": "/lichess/puzzle/next", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "angle", "type": "string"}, {"enum": ["easiest", "easier", "normal", "harder", "hardest"], "in": "query", "name": "difficulty", "type": "string"}, {"enum": ["white", "black"], "in": "query", "name": "color", "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-puzzle-themes": {"bodyParam": null, "bodyRequired": false, "id": "lichess-puzzle-themes", "method": "GET", "params": [], "path": "/lichess/puzzle/themes", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "lichess-simuls": {"bodyParam": null, "bodyRequired": false, "id": "lichess-simuls", "method": "GET", "params": [], "path": "/lichess/simuls", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "lichess-streamers": {"bodyParam": null, "bodyRequired": false, "id": "lichess-streamers", "method": "GET", "params": [], "path": "/lichess/streamers", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "lichess-studies": {"bodyParam": null, "bodyRequired": false, "id": "lichess-studies", "method": "GET", "params": [{"description": "Lichess username whose public studies are listed", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "thibault"}, {"description": "Include each study's topics; source default false", "in": "query", "name": "topics", "type": "boolean"}, {"description": "Service-side cap on returned studies, 1 through 1000; default 100", "in": "query", "name": "max", "type": "integer"}], "path": "/lichess/studies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "topics", "type": "boolean"}, {"in": "query", "name": "max", "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-study-chapter-pgn": {"bodyParam": null, "bodyRequired": false, "id": "lichess-study-chapter-pgn", "method": "GET", "params": [{"description": "Eight-character study ID", "in": "query", "name": "studyId", "required": true, "type": "string", "x-example": "1wzY0YmD"}, {"description": "Eight-character chapter ID", "in": "query", "name": "chapterId", "required": true, "type": "string", "x-example": "oOEEUJjV"}, {"description": "Include [%clk] clock comments; source default true", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include analysis and annotator comments; source default true", "in": "query", "name": "comments", "type": "boolean"}, {"description": "Include non-mainline moves; source default true", "in": "query", "name": "variations", "type": "boolean"}, {"description": "Add an Orientation tag with the chapter orientation; source default false", "in": "query", "name": "orientation", "type": "boolean"}], "path": "/lichess/study/chapter/pgn", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "studyId", "required": true, "type": "string"}, {"in": "query", "name": "chapterId", "required": true, "type": "string"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "comments", "type": "boolean"}, {"in": "query", "name": "variations", "type": "boolean"}, {"in": "query", "name": "orientation", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-study-pgn": {"bodyParam": null, "bodyRequired": false, "id": "lichess-study-pgn", "method": "GET", "params": [{"description": "Eight-character study ID", "in": "query", "name": "studyId", "required": true, "type": "string", "x-example": "1wzY0YmD"}, {"description": "Include [%clk] clock comments; source default true", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include analysis and annotator comments; source default true", "in": "query", "name": "comments", "type": "boolean"}, {"description": "Include non-mainline moves; source default true", "in": "query", "name": "variations", "type": "boolean"}, {"description": "Add an Orientation tag with each chapter's orientation; source default false", "in": "query", "name": "orientation", "type": "boolean"}], "path": "/lichess/study/pgn", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "studyId", "required": true, "type": "string"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "comments", "type": "boolean"}, {"in": "query", "name": "variations", "type": "boolean"}, {"in": "query", "name": "orientation", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-swiss": {"bodyParam": null, "bodyRequired": false, "id": "lichess-swiss", "method": "GET", "params": [{"description": "Eight-character Swiss tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "pGqiVKQx"}], "path": "/lichess/swiss", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-swiss-games": {"bodyParam": null, "bodyRequired": false, "id": "lichess-swiss-games", "method": "GET", "params": [{"description": "Eight-character Swiss tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "pGqiVKQx"}, {"description": "Lichess username whose games are returned", "in": "query", "name": "player", "required": true, "type": "string", "x-example": "cherry-on-top"}, {"description": "Include the moves; source default true", "in": "query", "name": "moves", "type": "boolean"}, {"description": "Include the full PGN in a pgn field; source default false", "in": "query", "name": "pgnInJson", "type": "boolean"}, {"description": "Include the PGN tags in the pgn field; source default true", "in": "query", "name": "tags", "type": "boolean"}, {"description": "Include clock times; source default false", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include analysis evaluations when available; source default false", "in": "query", "name": "evals", "type": "boolean"}, {"description": "Include accuracy percent when available; source default false", "in": "query", "name": "accuracy", "type": "boolean"}, {"description": "Include the opening name; source default false", "in": "query", "name": "opening", "type": "boolean"}, {"description": "Include the middlegame and endgame plies; source default false", "in": "query", "name": "division", "type": "boolean"}], "path": "/lichess/swiss/games", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "player", "required": true, "type": "string"}, {"in": "query", "name": "moves", "type": "boolean"}, {"in": "query", "name": "pgnInJson", "type": "boolean"}, {"in": "query", "name": "tags", "type": "boolean"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "evals", "type": "boolean"}, {"in": "query", "name": "accuracy", "type": "boolean"}, {"in": "query", "name": "opening", "type": "boolean"}, {"in": "query", "name": "division", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-swiss-results": {"bodyParam": null, "bodyRequired": false, "id": "lichess-swiss-results", "method": "GET", "params": [{"description": "Eight-character Swiss tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "pGqiVKQx"}, {"description": "Number of ranked players, 1 through 200; default 100", "in": "query", "name": "nb", "type": "integer"}], "path": "/lichess/swiss/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "nb", "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-swiss-trf": {"bodyParam": null, "bodyRequired": false, "id": "lichess-swiss-trf", "method": "GET", "params": [{"description": "Eight-character Swiss tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "pGqiVKQx"}], "path": "/lichess/swiss/trf", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-tablebase": {"bodyParam": null, "bodyRequired": false, "id": "lichess-tablebase", "method": "GET", "params": [{"description": "Tablebase ruleset", "enum": ["standard", "atomic", "antichess"], "in": "query", "name": "variant", "required": true, "type": "string", "x-example": "standard"}, {"description": "Position in Forsyth-Edwards Notation", "in": "query", "name": "fen", "required": true, "type": "string", "x-example": "8/8/8/8/8/8/1K6/6k1 w - - 0 1"}, {"description": "Standard tablebase distance-to-conversion mode", "enum": ["never", "auxiliary", "always"], "in": "query", "name": "dtc", "type": "string"}], "path": "/lichess/tablebase", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["standard", "atomic", "antichess"], "in": "query", "name": "variant", "required": true, "type": "string"}, {"in": "query", "name": "fen", "required": true, "type": "string"}, {"enum": ["never", "auxiliary", "always"], "in": "query", "name": "dtc", "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-team": {"bodyParam": null, "bodyRequired": false, "id": "lichess-team", "method": "GET", "params": [{"description": "Lichess team ID (slug)", "in": "query", "name": "teamId", "required": true, "type": "string", "x-example": "lichess-swiss"}], "path": "/lichess/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "teamId", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-team-arena": {"bodyParam": null, "bodyRequired": false, "id": "lichess-team-arena", "method": "GET", "params": [{"description": "Lichess team ID (slug)", "in": "query", "name": "teamId", "required": true, "type": "string", "x-example": "zhigalko_sergei-fan-club"}, {"description": "Number of tournaments, 1 through 100; default 100", "in": "query", "name": "max", "type": "integer"}, {"description": "State filter", "enum": ["created", "started", "finished"], "in": "query", "name": "status", "type": "string"}, {"description": "Only tournaments created by this Lichess username", "in": "query", "name": "createdBy", "type": "string"}, {"description": "Only tournaments with exactly this name", "in": "query", "name": "name", "type": "string"}], "path": "/lichess/team/arena", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "teamId", "required": true, "type": "string"}, {"in": "query", "name": "max", "type": "integer"}, {"enum": ["created", "started", "finished"], "in": "query", "name": "status", "type": "string"}, {"in": "query", "name": "createdBy", "type": "string"}, {"in": "query", "name": "name", "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-team-swiss": {"bodyParam": null, "bodyRequired": false, "id": "lichess-team-swiss", "method": "GET", "params": [{"description": "Lichess team ID (slug)", "in": "query", "name": "teamId", "required": true, "type": "string", "x-example": "lichess-swiss"}, {"description": "Number of tournaments 1 through 100; default 100", "in": "query", "name": "max", "type": "integer"}, {"description": "Swiss state filter", "enum": ["created", "started", "finished"], "in": "query", "name": "status", "type": "string"}, {"description": "Only tournaments created by this username", "in": "query", "name": "createdBy", "type": "string"}, {"description": "Only tournaments with exactly this name", "in": "query", "name": "name", "type": "string"}], "path": "/lichess/team/swiss", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "teamId", "required": true, "type": "string"}, {"in": "query", "name": "max", "type": "integer"}, {"enum": ["created", "started", "finished"], "in": "query", "name": "status", "type": "string"}, {"in": "query", "name": "createdBy", "type": "string"}, {"in": "query", "name": "name", "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-teams": {"bodyParam": null, "bodyRequired": false, "id": "lichess-teams", "method": "GET", "params": [{"description": "Source page 1 through 40; default 1. Lichess rejects deeper pages as too old.", "in": "query", "name": "page", "type": "integer"}], "path": "/lichess/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-teams-search": {"bodyParam": null, "bodyRequired": false, "id": "lichess-teams-search", "method": "GET", "params": [{"description": "Team search term", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "chess"}, {"description": "Source page 1 through 40; default 1. Lichess rejects deeper pages as too old.", "in": "query", "name": "page", "type": "integer"}], "path": "/lichess/teams/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-tournament": {"bodyParam": null, "bodyRequired": false, "id": "lichess-tournament", "method": "GET", "params": [{"description": "Eight-character Arena tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "LlQ3wP4M"}, {"description": "Standings page 1 through 200; default 1", "in": "query", "name": "page", "type": "integer"}], "path": "/lichess/tournament", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "lichess-tournament-games": {"bodyParam": null, "bodyRequired": false, "id": "lichess-tournament-games", "method": "GET", "params": [{"description": "Eight-character Arena tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "LlQ3wP4M"}, {"description": "Lichess username whose games are returned", "in": "query", "name": "player", "required": true, "type": "string", "x-example": "Yathevenc"}, {"description": "Include the moves; source default true", "in": "query", "name": "moves", "type": "boolean"}, {"description": "Include the full PGN in a pgn field; source default false", "in": "query", "name": "pgnInJson", "type": "boolean"}, {"description": "Include the PGN tags in the pgn field; source default true", "in": "query", "name": "tags", "type": "boolean"}, {"description": "Include clock times; source default false", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include analysis evaluations when available; source default false", "in": "query", "name": "evals", "type": "boolean"}, {"description": "Include accuracy percent when available; source default false", "in": "query", "name": "accuracy", "type": "boolean"}, {"description": "Include the opening name; source default false", "in": "query", "name": "opening", "type": "boolean"}, {"description": "Include the middlegame and endgame plies; source default false", "in": "query", "name": "division", "type": "boolean"}], "path": "/lichess/tournament/games", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "player", "required": true, "type": "string"}, {"in": "query", "name": "moves", "type": "boolean"}, {"in": "query", "name": "pgnInJson", "type": "boolean"}, {"in": "query", "name": "tags", "type": "boolean"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "evals", "type": "boolean"}, {"in": "query", "name": "accuracy", "type": "boolean"}, {"in": "query", "name": "opening", "type": "boolean"}, {"in": "query", "name": "division", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-tournament-results": {"bodyParam": null, "bodyRequired": false, "id": "lichess-tournament-results", "method": "GET", "params": [{"description": "Eight-character Arena tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "LlQ3wP4M"}, {"description": "Number of ranked players 1 through 200; default 100", "in": "query", "name": "nb", "type": "integer"}, {"description": "Add each player's score sheet; source default false", "in": "query", "name": "sheet", "type": "boolean"}], "path": "/lichess/tournament/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "nb", "type": "integer"}, {"in": "query", "name": "sheet", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-tournament-teams": {"bodyParam": null, "bodyRequired": false, "id": "lichess-tournament-teams", "method": "GET", "params": [{"description": "Eight-character Arena team-battle tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "7QhZeVaC"}], "path": "/lichess/tournament/teams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-tournaments": {"bodyParam": null, "bodyRequired": false, "id": "lichess-tournaments", "method": "GET", "params": [], "path": "/lichess/tournaments", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "lichess-tv-channels": {"bodyParam": null, "bodyRequired": false, "id": "lichess-tv-channels", "method": "GET", "params": [], "path": "/lichess/tv/channels", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "lichess-tv-games": {"bodyParam": null, "bodyRequired": false, "id": "lichess-tv-games", "method": "GET", "params": [{"description": "TV channel key (best is Top Rated)", "enum": ["best", "bot", "blitz", "racingKings", "ultraBullet", "bullet", "classical", "threeCheck", "antichess", "computer", "horde", "rapid", "atomic", "crazyhouse", "chess960", "kingOfTheHill"], "in": "query", "name": "channel", "required": true, "type": "string", "x-example": "blitz"}, {"description": "Number of games, 1 through 30; default 10", "in": "query", "name": "nb", "type": "integer"}, {"description": "Include the moves; source default true", "in": "query", "name": "moves", "type": "boolean"}, {"description": "Include the full PGN in a pgn field; source default false", "in": "query", "name": "pgnInJson", "type": "boolean"}, {"description": "Include the PGN tags in the pgn field; source default true", "in": "query", "name": "tags", "type": "boolean"}, {"description": "Include clock times; source default false", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include the opening name; source default false", "in": "query", "name": "opening", "type": "boolean"}], "path": "/lichess/tv/games", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["best", "bot", "blitz", "racingKings", "ultraBullet", "bullet", "classical", "threeCheck", "antichess", "computer", "horde", "rapid", "atomic", "crazyhouse", "chess960", "kingOfTheHill"], "in": "query", "name": "channel", "required": true, "type": "string"}, {"in": "query", "name": "nb", "type": "integer"}, {"in": "query", "name": "moves", "type": "boolean"}, {"in": "query", "name": "pgnInJson", "type": "boolean"}, {"in": "query", "name": "tags", "type": "boolean"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "opening", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-user": {"bodyParam": null, "bodyRequired": false, "id": "lichess-user", "method": "GET", "params": [{"description": "Lichess username", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "thibault"}, {"description": "Include trophies; source default false", "in": "query", "name": "trophies", "type": "boolean"}, {"description": "Include profile data; source default true", "in": "query", "name": "profile", "type": "boolean"}, {"description": "Include the global rank for each perf; source default false", "in": "query", "name": "rank", "type": "boolean"}], "path": "/lichess/user", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "trophies", "type": "boolean"}, {"in": "query", "name": "profile", "type": "boolean"}, {"in": "query", "name": "rank", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-user-activity": {"bodyParam": null, "bodyRequired": false, "id": "lichess-user-activity", "method": "GET", "params": [{"description": "Lichess username", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "thibault"}], "path": "/lichess/user/activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-user-current-game": {"bodyParam": null, "bodyRequired": false, "id": "lichess-user-current-game", "method": "GET", "params": [{"description": "Lichess username", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "thibault"}, {"description": "Include the moves; source default true", "in": "query", "name": "moves", "type": "boolean"}, {"description": "Include the full PGN in a pgn field; source default false", "in": "query", "name": "pgnInJson", "type": "boolean"}, {"description": "Include the PGN tags in the pgn field; source default true", "in": "query", "name": "tags", "type": "boolean"}, {"description": "Include clock times; source default true", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include analysis evaluations when available; source default true", "in": "query", "name": "evals", "type": "boolean"}, {"description": "Include accuracy percent when available; source default false", "in": "query", "name": "accuracy", "type": "boolean"}, {"description": "Include the opening name; source default true", "in": "query", "name": "opening", "type": "boolean"}, {"description": "Include the middlegame and endgame plies; source default false", "in": "query", "name": "division", "type": "boolean"}, {"description": "Insert textual annotations into the pgn field; source default false", "in": "query", "name": "literate", "type": "boolean"}], "path": "/lichess/user/current-game", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "moves", "type": "boolean"}, {"in": "query", "name": "pgnInJson", "type": "boolean"}, {"in": "query", "name": "tags", "type": "boolean"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "evals", "type": "boolean"}, {"in": "query", "name": "accuracy", "type": "boolean"}, {"in": "query", "name": "opening", "type": "boolean"}, {"in": "query", "name": "division", "type": "boolean"}, {"in": "query", "name": "literate", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-user-games": {"bodyParam": null, "bodyRequired": false, "id": "lichess-user-games", "method": "GET", "params": [{"description": "Lichess username whose games are exported", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "thibault"}, {"description": "Number of games, 1 through 100; default 20", "in": "query", "name": "max", "type": "integer"}, {"description": "Earliest game time as epoch milliseconds, at least 1356998400070", "in": "query", "name": "since", "type": "integer"}, {"description": "Latest game time as epoch milliseconds, at least 1356998400070", "in": "query", "name": "until", "type": "integer"}, {"description": "Only games played against this opponent username", "in": "query", "name": "vs", "type": "string"}, {"description": "true for rated games only, false for casual games only", "in": "query", "name": "rated", "type": "boolean"}, {"description": "One or more comma-separated speeds or variants: ultraBullet, bullet, blitz, rapid, classical, correspondence, chess960, crazyhouse, antichess, atomic, horde, kingOfTheHill, racingKings, threeCheck", "enum": ["ultraBullet", "bullet", "blitz", "rapid", "classical", "correspondence", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck"], "in": "query", "name": "perfType", "type": "string"}, {"description": "Only games the user played as this color", "enum": ["white", "black"], "in": "query", "name": "color", "type": "string"}, {"description": "true for games with a computer analysis only, false for games without", "in": "query", "name": "analysed", "type": "boolean"}, {"description": "Include the moves; source default true", "in": "query", "name": "moves", "type": "boolean"}, {"description": "Include the full PGN in a pgn field of each game; source default false", "in": "query", "name": "pgnInJson", "type": "boolean"}, {"description": "Include the PGN tags in the pgn field; source default true", "in": "query", "name": "tags", "type": "boolean"}, {"description": "Include clock times in a clocks field; source default false", "in": "query", "name": "clocks", "type": "boolean"}, {"description": "Include analysis evaluations in an analysis field when available; source default false", "in": "query", "name": "evals", "type": "boolean"}, {"description": "Include each player's accuracy percent when available; source default false", "in": "query", "name": "accuracy", "type": "boolean"}, {"description": "Include the opening name; source default false", "in": "query", "name": "opening", "type": "boolean"}, {"description": "Include the plies that mark the start of the middlegame and endgame; source default false", "in": "query", "name": "division", "type": "boolean"}, {"description": "Include ongoing games, delayed by 3 to 60 seconds; source default false", "in": "query", "name": "ongoing", "type": "boolean"}, {"description": "Include finished games; false returns ongoing games only; source default true", "in": "query", "name": "finished", "type": "boolean"}, {"description": "Insert textual annotations into the pgn field; source default false", "in": "query", "name": "literate", "type": "boolean"}, {"description": "Include the X-FEN of the last position; source default false", "in": "query", "name": "lastFen", "type": "boolean"}, {"description": "Sort order; the source default is dateDesc", "enum": ["dateAsc", "dateDesc"], "in": "query", "name": "sort", "type": "string"}], "path": "/lichess/user/games", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "max", "type": "integer"}, {"in": "query", "name": "since", "type": "integer"}, {"in": "query", "name": "until", "type": "integer"}, {"in": "query", "name": "vs", "type": "string"}, {"in": "query", "name": "rated", "type": "boolean"}, {"enum": ["ultraBullet", "bullet", "blitz", "rapid", "classical", "correspondence", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck"], "in": "query", "name": "perfType", "type": "string"}, {"enum": ["white", "black"], "in": "query", "name": "color", "type": "string"}, {"in": "query", "name": "analysed", "type": "boolean"}, {"in": "query", "name": "moves", "type": "boolean"}, {"in": "query", "name": "pgnInJson", "type": "boolean"}, {"in": "query", "name": "tags", "type": "boolean"}, {"in": "query", "name": "clocks", "type": "boolean"}, {"in": "query", "name": "evals", "type": "boolean"}, {"in": "query", "name": "accuracy", "type": "boolean"}, {"in": "query", "name": "opening", "type": "boolean"}, {"in": "query", "name": "division", "type": "boolean"}, {"in": "query", "name": "ongoing", "type": "boolean"}, {"in": "query", "name": "finished", "type": "boolean"}, {"in": "query", "name": "literate", "type": "boolean"}, {"in": "query", "name": "lastFen", "type": "boolean"}, {"enum": ["dateAsc", "dateDesc"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-user-perf": {"bodyParam": null, "bodyRequired": false, "id": "lichess-user-perf", "method": "GET", "params": [{"description": "Lichess username", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "thibault"}, {"description": "Perf type", "enum": ["ultraBullet", "bullet", "blitz", "rapid", "classical", "correspondence", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck"], "in": "query", "name": "perf", "required": true, "type": "string", "x-example": "blitz"}], "path": "/lichess/user/perf", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"enum": ["ultraBullet", "bullet", "blitz", "rapid", "classical", "correspondence", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck"], "in": "query", "name": "perf", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-user-rating-history": {"bodyParam": null, "bodyRequired": false, "id": "lichess-user-rating-history", "method": "GET", "params": [{"description": "Lichess username", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "thibault"}], "path": "/lichess/user/rating-history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-user-tournaments-created": {"bodyParam": null, "bodyRequired": false, "id": "lichess-user-tournaments-created", "method": "GET", "params": [{"description": "Lichess username who created the tournaments", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "thibault"}, {"description": "Number of tournaments, 1 through 100; default 20", "in": "query", "name": "nb", "type": "integer"}, {"description": "One or more comma-separated states: created, started, finished", "enum": ["created", "started", "finished"], "in": "query", "name": "status", "type": "string"}], "path": "/lichess/user/tournaments/created", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "nb", "type": "integer"}, {"enum": ["created", "started", "finished"], "in": "query", "name": "status", "type": "string"}], "security": ["ApiKeyAuth"]}, "lichess-user-tournaments-played": {"bodyParam": null, "bodyRequired": false, "id": "lichess-user-tournaments-played", "method": "GET", "params": [{"description": "Lichess username who played the tournaments", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "thibault"}, {"description": "Number of tournaments, 1 through 100; default 20", "in": "query", "name": "nb", "type": "integer"}, {"description": "Include the player's performance rating; source default false", "in": "query", "name": "performance", "type": "boolean"}], "path": "/lichess/user/tournaments/played", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "nb", "type": "integer"}, {"in": "query", "name": "performance", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-users-status": {"bodyParam": null, "bodyRequired": false, "id": "lichess-users-status", "method": "GET", "params": [{"description": "Comma-separated Lichess usernames, 1 through 100", "in": "query", "name": "ids", "required": true, "type": "string", "x-example": "thibault,DrNykterstein"}, {"description": "Also return the network signal 1 to 4; source default false", "in": "query", "name": "withSignal", "type": "boolean"}, {"description": "Also return the playing game ID as playingId; source default false", "in": "query", "name": "withGameIds", "type": "boolean"}, {"description": "Also return the playing game's id, time control and variant in a playing field; disables withGameIds; source default false", "in": "query", "name": "withGameMetas", "type": "boolean"}], "path": "/lichess/users/status", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ids", "required": true, "type": "string"}, {"in": "query", "name": "withSignal", "type": "boolean"}, {"in": "query", "name": "withGameIds", "type": "boolean"}, {"in": "query", "name": "withGameMetas", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "lichess-version": {"bodyParam": null, "bodyRequired": false, "id": "lichess-version", "method": "GET", "params": [], "path": "/lichess/version", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-lichess-php/0.3.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function broadcast(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcast", $params, $responseType);
    }
    public function broadcast_pgn(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcast-pgn", $params, $responseType);
    }
    public function broadcast_player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcast-player", $params, $responseType);
    }
    public function broadcast_players(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcast-players", $params, $responseType);
    }
    public function broadcast_round(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcast-round", $params, $responseType);
    }
    public function broadcast_round_pgn(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcast-round-pgn", $params, $responseType);
    }
    public function broadcast_teams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcast-teams", $params, $responseType);
    }
    public function broadcasts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcasts", $params, $responseType);
    }
    public function broadcasts_by_user(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcasts-by-user", $params, $responseType);
    }
    public function broadcasts_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcasts-search", $params, $responseType);
    }
    public function broadcasts_top(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-broadcasts-top", $params, $responseType);
    }
    public function cloud_eval(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-cloud-eval", $params, $responseType);
    }
    public function crosstable(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-crosstable", $params, $responseType);
    }
    public function enums(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-enums", $params, $responseType);
    }
    public function fide_player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-fide-player", $params, $responseType);
    }
    public function fide_ratings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-fide-ratings", $params, $responseType);
    }
    public function fide_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-fide-search", $params, $responseType);
    }
    public function game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-game", $params, $responseType);
    }
    public function leaderboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-leaderboard", $params, $responseType);
    }
    public function leaderboards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-leaderboards", $params, $responseType);
    }
    public function opening_masters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-opening-masters", $params, $responseType);
    }
    public function player_autocomplete(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-player-autocomplete", $params, $responseType);
    }
    public function puzzle(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-puzzle", $params, $responseType);
    }
    public function puzzle_batch(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-puzzle-batch", $params, $responseType);
    }
    public function puzzle_daily(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-puzzle-daily", $params, $responseType);
    }
    public function puzzle_many(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-puzzle-many", $params, $responseType);
    }
    public function puzzle_next(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-puzzle-next", $params, $responseType);
    }
    public function puzzle_themes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-puzzle-themes", $params, $responseType);
    }
    public function simuls(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-simuls", $params, $responseType);
    }
    public function streamers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-streamers", $params, $responseType);
    }
    public function studies(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-studies", $params, $responseType);
    }
    public function study_chapter_pgn(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-study-chapter-pgn", $params, $responseType);
    }
    public function study_pgn(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-study-pgn", $params, $responseType);
    }
    public function swiss(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-swiss", $params, $responseType);
    }
    public function swiss_games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-swiss-games", $params, $responseType);
    }
    public function swiss_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-swiss-results", $params, $responseType);
    }
    public function swiss_trf(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-swiss-trf", $params, $responseType);
    }
    public function tablebase(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-tablebase", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-team", $params, $responseType);
    }
    public function team_arena(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-team-arena", $params, $responseType);
    }
    public function team_swiss(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-team-swiss", $params, $responseType);
    }
    public function teams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-teams", $params, $responseType);
    }
    public function teams_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-teams-search", $params, $responseType);
    }
    public function tournament(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-tournament", $params, $responseType);
    }
    public function tournament_games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-tournament-games", $params, $responseType);
    }
    public function tournament_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-tournament-results", $params, $responseType);
    }
    public function tournament_teams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-tournament-teams", $params, $responseType);
    }
    public function tournaments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-tournaments", $params, $responseType);
    }
    public function tv_channels(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-tv-channels", $params, $responseType);
    }
    public function tv_games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-tv-games", $params, $responseType);
    }
    public function user(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-user", $params, $responseType);
    }
    public function user_activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-user-activity", $params, $responseType);
    }
    public function user_current_game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-user-current-game", $params, $responseType);
    }
    public function user_games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-user-games", $params, $responseType);
    }
    public function user_perf(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-user-perf", $params, $responseType);
    }
    public function user_rating_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-user-rating-history", $params, $responseType);
    }
    public function user_tournaments_created(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-user-tournaments-created", $params, $responseType);
    }
    public function user_tournaments_played(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-user-tournaments-played", $params, $responseType);
    }
    public function users_status(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-users-status", $params, $responseType);
    }
    public function version(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("lichess-version", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}

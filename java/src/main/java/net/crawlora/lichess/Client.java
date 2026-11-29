package net.crawlora.lichess;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Lichess endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 60;
    public static final List<String> OPERATION_IDS = List.of(
            "lichess-broadcast",
            "lichess-broadcast-pgn",
            "lichess-broadcast-player",
            "lichess-broadcast-players",
            "lichess-broadcast-round",
            "lichess-broadcast-round-pgn",
            "lichess-broadcast-teams",
            "lichess-broadcasts",
            "lichess-broadcasts-by-user",
            "lichess-broadcasts-search",
            "lichess-broadcasts-top",
            "lichess-cloud-eval",
            "lichess-crosstable",
            "lichess-enums",
            "lichess-fide-player",
            "lichess-fide-ratings",
            "lichess-fide-search",
            "lichess-game",
            "lichess-leaderboard",
            "lichess-leaderboards",
            "lichess-opening-masters",
            "lichess-player-autocomplete",
            "lichess-puzzle",
            "lichess-puzzle-batch",
            "lichess-puzzle-daily",
            "lichess-puzzle-many",
            "lichess-puzzle-next",
            "lichess-puzzle-themes",
            "lichess-simuls",
            "lichess-streamers",
            "lichess-studies",
            "lichess-study-chapter-pgn",
            "lichess-study-pgn",
            "lichess-swiss",
            "lichess-swiss-games",
            "lichess-swiss-results",
            "lichess-swiss-trf",
            "lichess-tablebase",
            "lichess-team",
            "lichess-team-arena",
            "lichess-team-swiss",
            "lichess-teams",
            "lichess-teams-search",
            "lichess-tournament",
            "lichess-tournament-games",
            "lichess-tournament-results",
            "lichess-tournament-teams",
            "lichess-tournaments",
            "lichess-tv-channels",
            "lichess-tv-games",
            "lichess-user",
            "lichess-user-activity",
            "lichess-user-current-game",
            "lichess-user-games",
            "lichess-user-perf",
            "lichess-user-rating-history",
            "lichess-user-tournaments-created",
            "lichess-user-tournaments-played",
            "lichess-users-status",
            "lichess-version"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("lichess-broadcast", new Operation("lichess-broadcast", "GET", "/lichess/broadcast", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcast-pgn", new Operation("lichess-broadcast-pgn", "GET", "/lichess/broadcast/pgn", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("comments", new Param("comments", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcast-player", new Operation("lichess-broadcast-player", "GET", "/lichess/broadcast/player", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("playerId", new Param("playerId", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcast-players", new Operation("lichess-broadcast-players", "GET", "/lichess/broadcast/players", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcast-round", new Operation("lichess-broadcast-round", "GET", "/lichess/broadcast/round", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcast-round-pgn", new Operation("lichess-broadcast-round-pgn", "GET", "/lichess/broadcast/round/pgn", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("comments", new Param("comments", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcast-teams", new Operation("lichess-broadcast-teams", "GET", "/lichess/broadcast/teams", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcasts", new Operation("lichess-broadcasts", "GET", "/lichess/broadcasts", Map.ofEntries(Map.entry("nb", new Param("nb", "query", false, "integer", List.of(), "csv")), Map.entry("live", new Param("live", "query", false, "boolean", List.of(), "csv")), Map.entry("html", new Param("html", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcasts-by-user", new Operation("lichess-broadcasts-by-user", "GET", "/lichess/broadcasts/by-user", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcasts-search", new Operation("lichess-broadcasts-search", "GET", "/lichess/broadcasts/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-broadcasts-top", new Operation("lichess-broadcasts-top", "GET", "/lichess/broadcasts/top", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-cloud-eval", new Operation("lichess-cloud-eval", "GET", "/lichess/cloud-eval", Map.ofEntries(Map.entry("fen", new Param("fen", "query", true, "string", List.of(), "csv")), Map.entry("multiPv", new Param("multiPv", "query", false, "integer", List.of(), "csv")), Map.entry("variant", new Param("variant", "query", false, "string", List.of("standard", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck", "fromPosition"), "csv"))), List.of("application/json")));
        operations.put("lichess-crosstable", new Operation("lichess-crosstable", "GET", "/lichess/crosstable", Map.ofEntries(Map.entry("user1", new Param("user1", "query", true, "string", List.of(), "csv")), Map.entry("user2", new Param("user2", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-enums", new Operation("lichess-enums", "GET", "/lichess/enums", Map.of(), List.of("application/json")));
        operations.put("lichess-fide-player", new Operation("lichess-fide-player", "GET", "/lichess/fide/player", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-fide-ratings", new Operation("lichess-fide-ratings", "GET", "/lichess/fide/ratings", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-fide-search", new Operation("lichess-fide-search", "GET", "/lichess/fide/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-game", new Operation("lichess-game", "GET", "/lichess/game", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("moves", new Param("moves", "query", false, "boolean", List.of(), "csv")), Map.entry("pgnInJson", new Param("pgnInJson", "query", false, "boolean", List.of(), "csv")), Map.entry("tags", new Param("tags", "query", false, "boolean", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("evals", new Param("evals", "query", false, "boolean", List.of(), "csv")), Map.entry("accuracy", new Param("accuracy", "query", false, "boolean", List.of(), "csv")), Map.entry("opening", new Param("opening", "query", false, "boolean", List.of(), "csv")), Map.entry("division", new Param("division", "query", false, "boolean", List.of(), "csv")), Map.entry("literate", new Param("literate", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-leaderboard", new Operation("lichess-leaderboard", "GET", "/lichess/leaderboard", Map.ofEntries(Map.entry("perfType", new Param("perfType", "query", true, "string", List.of("ultraBullet", "bullet", "blitz", "rapid", "classical", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck"), "csv")), Map.entry("nb", new Param("nb", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-leaderboards", new Operation("lichess-leaderboards", "GET", "/lichess/leaderboards", Map.of(), List.of("application/json")));
        operations.put("lichess-opening-masters", new Operation("lichess-opening-masters", "GET", "/lichess/opening-explorer/masters", Map.ofEntries(Map.entry("fen", new Param("fen", "query", false, "string", List.of(), "csv")), Map.entry("play", new Param("play", "query", false, "string", List.of(), "csv")), Map.entry("since", new Param("since", "query", false, "string", List.of(), "csv")), Map.entry("until", new Param("until", "query", false, "string", List.of(), "csv")), Map.entry("moves", new Param("moves", "query", false, "integer", List.of(), "csv")), Map.entry("topGames", new Param("topGames", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-player-autocomplete", new Operation("lichess-player-autocomplete", "GET", "/lichess/player/autocomplete", Map.ofEntries(Map.entry("term", new Param("term", "query", true, "string", List.of(), "csv")), Map.entry("object", new Param("object", "query", false, "boolean", List.of(), "csv")), Map.entry("names", new Param("names", "query", false, "boolean", List.of(), "csv")), Map.entry("team", new Param("team", "query", false, "string", List.of(), "csv")), Map.entry("tour", new Param("tour", "query", false, "string", List.of(), "csv")), Map.entry("swiss", new Param("swiss", "query", false, "string", List.of(), "csv")), Map.entry("teacher", new Param("teacher", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-puzzle", new Operation("lichess-puzzle", "GET", "/lichess/puzzle", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-puzzle-batch", new Operation("lichess-puzzle-batch", "GET", "/lichess/puzzle/batch", Map.ofEntries(Map.entry("angle", new Param("angle", "query", true, "string", List.of(), "csv")), Map.entry("difficulty", new Param("difficulty", "query", false, "string", List.of("easiest", "easier", "normal", "harder", "hardest"), "csv")), Map.entry("nb", new Param("nb", "query", false, "integer", List.of(), "csv")), Map.entry("color", new Param("color", "query", false, "string", List.of("white", "black"), "csv"))), List.of("application/json")));
        operations.put("lichess-puzzle-daily", new Operation("lichess-puzzle-daily", "GET", "/lichess/puzzle/daily", Map.of(), List.of("application/json")));
        operations.put("lichess-puzzle-many", new Operation("lichess-puzzle-many", "GET", "/lichess/puzzle/many", Map.ofEntries(Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-puzzle-next", new Operation("lichess-puzzle-next", "GET", "/lichess/puzzle/next", Map.ofEntries(Map.entry("angle", new Param("angle", "query", false, "string", List.of(), "csv")), Map.entry("difficulty", new Param("difficulty", "query", false, "string", List.of("easiest", "easier", "normal", "harder", "hardest"), "csv")), Map.entry("color", new Param("color", "query", false, "string", List.of("white", "black"), "csv"))), List.of("application/json")));
        operations.put("lichess-puzzle-themes", new Operation("lichess-puzzle-themes", "GET", "/lichess/puzzle/themes", Map.of(), List.of("application/json")));
        operations.put("lichess-simuls", new Operation("lichess-simuls", "GET", "/lichess/simuls", Map.of(), List.of("application/json")));
        operations.put("lichess-streamers", new Operation("lichess-streamers", "GET", "/lichess/streamers", Map.of(), List.of("application/json")));
        operations.put("lichess-studies", new Operation("lichess-studies", "GET", "/lichess/studies", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv")), Map.entry("topics", new Param("topics", "query", false, "boolean", List.of(), "csv")), Map.entry("max", new Param("max", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-study-chapter-pgn", new Operation("lichess-study-chapter-pgn", "GET", "/lichess/study/chapter/pgn", Map.ofEntries(Map.entry("studyId", new Param("studyId", "query", true, "string", List.of(), "csv")), Map.entry("chapterId", new Param("chapterId", "query", true, "string", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("comments", new Param("comments", "query", false, "boolean", List.of(), "csv")), Map.entry("variations", new Param("variations", "query", false, "boolean", List.of(), "csv")), Map.entry("orientation", new Param("orientation", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-study-pgn", new Operation("lichess-study-pgn", "GET", "/lichess/study/pgn", Map.ofEntries(Map.entry("studyId", new Param("studyId", "query", true, "string", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("comments", new Param("comments", "query", false, "boolean", List.of(), "csv")), Map.entry("variations", new Param("variations", "query", false, "boolean", List.of(), "csv")), Map.entry("orientation", new Param("orientation", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-swiss", new Operation("lichess-swiss", "GET", "/lichess/swiss", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-swiss-games", new Operation("lichess-swiss-games", "GET", "/lichess/swiss/games", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("player", new Param("player", "query", true, "string", List.of(), "csv")), Map.entry("moves", new Param("moves", "query", false, "boolean", List.of(), "csv")), Map.entry("pgnInJson", new Param("pgnInJson", "query", false, "boolean", List.of(), "csv")), Map.entry("tags", new Param("tags", "query", false, "boolean", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("evals", new Param("evals", "query", false, "boolean", List.of(), "csv")), Map.entry("accuracy", new Param("accuracy", "query", false, "boolean", List.of(), "csv")), Map.entry("opening", new Param("opening", "query", false, "boolean", List.of(), "csv")), Map.entry("division", new Param("division", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-swiss-results", new Operation("lichess-swiss-results", "GET", "/lichess/swiss/results", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("nb", new Param("nb", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-swiss-trf", new Operation("lichess-swiss-trf", "GET", "/lichess/swiss/trf", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-tablebase", new Operation("lichess-tablebase", "GET", "/lichess/tablebase", Map.ofEntries(Map.entry("variant", new Param("variant", "query", true, "string", List.of("standard", "atomic", "antichess"), "csv")), Map.entry("fen", new Param("fen", "query", true, "string", List.of(), "csv")), Map.entry("dtc", new Param("dtc", "query", false, "string", List.of("never", "auxiliary", "always"), "csv"))), List.of("application/json")));
        operations.put("lichess-team", new Operation("lichess-team", "GET", "/lichess/team", Map.ofEntries(Map.entry("teamId", new Param("teamId", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-team-arena", new Operation("lichess-team-arena", "GET", "/lichess/team/arena", Map.ofEntries(Map.entry("teamId", new Param("teamId", "query", true, "string", List.of(), "csv")), Map.entry("max", new Param("max", "query", false, "integer", List.of(), "csv")), Map.entry("status", new Param("status", "query", false, "string", List.of("created", "started", "finished"), "csv")), Map.entry("createdBy", new Param("createdBy", "query", false, "string", List.of(), "csv")), Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-team-swiss", new Operation("lichess-team-swiss", "GET", "/lichess/team/swiss", Map.ofEntries(Map.entry("teamId", new Param("teamId", "query", true, "string", List.of(), "csv")), Map.entry("max", new Param("max", "query", false, "integer", List.of(), "csv")), Map.entry("status", new Param("status", "query", false, "string", List.of("created", "started", "finished"), "csv")), Map.entry("createdBy", new Param("createdBy", "query", false, "string", List.of(), "csv")), Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-teams", new Operation("lichess-teams", "GET", "/lichess/teams", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-teams-search", new Operation("lichess-teams-search", "GET", "/lichess/teams/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-tournament", new Operation("lichess-tournament", "GET", "/lichess/tournament", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-tournament-games", new Operation("lichess-tournament-games", "GET", "/lichess/tournament/games", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("player", new Param("player", "query", true, "string", List.of(), "csv")), Map.entry("moves", new Param("moves", "query", false, "boolean", List.of(), "csv")), Map.entry("pgnInJson", new Param("pgnInJson", "query", false, "boolean", List.of(), "csv")), Map.entry("tags", new Param("tags", "query", false, "boolean", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("evals", new Param("evals", "query", false, "boolean", List.of(), "csv")), Map.entry("accuracy", new Param("accuracy", "query", false, "boolean", List.of(), "csv")), Map.entry("opening", new Param("opening", "query", false, "boolean", List.of(), "csv")), Map.entry("division", new Param("division", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-tournament-results", new Operation("lichess-tournament-results", "GET", "/lichess/tournament/results", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("nb", new Param("nb", "query", false, "integer", List.of(), "csv")), Map.entry("sheet", new Param("sheet", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-tournament-teams", new Operation("lichess-tournament-teams", "GET", "/lichess/tournament/teams", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-tournaments", new Operation("lichess-tournaments", "GET", "/lichess/tournaments", Map.of(), List.of("application/json")));
        operations.put("lichess-tv-channels", new Operation("lichess-tv-channels", "GET", "/lichess/tv/channels", Map.of(), List.of("application/json")));
        operations.put("lichess-tv-games", new Operation("lichess-tv-games", "GET", "/lichess/tv/games", Map.ofEntries(Map.entry("channel", new Param("channel", "query", true, "string", List.of("best", "bot", "blitz", "racingKings", "ultraBullet", "bullet", "classical", "threeCheck", "antichess", "computer", "horde", "rapid", "atomic", "crazyhouse", "chess960", "kingOfTheHill"), "csv")), Map.entry("nb", new Param("nb", "query", false, "integer", List.of(), "csv")), Map.entry("moves", new Param("moves", "query", false, "boolean", List.of(), "csv")), Map.entry("pgnInJson", new Param("pgnInJson", "query", false, "boolean", List.of(), "csv")), Map.entry("tags", new Param("tags", "query", false, "boolean", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("opening", new Param("opening", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-user", new Operation("lichess-user", "GET", "/lichess/user", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv")), Map.entry("trophies", new Param("trophies", "query", false, "boolean", List.of(), "csv")), Map.entry("profile", new Param("profile", "query", false, "boolean", List.of(), "csv")), Map.entry("rank", new Param("rank", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-user-activity", new Operation("lichess-user-activity", "GET", "/lichess/user/activity", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-user-current-game", new Operation("lichess-user-current-game", "GET", "/lichess/user/current-game", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv")), Map.entry("moves", new Param("moves", "query", false, "boolean", List.of(), "csv")), Map.entry("pgnInJson", new Param("pgnInJson", "query", false, "boolean", List.of(), "csv")), Map.entry("tags", new Param("tags", "query", false, "boolean", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("evals", new Param("evals", "query", false, "boolean", List.of(), "csv")), Map.entry("accuracy", new Param("accuracy", "query", false, "boolean", List.of(), "csv")), Map.entry("opening", new Param("opening", "query", false, "boolean", List.of(), "csv")), Map.entry("division", new Param("division", "query", false, "boolean", List.of(), "csv")), Map.entry("literate", new Param("literate", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-user-games", new Operation("lichess-user-games", "GET", "/lichess/user/games", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv")), Map.entry("max", new Param("max", "query", false, "integer", List.of(), "csv")), Map.entry("since", new Param("since", "query", false, "integer", List.of(), "csv")), Map.entry("until", new Param("until", "query", false, "integer", List.of(), "csv")), Map.entry("vs", new Param("vs", "query", false, "string", List.of(), "csv")), Map.entry("rated", new Param("rated", "query", false, "boolean", List.of(), "csv")), Map.entry("perfType", new Param("perfType", "query", false, "string", List.of("ultraBullet", "bullet", "blitz", "rapid", "classical", "correspondence", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck"), "csv")), Map.entry("color", new Param("color", "query", false, "string", List.of("white", "black"), "csv")), Map.entry("analysed", new Param("analysed", "query", false, "boolean", List.of(), "csv")), Map.entry("moves", new Param("moves", "query", false, "boolean", List.of(), "csv")), Map.entry("pgnInJson", new Param("pgnInJson", "query", false, "boolean", List.of(), "csv")), Map.entry("tags", new Param("tags", "query", false, "boolean", List.of(), "csv")), Map.entry("clocks", new Param("clocks", "query", false, "boolean", List.of(), "csv")), Map.entry("evals", new Param("evals", "query", false, "boolean", List.of(), "csv")), Map.entry("accuracy", new Param("accuracy", "query", false, "boolean", List.of(), "csv")), Map.entry("opening", new Param("opening", "query", false, "boolean", List.of(), "csv")), Map.entry("division", new Param("division", "query", false, "boolean", List.of(), "csv")), Map.entry("ongoing", new Param("ongoing", "query", false, "boolean", List.of(), "csv")), Map.entry("finished", new Param("finished", "query", false, "boolean", List.of(), "csv")), Map.entry("literate", new Param("literate", "query", false, "boolean", List.of(), "csv")), Map.entry("lastFen", new Param("lastFen", "query", false, "boolean", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("dateAsc", "dateDesc"), "csv"))), List.of("application/json")));
        operations.put("lichess-user-perf", new Operation("lichess-user-perf", "GET", "/lichess/user/perf", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv")), Map.entry("perf", new Param("perf", "query", true, "string", List.of("ultraBullet", "bullet", "blitz", "rapid", "classical", "correspondence", "chess960", "crazyhouse", "antichess", "atomic", "horde", "kingOfTheHill", "racingKings", "threeCheck"), "csv"))), List.of("application/json")));
        operations.put("lichess-user-rating-history", new Operation("lichess-user-rating-history", "GET", "/lichess/user/rating-history", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-user-tournaments-created", new Operation("lichess-user-tournaments-created", "GET", "/lichess/user/tournaments/created", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv")), Map.entry("nb", new Param("nb", "query", false, "integer", List.of(), "csv")), Map.entry("status", new Param("status", "query", false, "string", List.of("created", "started", "finished"), "csv"))), List.of("application/json")));
        operations.put("lichess-user-tournaments-played", new Operation("lichess-user-tournaments-played", "GET", "/lichess/user/tournaments/played", Map.ofEntries(Map.entry("username", new Param("username", "query", true, "string", List.of(), "csv")), Map.entry("nb", new Param("nb", "query", false, "integer", List.of(), "csv")), Map.entry("performance", new Param("performance", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-users-status", new Operation("lichess-users-status", "GET", "/lichess/users/status", Map.ofEntries(Map.entry("ids", new Param("ids", "query", true, "string", List.of(), "csv")), Map.entry("withSignal", new Param("withSignal", "query", false, "boolean", List.of(), "csv")), Map.entry("withGameIds", new Param("withGameIds", "query", false, "boolean", List.of(), "csv")), Map.entry("withGameMetas", new Param("withGameMetas", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("lichess-version", new Operation("lichess-version", "GET", "/lichess/version", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Lichess operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object broadcast(Map<String, ?> params) { return request("lichess-broadcast", params); }
    public Object broadcastPgn(Map<String, ?> params) { return request("lichess-broadcast-pgn", params); }
    public Object broadcastPlayer(Map<String, ?> params) { return request("lichess-broadcast-player", params); }
    public Object broadcastPlayers(Map<String, ?> params) { return request("lichess-broadcast-players", params); }
    public Object broadcastRound(Map<String, ?> params) { return request("lichess-broadcast-round", params); }
    public Object broadcastRoundPgn(Map<String, ?> params) { return request("lichess-broadcast-round-pgn", params); }
    public Object broadcastTeams(Map<String, ?> params) { return request("lichess-broadcast-teams", params); }
    public Object broadcasts(Map<String, ?> params) { return request("lichess-broadcasts", params); }
    public Object broadcastsByUser(Map<String, ?> params) { return request("lichess-broadcasts-by-user", params); }
    public Object broadcastsSearch(Map<String, ?> params) { return request("lichess-broadcasts-search", params); }
    public Object broadcastsTop(Map<String, ?> params) { return request("lichess-broadcasts-top", params); }
    public Object cloudEval(Map<String, ?> params) { return request("lichess-cloud-eval", params); }
    public Object crosstable(Map<String, ?> params) { return request("lichess-crosstable", params); }
    public Object enums(Map<String, ?> params) { return request("lichess-enums", params); }
    public Object fidePlayer(Map<String, ?> params) { return request("lichess-fide-player", params); }
    public Object fideRatings(Map<String, ?> params) { return request("lichess-fide-ratings", params); }
    public Object fideSearch(Map<String, ?> params) { return request("lichess-fide-search", params); }
    public Object game(Map<String, ?> params) { return request("lichess-game", params); }
    public Object leaderboard(Map<String, ?> params) { return request("lichess-leaderboard", params); }
    public Object leaderboards(Map<String, ?> params) { return request("lichess-leaderboards", params); }
    public Object openingMasters(Map<String, ?> params) { return request("lichess-opening-masters", params); }
    public Object playerAutocomplete(Map<String, ?> params) { return request("lichess-player-autocomplete", params); }
    public Object puzzle(Map<String, ?> params) { return request("lichess-puzzle", params); }
    public Object puzzleBatch(Map<String, ?> params) { return request("lichess-puzzle-batch", params); }
    public Object puzzleDaily(Map<String, ?> params) { return request("lichess-puzzle-daily", params); }
    public Object puzzleMany(Map<String, ?> params) { return request("lichess-puzzle-many", params); }
    public Object puzzleNext(Map<String, ?> params) { return request("lichess-puzzle-next", params); }
    public Object puzzleThemes(Map<String, ?> params) { return request("lichess-puzzle-themes", params); }
    public Object simuls(Map<String, ?> params) { return request("lichess-simuls", params); }
    public Object streamers(Map<String, ?> params) { return request("lichess-streamers", params); }
    public Object studies(Map<String, ?> params) { return request("lichess-studies", params); }
    public Object studyChapterPgn(Map<String, ?> params) { return request("lichess-study-chapter-pgn", params); }
    public Object studyPgn(Map<String, ?> params) { return request("lichess-study-pgn", params); }
    public Object swiss(Map<String, ?> params) { return request("lichess-swiss", params); }
    public Object swissGames(Map<String, ?> params) { return request("lichess-swiss-games", params); }
    public Object swissResults(Map<String, ?> params) { return request("lichess-swiss-results", params); }
    public Object swissTrf(Map<String, ?> params) { return request("lichess-swiss-trf", params); }
    public Object tablebase(Map<String, ?> params) { return request("lichess-tablebase", params); }
    public Object team(Map<String, ?> params) { return request("lichess-team", params); }
    public Object teamArena(Map<String, ?> params) { return request("lichess-team-arena", params); }
    public Object teamSwiss(Map<String, ?> params) { return request("lichess-team-swiss", params); }
    public Object teams(Map<String, ?> params) { return request("lichess-teams", params); }
    public Object teamsSearch(Map<String, ?> params) { return request("lichess-teams-search", params); }
    public Object tournament(Map<String, ?> params) { return request("lichess-tournament", params); }
    public Object tournamentGames(Map<String, ?> params) { return request("lichess-tournament-games", params); }
    public Object tournamentResults(Map<String, ?> params) { return request("lichess-tournament-results", params); }
    public Object tournamentTeams(Map<String, ?> params) { return request("lichess-tournament-teams", params); }
    public Object tournaments(Map<String, ?> params) { return request("lichess-tournaments", params); }
    public Object tvChannels(Map<String, ?> params) { return request("lichess-tv-channels", params); }
    public Object tvGames(Map<String, ?> params) { return request("lichess-tv-games", params); }
    public Object user(Map<String, ?> params) { return request("lichess-user", params); }
    public Object userActivity(Map<String, ?> params) { return request("lichess-user-activity", params); }
    public Object userCurrentGame(Map<String, ?> params) { return request("lichess-user-current-game", params); }
    public Object userGames(Map<String, ?> params) { return request("lichess-user-games", params); }
    public Object userPerf(Map<String, ?> params) { return request("lichess-user-perf", params); }
    public Object userRatingHistory(Map<String, ?> params) { return request("lichess-user-rating-history", params); }
    public Object userTournamentsCreated(Map<String, ?> params) { return request("lichess-user-tournaments-created", params); }
    public Object userTournamentsPlayed(Map<String, ?> params) { return request("lichess-user-tournaments-played", params); }
    public Object usersStatus(Map<String, ?> params) { return request("lichess-users-status", params); }
    public Object version(Map<String, ?> params) { return request("lichess-version", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}

# Lichess API endpoint reference and client usage

This reference lists all 60 public Lichess API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/lichess`, `crawlora-lichess`, and `crawlora-lichess` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Lichess locally; Crawlora is independent from and not endorsed by Lichess or its owners.

The package tracks the public API contract revision `sha256:720f411372d9e033419e2cb35c4ae507b28059a45005f444644d46c721fadd89` bundled with release `0.3.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `lichess`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `broadcast` | `broadcast` | `lichess.broadcast` | `GET /lichess/broadcast` | `id` (query, required) | Get a Lichess broadcast tournament |
| `broadcastPgn` | `broadcast_pgn` | `lichess.broadcast_pgn` | `GET /lichess/broadcast/pgn` | `id` (query, required), `clocks` (query, optional), `comments` (query, optional) | Export all rounds of a Lichess broadcast as PGN |
| `broadcastPlayer` | `broadcast_player` | `lichess.broadcast_player` | `GET /lichess/broadcast/player` | `id` (query, required), `playerId` (query, required) | Get one player of a Lichess broadcast |
| `broadcastPlayers` | `broadcast_players` | `lichess.broadcast_players` | `GET /lichess/broadcast/players` | `id` (query, required) | List the players of a Lichess broadcast |
| `broadcastRound` | `broadcast_round` | `lichess.broadcast_round` | `GET /lichess/broadcast/round` | `id` (query, required) | Get a Lichess broadcast round |
| `broadcastRoundPgn` | `broadcast_round_pgn` | `lichess.broadcast_round_pgn` | `GET /lichess/broadcast/round/pgn` | `id` (query, required), `clocks` (query, optional), `comments` (query, optional) | Export a Lichess broadcast round as PGN |
| `broadcasts` | `broadcasts` | `lichess.broadcasts` | `GET /lichess/broadcasts` | `nb` (query, optional), `live` (query, optional), `html` (query, optional) | List official Lichess broadcasts |
| `broadcastsByUser` | `broadcasts_by_user` | `lichess.broadcasts_by_user` | `GET /lichess/broadcasts/by-user` | `username` (query, required), `page` (query, optional) | List the Lichess broadcasts created by a user |
| `broadcastsSearch` | `broadcasts_search` | `lichess.broadcasts_search` | `GET /lichess/broadcasts/search` | `q` (query, required), `page` (query, optional) | Search Lichess broadcasts |
| `broadcastsTop` | `broadcasts_top` | `lichess.broadcasts_top` | `GET /lichess/broadcasts/top` | `page` (query, optional) | List top Lichess broadcasts |
| `broadcastTeams` | `broadcast_teams` | `lichess.broadcast_teams` | `GET /lichess/broadcast/teams` | `id` (query, required) | Get the team standings of a Lichess broadcast |
| `cloudEval` | `cloud_eval` | `lichess.cloud_eval` | `GET /lichess/cloud-eval` | `fen` (query, required), `multiPv` (query, optional), `variant` (query, optional; values: `standard`, `chess960`, `crazyhouse`, `antichess`, `atomic`, `horde`, `kingOfTheHill`, `racingKings`, `threeCheck`, `fromPosition`) | Get a cached Lichess cloud evaluation |
| `crosstable` | `crosstable` | `lichess.crosstable` | `GET /lichess/crosstable` | `user1` (query, required), `user2` (query, required) | Get the Lichess crosstable of two users |
| `enums` | `enums` | `lichess.enums` | `GET /lichess/enums` | — | List Lichess public read enums |
| `fidePlayer` | `fide_player` | `lichess.fide_player` | `GET /lichess/fide/player` | `id` (query, required) | Get a FIDE player record |
| `fideRatings` | `fide_ratings` | `lichess.fide_ratings` | `GET /lichess/fide/ratings` | `id` (query, required) | Get the rating history of a FIDE player |
| `fideSearch` | `fide_search` | `lichess.fide_search` | `GET /lichess/fide/search` | `q` (query, required) | Search FIDE players |
| `game` | `game` | `lichess.game` | `GET /lichess/game` | `id` (query, required), `moves` (query, optional), `pgnInJson` (query, optional), `tags` (query, optional), `clocks` (query, optional), `evals` (query, optional), `accuracy` (query, optional), `opening` (query, optional), `division` (query, optional), `literate` (query, optional) | Export one Lichess game |
| `leaderboard` | `leaderboard` | `lichess.leaderboard` | `GET /lichess/leaderboard` | `perfType` (query, required; values: `ultraBullet`, `bullet`, `blitz`, `rapid`, `classical`, `chess960`, `crazyhouse`, `antichess`, `atomic`, `horde`, `kingOfTheHill`, `racingKings`, `threeCheck`), `nb` (query, required) | Get a Lichess leaderboard |
| `leaderboards` | `leaderboards` | `lichess.leaderboards` | `GET /lichess/leaderboards` | — | List Lichess top-10 leaderboards |
| `openingMasters` | `opening_masters` | `lichess.opening_masters` | `GET /lichess/opening-explorer/masters` | `fen` (query, optional), `play` (query, optional), `since` (query, optional), `until` (query, optional), `moves` (query, optional), `topGames` (query, optional) | Query the Lichess masters opening explorer |
| `playerAutocomplete` | `player_autocomplete` | `lichess.player_autocomplete` | `GET /lichess/player/autocomplete` | `term` (query, required), `object` (query, optional), `names` (query, optional), `team` (query, optional), `tour` (query, optional), `swiss` (query, optional), `teacher` (query, optional) | Autocomplete Lichess usernames |
| `puzzle` | `puzzle` | `lichess.puzzle` | `GET /lichess/puzzle` | `id` (query, required) | Get a public Lichess puzzle |
| `puzzleBatch` | `puzzle_batch` | `lichess.puzzle_batch` | `GET /lichess/puzzle/batch` | `angle` (query, required), `difficulty` (query, optional; values: `easiest`, `easier`, `normal`, `harder`, `hardest`), `nb` (query, optional), `color` (query, optional; values: `white`, `black`) | Get a Lichess puzzle batch by theme |
| `puzzleDaily` | `puzzle_daily` | `lichess.puzzle_daily` | `GET /lichess/puzzle/daily` | — | Lichess daily puzzle |
| `puzzleMany` | `puzzle_many` | `lichess.puzzle_many` | `GET /lichess/puzzle/many` | `ids` (query, required) | Get multiple Lichess puzzles by ID |
| `puzzleNext` | `puzzle_next` | `lichess.puzzle_next` | `GET /lichess/puzzle/next` | `angle` (query, optional), `difficulty` (query, optional; values: `easiest`, `easier`, `normal`, `harder`, `hardest`), `color` (query, optional; values: `white`, `black`) | Get a Lichess puzzle by source filters |
| `puzzleThemes` | `puzzle_themes` | `lichess.puzzle_themes` | `GET /lichess/puzzle/themes` | — | Discover Lichess puzzle themes |
| `simuls` | `simuls` | `lichess.simuls` | `GET /lichess/simuls` | — | List public Lichess simultaneous exhibitions |
| `streamers` | `streamers` | `lichess.streamers` | `GET /lichess/streamers` | — | List the Lichess users who are streaming live |
| `studies` | `studies` | `lichess.studies` | `GET /lichess/studies` | `username` (query, required), `topics` (query, optional), `max` (query, optional) | List the public studies of a Lichess user |
| `studyChapterPgn` | `study_chapter_pgn` | `lichess.study_chapter_pgn` | `GET /lichess/study/chapter/pgn` | `studyId` (query, required), `chapterId` (query, required), `clocks` (query, optional), `comments` (query, optional), `variations` (query, optional), `orientation` (query, optional) | Export one chapter of a public Lichess study as PGN |
| `studyPgn` | `study_pgn` | `lichess.study_pgn` | `GET /lichess/study/pgn` | `studyId` (query, required), `clocks` (query, optional), `comments` (query, optional), `variations` (query, optional), `orientation` (query, optional) | Export all chapters of a public Lichess study as PGN |
| `swiss` | `swiss` | `lichess.swiss` | `GET /lichess/swiss` | `id` (query, required) | Get a Lichess Swiss tournament |
| `swissGames` | `swiss_games` | `lichess.swiss_games` | `GET /lichess/swiss/games` | `id` (query, required), `player` (query, required), `moves` (query, optional), `pgnInJson` (query, optional), `tags` (query, optional), `clocks` (query, optional), `evals` (query, optional), `accuracy` (query, optional), `opening` (query, optional), `division` (query, optional) | Export one player's games of a Lichess Swiss tournament |
| `swissResults` | `swiss_results` | `lichess.swiss_results` | `GET /lichess/swiss/results` | `id` (query, required), `nb` (query, optional) | Get the results of a Lichess Swiss tournament |
| `swissTrf` | `swiss_trf` | `lichess.swiss_trf` | `GET /lichess/swiss/trf` | `id` (query, required) | Export a Lichess Swiss tournament as a TRF file |
| `tablebase` | `tablebase` | `lichess.tablebase` | `GET /lichess/tablebase` | `variant` (query, required; values: `standard`, `atomic`, `antichess`), `fen` (query, required), `dtc` (query, optional; values: `never`, `auxiliary`, `always`) | Query the Lichess tablebase |
| `team` | `team` | `lichess.team` | `GET /lichess/team` | `teamId` (query, required) | Get one Lichess team |
| `teamArena` | `team_arena` | `lichess.team_arena` | `GET /lichess/team/arena` | `teamId` (query, required), `max` (query, optional), `status` (query, optional; values: `created`, `started`, `finished`), `createdBy` (query, optional), `name` (query, optional) | List the Arena tournaments of a Lichess team |
| `teams` | `teams` | `lichess.teams` | `GET /lichess/teams` | `page` (query, optional) | List popular Lichess teams |
| `teamsSearch` | `teams_search` | `lichess.teams_search` | `GET /lichess/teams/search` | `q` (query, required), `page` (query, optional) | Search Lichess teams |
| `teamSwiss` | `team_swiss` | `lichess.team_swiss` | `GET /lichess/team/swiss` | `teamId` (query, required), `max` (query, optional), `status` (query, optional; values: `created`, `started`, `finished`), `createdBy` (query, optional), `name` (query, optional) | List a Lichess team's Swiss tournaments |
| `tournament` | `tournament` | `lichess.tournament` | `GET /lichess/tournament` | `id` (query, required), `page` (query, optional) | Get a Lichess Arena tournament |
| `tournamentGames` | `tournament_games` | `lichess.tournament_games` | `GET /lichess/tournament/games` | `id` (query, required), `player` (query, required), `moves` (query, optional), `pgnInJson` (query, optional), `tags` (query, optional), `clocks` (query, optional), `evals` (query, optional), `accuracy` (query, optional), `opening` (query, optional), `division` (query, optional) | Export one player's games of a Lichess Arena tournament |
| `tournamentResults` | `tournament_results` | `lichess.tournament_results` | `GET /lichess/tournament/results` | `id` (query, required), `nb` (query, optional), `sheet` (query, optional) | Get Lichess Arena tournament results |
| `tournaments` | `tournaments` | `lichess.tournaments` | `GET /lichess/tournaments` | — | List current Lichess Arena tournaments |
| `tournamentTeams` | `tournament_teams` | `lichess.tournament_teams` | `GET /lichess/tournament/teams` | `id` (query, required) | Get the team standing of a Lichess team battle |
| `tvChannels` | `tv_channels` | `lichess.tv_channels` | `GET /lichess/tv/channels` | — | List Lichess TV channels |
| `tvGames` | `tv_games` | `lichess.tv_games` | `GET /lichess/tv/games` | `channel` (query, required; values: `best`, `bot`, `blitz`, `racingKings`, `ultraBullet`, `bullet`, `classical`, `threeCheck`, `antichess`, `computer`, `horde`, `rapid`, `atomic`, `crazyhouse`, `chess960`, `kingOfTheHill`), `nb` (query, optional), `moves` (query, optional), `pgnInJson` (query, optional), `tags` (query, optional), `clocks` (query, optional), `opening` (query, optional) | List the best ongoing games of a Lichess TV channel |
| `user` | `user` | `lichess.user` | `GET /lichess/user` | `username` (query, required), `trophies` (query, optional), `profile` (query, optional), `rank` (query, optional) | Get a Lichess user profile |
| `userActivity` | `user_activity` | `lichess.user_activity` | `GET /lichess/user/activity` | `username` (query, required) | Get the activity feed of a Lichess user |
| `userCurrentGame` | `user_current_game` | `lichess.user_current_game` | `GET /lichess/user/current-game` | `username` (query, required), `moves` (query, optional), `pgnInJson` (query, optional), `tags` (query, optional), `clocks` (query, optional), `evals` (query, optional), `accuracy` (query, optional), `opening` (query, optional), `division` (query, optional), `literate` (query, optional) | Get the ongoing or last game of a Lichess user |
| `userGames` | `user_games` | `lichess.user_games` | `GET /lichess/user/games` | `username` (query, required), `max` (query, optional), `since` (query, optional), `until` (query, optional), `vs` (query, optional), `rated` (query, optional), `perfType` (query, optional; values: `ultraBullet`, `bullet`, `blitz`, `rapid`, `classical`, `correspondence`, `chess960`, `crazyhouse`, `antichess`, `atomic`, `horde`, `kingOfTheHill`, `racingKings`, `threeCheck`), `color` (query, optional; values: `white`, `black`), `analysed` (query, optional), `moves` (query, optional), `pgnInJson` (query, optional), `tags` (query, optional), `clocks` (query, optional), `evals` (query, optional), `accuracy` (query, optional), `opening` (query, optional), `division` (query, optional), `ongoing` (query, optional), `finished` (query, optional), `literate` (query, optional), `lastFen` (query, optional), `sort` (query, optional; values: `dateAsc`, `dateDesc`) | Export games of a Lichess user |
| `userPerf` | `user_perf` | `lichess.user_perf` | `GET /lichess/user/perf` | `username` (query, required), `perf` (query, required; values: `ultraBullet`, `bullet`, `blitz`, `rapid`, `classical`, `correspondence`, `chess960`, `crazyhouse`, `antichess`, `atomic`, `horde`, `kingOfTheHill`, `racingKings`, `threeCheck`) | Get a Lichess user's perf statistics |
| `userRatingHistory` | `user_rating_history` | `lichess.user_rating_history` | `GET /lichess/user/rating-history` | `username` (query, required) | Get a Lichess user's rating history |
| `usersStatus` | `users_status` | `lichess.users_status` | `GET /lichess/users/status` | `ids` (query, required), `withSignal` (query, optional), `withGameIds` (query, optional), `withGameMetas` (query, optional) | Get the real-time status of Lichess users |
| `userTournamentsCreated` | `user_tournaments_created` | `lichess.user_tournaments_created` | `GET /lichess/user/tournaments/created` | `username` (query, required), `nb` (query, optional), `status` (query, optional; values: `created`, `started`, `finished`) | List Arena tournaments created by a Lichess user |
| `userTournamentsPlayed` | `user_tournaments_played` | `lichess.user_tournaments_played` | `GET /lichess/user/tournaments/played` | `username` (query, required), `nb` (query, optional), `performance` (query, optional) | List Arena tournaments played by a Lichess user |
| `version` | `version` | `lichess.version` | `GET /lichess/version` | — | Get the Lichess server version |

## Client forms

- JavaScript: import `LichessClient` (also exported as `Client`) from `@crawlora-org/lichess`; use `new LichessClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `LichessClient` (also exported as `Client`) from `crawlora_lichess`; use `with LichessClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncLichessClient`, used with `async with` and `await`.
- Rust: add `crawlora-lichess` with Cargo; import `Client` and the generated operation parameter struct, then call `client.lichess.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-lichess/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.

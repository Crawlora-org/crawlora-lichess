# Crawlora Lichess API client for PHP (`crawlora/lichess`)

This PHP package calls Crawlora's hosted Lichess API at `https://api.crawlora.net/api/v1`. It exposes 60 endpoints covering puzzles, tablebases, tournaments, cloud evaluations, and public event listings. It does not call or scrape Lichess directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-php-pricing)

## Install

```sh
composer require crawlora/lichess
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Lichess\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("lichess-broadcasts-search", ['q' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 60 API operations.

## Supported Lichess API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-lichess/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/lichess/broadcast` | `lichess-broadcast` | Get a Lichess broadcast tournament |
| `GET` | `/lichess/broadcast/pgn` | `lichess-broadcast-pgn` | Export all rounds of a Lichess broadcast as PGN |
| `GET` | `/lichess/broadcast/player` | `lichess-broadcast-player` | Get one player of a Lichess broadcast |
| `GET` | `/lichess/broadcast/players` | `lichess-broadcast-players` | List the players of a Lichess broadcast |
| `GET` | `/lichess/broadcast/round` | `lichess-broadcast-round` | Get a Lichess broadcast round |
| `GET` | `/lichess/broadcast/round/pgn` | `lichess-broadcast-round-pgn` | Export a Lichess broadcast round as PGN |
| `GET` | `/lichess/broadcast/teams` | `lichess-broadcast-teams` | Get the team standings of a Lichess broadcast |
| `GET` | `/lichess/broadcasts` | `lichess-broadcasts` | List official Lichess broadcasts |
| `GET` | `/lichess/broadcasts/by-user` | `lichess-broadcasts-by-user` | List the Lichess broadcasts created by a user |
| `GET` | `/lichess/broadcasts/search` | `lichess-broadcasts-search` | Search Lichess broadcasts |
| `GET` | `/lichess/broadcasts/top` | `lichess-broadcasts-top` | List top Lichess broadcasts |
| `GET` | `/lichess/cloud-eval` | `lichess-cloud-eval` | Get a cached Lichess cloud evaluation |
| `GET` | `/lichess/crosstable` | `lichess-crosstable` | Get the Lichess crosstable of two users |
| `GET` | `/lichess/enums` | `lichess-enums` | List Lichess public read enums |
| `GET` | `/lichess/fide/player` | `lichess-fide-player` | Get a FIDE player record |
| `GET` | `/lichess/fide/ratings` | `lichess-fide-ratings` | Get the rating history of a FIDE player |
| `GET` | `/lichess/fide/search` | `lichess-fide-search` | Search FIDE players |
| `GET` | `/lichess/game` | `lichess-game` | Export one Lichess game |
| `GET` | `/lichess/leaderboard` | `lichess-leaderboard` | Get a Lichess leaderboard |
| `GET` | `/lichess/leaderboards` | `lichess-leaderboards` | List Lichess top-10 leaderboards |
| `GET` | `/lichess/opening-explorer/masters` | `lichess-opening-masters` | Query the Lichess masters opening explorer |
| `GET` | `/lichess/player/autocomplete` | `lichess-player-autocomplete` | Autocomplete Lichess usernames |
| `GET` | `/lichess/puzzle` | `lichess-puzzle` | Get a public Lichess puzzle |
| `GET` | `/lichess/puzzle/batch` | `lichess-puzzle-batch` | Get a Lichess puzzle batch by theme |
| `GET` | `/lichess/puzzle/daily` | `lichess-puzzle-daily` | Lichess daily puzzle |
| `GET` | `/lichess/puzzle/many` | `lichess-puzzle-many` | Get multiple Lichess puzzles by ID |
| `GET` | `/lichess/puzzle/next` | `lichess-puzzle-next` | Get a Lichess puzzle by source filters |
| `GET` | `/lichess/puzzle/themes` | `lichess-puzzle-themes` | Discover Lichess puzzle themes |
| `GET` | `/lichess/simuls` | `lichess-simuls` | List public Lichess simultaneous exhibitions |
| `GET` | `/lichess/streamers` | `lichess-streamers` | List the Lichess users who are streaming live |
| `GET` | `/lichess/studies` | `lichess-studies` | List the public studies of a Lichess user |
| `GET` | `/lichess/study/chapter/pgn` | `lichess-study-chapter-pgn` | Export one chapter of a public Lichess study as PGN |
| `GET` | `/lichess/study/pgn` | `lichess-study-pgn` | Export all chapters of a public Lichess study as PGN |
| `GET` | `/lichess/swiss` | `lichess-swiss` | Get a Lichess Swiss tournament |
| `GET` | `/lichess/swiss/games` | `lichess-swiss-games` | Export one player's games of a Lichess Swiss tournament |
| `GET` | `/lichess/swiss/results` | `lichess-swiss-results` | Get the results of a Lichess Swiss tournament |
| `GET` | `/lichess/swiss/trf` | `lichess-swiss-trf` | Export a Lichess Swiss tournament as a TRF file |
| `GET` | `/lichess/tablebase` | `lichess-tablebase` | Query the Lichess tablebase |
| `GET` | `/lichess/team` | `lichess-team` | Get one Lichess team |
| `GET` | `/lichess/team/arena` | `lichess-team-arena` | List the Arena tournaments of a Lichess team |
| `GET` | `/lichess/team/swiss` | `lichess-team-swiss` | List a Lichess team's Swiss tournaments |
| `GET` | `/lichess/teams` | `lichess-teams` | List popular Lichess teams |
| `GET` | `/lichess/teams/search` | `lichess-teams-search` | Search Lichess teams |
| `GET` | `/lichess/tournament` | `lichess-tournament` | Get a Lichess Arena tournament |
| `GET` | `/lichess/tournament/games` | `lichess-tournament-games` | Export one player's games of a Lichess Arena tournament |
| `GET` | `/lichess/tournament/results` | `lichess-tournament-results` | Get Lichess Arena tournament results |
| `GET` | `/lichess/tournament/teams` | `lichess-tournament-teams` | Get the team standing of a Lichess team battle |
| `GET` | `/lichess/tournaments` | `lichess-tournaments` | List current Lichess Arena tournaments |
| `GET` | `/lichess/tv/channels` | `lichess-tv-channels` | List Lichess TV channels |
| `GET` | `/lichess/tv/games` | `lichess-tv-games` | List the best ongoing games of a Lichess TV channel |
| `GET` | `/lichess/user` | `lichess-user` | Get a Lichess user profile |
| `GET` | `/lichess/user/activity` | `lichess-user-activity` | Get the activity feed of a Lichess user |
| `GET` | `/lichess/user/current-game` | `lichess-user-current-game` | Get the ongoing or last game of a Lichess user |
| `GET` | `/lichess/user/games` | `lichess-user-games` | Export games of a Lichess user |
| `GET` | `/lichess/user/perf` | `lichess-user-perf` | Get a Lichess user's perf statistics |
| `GET` | `/lichess/user/rating-history` | `lichess-user-rating-history` | Get a Lichess user's rating history |
| `GET` | `/lichess/user/tournaments/created` | `lichess-user-tournaments-created` | List Arena tournaments created by a Lichess user |
| `GET` | `/lichess/user/tournaments/played` | `lichess-user-tournaments-played` | List Arena tournaments played by a Lichess user |
| `GET` | `/lichess/users/status` | `lichess-users-status` | Get the real-time status of Lichess users |
| `GET` | `/lichess/version` | `lichess-version` | Get the Lichess server version |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-lichess). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-lichess/blob/main/docs/usage.md).

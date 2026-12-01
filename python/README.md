# crawlora-lichess — Lichess API client for Python

Python client for Crawlora's hosted Lichess API. It exposes 60 API endpoints covering puzzles, tablebases, tournaments, cloud evaluations, and public event listings. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-python-homepage); the package does not run a browser or scrape
Lichess locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Lichess or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-python-pricing)

## Install

```sh
python -m pip install crawlora-lichess
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_lichess import LichessClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LichessClient(api_key=api_key) as client:
    result_1 = client.enums()
    print(result_1)
    result_2 = client.puzzle_daily()
    print(result_2)
```

The package also exports `Client` as an alias for `LichessClient`. Operation
methods are available directly in snake_case and through the `lichess`
group. The async package client is `AsyncLichessClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-lichess/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-lichess/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_lichess import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.enums()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-lichess/blob/main/examples/python.py) for a complete usage example.

## Supported Lichess API endpoints

This package exposes every route below through direct snake_case methods and the `lichess` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-lichess/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.

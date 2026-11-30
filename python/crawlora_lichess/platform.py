"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class LichessClient(CrawloraClient):
    """Synchronous Lichess API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-lichess-python/0.3.0')
        super().__init__(*args, **kwargs)

    def broadcast(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcast', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcast_pgn(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcast-pgn', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcast_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcast-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcast_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcast-players', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcast_round(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcast-round', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcast_round_pgn(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcast-round-pgn', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcast_teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcast-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcasts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcasts', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcasts_by_user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcasts-by-user', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcasts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcasts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def broadcasts_top(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-broadcasts-top', params, response_type=response_type, timeout=timeout, headers=headers)

    def cloud_eval(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-cloud-eval', params, response_type=response_type, timeout=timeout, headers=headers)

    def crosstable(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-crosstable', params, response_type=response_type, timeout=timeout, headers=headers)

    def enums(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-enums', params, response_type=response_type, timeout=timeout, headers=headers)

    def fide_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-fide-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def fide_ratings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-fide-ratings', params, response_type=response_type, timeout=timeout, headers=headers)

    def fide_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-fide-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    def leaderboards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-leaderboards', params, response_type=response_type, timeout=timeout, headers=headers)

    def opening_masters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-opening-masters', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-player-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    def puzzle(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-puzzle', params, response_type=response_type, timeout=timeout, headers=headers)

    def puzzle_batch(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-puzzle-batch', params, response_type=response_type, timeout=timeout, headers=headers)

    def puzzle_daily(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-puzzle-daily', params, response_type=response_type, timeout=timeout, headers=headers)

    def puzzle_many(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-puzzle-many', params, response_type=response_type, timeout=timeout, headers=headers)

    def puzzle_next(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-puzzle-next', params, response_type=response_type, timeout=timeout, headers=headers)

    def puzzle_themes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-puzzle-themes', params, response_type=response_type, timeout=timeout, headers=headers)

    def simuls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-simuls', params, response_type=response_type, timeout=timeout, headers=headers)

    def streamers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-streamers', params, response_type=response_type, timeout=timeout, headers=headers)

    def studies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-studies', params, response_type=response_type, timeout=timeout, headers=headers)

    def study_chapter_pgn(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-study-chapter-pgn', params, response_type=response_type, timeout=timeout, headers=headers)

    def study_pgn(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-study-pgn', params, response_type=response_type, timeout=timeout, headers=headers)

    def swiss(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-swiss', params, response_type=response_type, timeout=timeout, headers=headers)

    def swiss_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-swiss-games', params, response_type=response_type, timeout=timeout, headers=headers)

    def swiss_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-swiss-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def swiss_trf(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-swiss-trf', params, response_type=response_type, timeout=timeout, headers=headers)

    def tablebase(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-tablebase', params, response_type=response_type, timeout=timeout, headers=headers)

    def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-team', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_arena(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-team-arena', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_swiss(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-team-swiss', params, response_type=response_type, timeout=timeout, headers=headers)

    def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    def teams_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-teams-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-tournament-games', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-tournament-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-tournament-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)

    def tv_channels(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-tv-channels', params, response_type=response_type, timeout=timeout, headers=headers)

    def tv_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-tv-games', params, response_type=response_type, timeout=timeout, headers=headers)

    def user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-user', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-user-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_current_game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-user-current-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-user-games', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_perf(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-user-perf', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_rating_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-user-rating-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_tournaments_created(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-user-tournaments-created', params, response_type=response_type, timeout=timeout, headers=headers)

    def user_tournaments_played(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-user-tournaments-played', params, response_type=response_type, timeout=timeout, headers=headers)

    def users_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-users-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def version(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('lichess-version', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncLichessClient(AsyncCrawloraClient):
    """Asynchronous Lichess API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-lichess-python/0.3.0')
        super().__init__(*args, **kwargs)

    async def broadcast(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcast', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcast_pgn(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcast-pgn', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcast_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcast-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcast_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcast-players', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcast_round(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcast-round', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcast_round_pgn(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcast-round-pgn', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcast_teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcast-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcasts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcasts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcasts_by_user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcasts-by-user', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcasts_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcasts-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def broadcasts_top(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-broadcasts-top', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cloud_eval(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-cloud-eval', params, response_type=response_type, timeout=timeout, headers=headers)

    async def crosstable(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-crosstable', params, response_type=response_type, timeout=timeout, headers=headers)

    async def enums(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-enums', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fide_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-fide-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fide_ratings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-fide-ratings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fide_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-fide-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leaderboards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-leaderboards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def opening_masters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-opening-masters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-player-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    async def puzzle(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-puzzle', params, response_type=response_type, timeout=timeout, headers=headers)

    async def puzzle_batch(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-puzzle-batch', params, response_type=response_type, timeout=timeout, headers=headers)

    async def puzzle_daily(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-puzzle-daily', params, response_type=response_type, timeout=timeout, headers=headers)

    async def puzzle_many(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-puzzle-many', params, response_type=response_type, timeout=timeout, headers=headers)

    async def puzzle_next(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-puzzle-next', params, response_type=response_type, timeout=timeout, headers=headers)

    async def puzzle_themes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-puzzle-themes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def simuls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-simuls', params, response_type=response_type, timeout=timeout, headers=headers)

    async def streamers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-streamers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def studies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-studies', params, response_type=response_type, timeout=timeout, headers=headers)

    async def study_chapter_pgn(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-study-chapter-pgn', params, response_type=response_type, timeout=timeout, headers=headers)

    async def study_pgn(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-study-pgn', params, response_type=response_type, timeout=timeout, headers=headers)

    async def swiss(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-swiss', params, response_type=response_type, timeout=timeout, headers=headers)

    async def swiss_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-swiss-games', params, response_type=response_type, timeout=timeout, headers=headers)

    async def swiss_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-swiss-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def swiss_trf(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-swiss-trf', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tablebase(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-tablebase', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-team', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_arena(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-team-arena', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_swiss(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-team-swiss', params, response_type=response_type, timeout=timeout, headers=headers)

    async def teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    async def teams_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-teams-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-tournament-games', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-tournament-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_teams(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-tournament-teams', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tv_channels(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-tv-channels', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tv_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-tv-games', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-user', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-user-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_current_game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-user-current-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-user-games', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_perf(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-user-perf', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_rating_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-user-rating-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_tournaments_created(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-user-tournaments-created', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user_tournaments_played(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-user-tournaments-played', params, response_type=response_type, timeout=timeout, headers=headers)

    async def users_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-users-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def version(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('lichess-version', params, response_type=response_type, timeout=timeout, headers=headers)

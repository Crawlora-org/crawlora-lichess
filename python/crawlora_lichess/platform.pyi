from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelLichessServerVersionResponse = TypedDict('ModelLichessServerVersionResponse', {
    'server': NotRequired[ModelLichessServerVersion],
    'source_url': NotRequired[str],
}, total=False)

ModelLichessServerVersion = TypedDict('ModelLichessServerVersion', {
    'commit': NotRequired[str],
    'date': NotRequired[str],
}, total=False)

ModelLichessResponse = TypedDict('ModelLichessResponse', {
    'data': NotRequired[Any],
    'source_url': NotRequired[str],
}, total=False)

ModelLichessTextResponse = TypedDict('ModelLichessTextResponse', {
    'lines': NotRequired[int],
    'source_url': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelLichessPgnresponse = TypedDict('ModelLichessPgnresponse', {
    'games': NotRequired[int],
    'pgn': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelLichessEnumsResponse = TypedDict('ModelLichessEnumsResponse', {
    'cloud_evaluation_default_variant': NotRequired[str],
    'cloud_evaluation_variants': NotRequired[list[str]],
    'leaderboard_perf_types': NotRequired[list[str]],
    'puzzle_angle': NotRequired[str],
    'puzzle_batch_sizes': NotRequired[dict[str, Any]],
    'puzzle_colors': NotRequired[list[str]],
    'puzzle_difficulties': NotRequired[list[str]],
    'ranges': NotRequired[dict[str, ModelLichessEnumRange]],
    'standard_dtc': NotRequired[list[str]],
    'swiss_statuses': NotRequired[list[str]],
    'tablebase_variants': NotRequired[list[str]],
    'tournament_statuses': NotRequired[list[str]],
    'tv_channels': NotRequired[list[str]],
    'user_game_colors': NotRequired[list[str]],
    'user_game_sorts': NotRequired[list[str]],
    'user_perf_types': NotRequired[list[str]],
}, total=False)

ModelLichessEnumRange = TypedDict('ModelLichessEnumRange', {
    'default': NotRequired[int],
    'maximum': NotRequired[int],
    'minimum': NotRequired[int],
}, total=False)

LichessBroadcastResponse = Any
LichessBroadcastParams = TypedDict('LichessBroadcastParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LichessBroadcastPgnResponse = Any
LichessBroadcastPgnParams = TypedDict('LichessBroadcastPgnParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
}, total=False)

LichessBroadcastPlayerResponse = Any
LichessBroadcastPlayerParams = TypedDict('LichessBroadcastPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'playerId': Required[str],
}, total=False)

LichessBroadcastPlayersResponse = Any
LichessBroadcastPlayersParams = TypedDict('LichessBroadcastPlayersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LichessBroadcastRoundResponse = Any
LichessBroadcastRoundParams = TypedDict('LichessBroadcastRoundParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LichessBroadcastRoundPgnResponse = Any
LichessBroadcastRoundPgnParams = TypedDict('LichessBroadcastRoundPgnParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
}, total=False)

LichessBroadcastTeamsResponse = Any
LichessBroadcastTeamsParams = TypedDict('LichessBroadcastTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LichessBroadcastsResponse = Any
LichessBroadcastsParams = TypedDict('LichessBroadcastsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'nb': NotRequired[int],
    'live': NotRequired[bool],
    'html': NotRequired[bool],
}, total=False)

LichessBroadcastsByUserResponse = Any
LichessBroadcastsByUserParams = TypedDict('LichessBroadcastsByUserParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsSearchResponse = Any
LichessBroadcastsSearchParams = TypedDict('LichessBroadcastsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsTopResponse = Any
LichessBroadcastsTopParams = TypedDict('LichessBroadcastsTopParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
}, total=False)

LichessCloudEvalResponse = Any
LichessCloudEvalParams = TypedDict('LichessCloudEvalParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'fen': Required[str],
    'multiPv': NotRequired[int],
    'variant': NotRequired[Literal['standard', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck', 'fromPosition']],
}, total=False)

LichessCrosstableResponse = Any
LichessCrosstableParams = TypedDict('LichessCrosstableParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user1': Required[str],
    'user2': Required[str],
}, total=False)

LichessEnumsResponse = Any
LichessEnumsParams = TypedDict('LichessEnumsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LichessFidePlayerResponse = Any
LichessFidePlayerParams = TypedDict('LichessFidePlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

LichessFideRatingsResponse = Any
LichessFideRatingsParams = TypedDict('LichessFideRatingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

LichessFideSearchResponse = Any
LichessFideSearchParams = TypedDict('LichessFideSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

LichessGameResponse = Any
LichessGameParams = TypedDict('LichessGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'literate': NotRequired[bool],
}, total=False)

LichessLeaderboardResponse = Any
LichessLeaderboardParams = TypedDict('LichessLeaderboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'perfType': Required[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
    'nb': Required[int],
}, total=False)

LichessLeaderboardsResponse = Any
LichessLeaderboardsParams = TypedDict('LichessLeaderboardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LichessOpeningMastersResponse = Any
LichessOpeningMastersParams = TypedDict('LichessOpeningMastersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'fen': NotRequired[str],
    'play': NotRequired[str],
    'since': NotRequired[str],
    'until': NotRequired[str],
    'moves': NotRequired[int],
    'topGames': NotRequired[int],
}, total=False)

LichessPlayerAutocompleteResponse = Any
LichessPlayerAutocompleteParams = TypedDict('LichessPlayerAutocompleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': Required[str],
    'object': NotRequired[bool],
    'names': NotRequired[bool],
    'team': NotRequired[str],
    'tour': NotRequired[str],
    'swiss': NotRequired[str],
    'teacher': NotRequired[bool],
}, total=False)

LichessPuzzleResponse = Any
LichessPuzzleParams = TypedDict('LichessPuzzleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LichessPuzzleBatchResponse = ModelAppResponse
LichessPuzzleBatchParams = TypedDict('LichessPuzzleBatchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'angle': Required[str],
    'difficulty': NotRequired[Literal['easiest', 'easier', 'normal', 'harder', 'hardest']],
    'nb': NotRequired[int],
    'color': NotRequired[Literal['white', 'black']],
}, total=False)

LichessPuzzleDailyResponse = Any
LichessPuzzleDailyParams = TypedDict('LichessPuzzleDailyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LichessPuzzleManyResponse = ModelAppResponse
LichessPuzzleManyParams = TypedDict('LichessPuzzleManyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ids': Required[str],
}, total=False)

LichessPuzzleNextResponse = Any
LichessPuzzleNextParams = TypedDict('LichessPuzzleNextParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'angle': NotRequired[str],
    'difficulty': NotRequired[Literal['easiest', 'easier', 'normal', 'harder', 'hardest']],
    'color': NotRequired[Literal['white', 'black']],
}, total=False)

LichessPuzzleThemesResponse = Any
LichessPuzzleThemesParams = TypedDict('LichessPuzzleThemesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LichessSimulsResponse = Any
LichessSimulsParams = TypedDict('LichessSimulsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LichessStreamersResponse = Any
LichessStreamersParams = TypedDict('LichessStreamersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LichessStudiesResponse = Any
LichessStudiesParams = TypedDict('LichessStudiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'topics': NotRequired[bool],
    'max': NotRequired[int],
}, total=False)

LichessStudyChapterPgnResponse = Any
LichessStudyChapterPgnParams = TypedDict('LichessStudyChapterPgnParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'studyId': Required[str],
    'chapterId': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
    'variations': NotRequired[bool],
    'orientation': NotRequired[bool],
}, total=False)

LichessStudyPgnResponse = Any
LichessStudyPgnParams = TypedDict('LichessStudyPgnParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'studyId': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
    'variations': NotRequired[bool],
    'orientation': NotRequired[bool],
}, total=False)

LichessSwissResponse = Any
LichessSwissParams = TypedDict('LichessSwissParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LichessSwissGamesResponse = Any
LichessSwissGamesParams = TypedDict('LichessSwissGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'player': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
}, total=False)

LichessSwissResultsResponse = Any
LichessSwissResultsParams = TypedDict('LichessSwissResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'nb': NotRequired[int],
}, total=False)

LichessSwissTrfResponse = Any
LichessSwissTrfParams = TypedDict('LichessSwissTrfParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LichessTablebaseResponse = Any
LichessTablebaseParams = TypedDict('LichessTablebaseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'variant': Required[Literal['standard', 'atomic', 'antichess']],
    'fen': Required[str],
    'dtc': NotRequired[Literal['never', 'auxiliary', 'always']],
}, total=False)

LichessTeamResponse = Any
LichessTeamParams = TypedDict('LichessTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'teamId': Required[str],
}, total=False)

LichessTeamArenaResponse = Any
LichessTeamArenaParams = TypedDict('LichessTeamArenaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'teamId': Required[str],
    'max': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
    'createdBy': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

LichessTeamSwissResponse = Any
LichessTeamSwissParams = TypedDict('LichessTeamSwissParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'teamId': Required[str],
    'max': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
    'createdBy': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

LichessTeamsResponse = Any
LichessTeamsParams = TypedDict('LichessTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
}, total=False)

LichessTeamsSearchResponse = Any
LichessTeamsSearchParams = TypedDict('LichessTeamsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessTournamentResponse = Any
LichessTournamentParams = TypedDict('LichessTournamentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessTournamentGamesResponse = Any
LichessTournamentGamesParams = TypedDict('LichessTournamentGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'player': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
}, total=False)

LichessTournamentResultsResponse = Any
LichessTournamentResultsParams = TypedDict('LichessTournamentResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'nb': NotRequired[int],
    'sheet': NotRequired[bool],
}, total=False)

LichessTournamentTeamsResponse = Any
LichessTournamentTeamsParams = TypedDict('LichessTournamentTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LichessTournamentsResponse = Any
LichessTournamentsParams = TypedDict('LichessTournamentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LichessTvChannelsResponse = Any
LichessTvChannelsParams = TypedDict('LichessTvChannelsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LichessTvGamesResponse = Any
LichessTvGamesParams = TypedDict('LichessTvGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'channel': Required[Literal['best', 'bot', 'blitz', 'racingKings', 'ultraBullet', 'bullet', 'classical', 'threeCheck', 'antichess', 'computer', 'horde', 'rapid', 'atomic', 'crazyhouse', 'chess960', 'kingOfTheHill']],
    'nb': NotRequired[int],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'opening': NotRequired[bool],
}, total=False)

LichessUserResponse = Any
LichessUserParams = TypedDict('LichessUserParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'trophies': NotRequired[bool],
    'profile': NotRequired[bool],
    'rank': NotRequired[bool],
}, total=False)

LichessUserActivityResponse = Any
LichessUserActivityParams = TypedDict('LichessUserActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

LichessUserCurrentGameResponse = Any
LichessUserCurrentGameParams = TypedDict('LichessUserCurrentGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'literate': NotRequired[bool],
}, total=False)

LichessUserGamesResponse = Any
LichessUserGamesParams = TypedDict('LichessUserGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'max': NotRequired[int],
    'since': NotRequired[int],
    'until': NotRequired[int],
    'vs': NotRequired[str],
    'rated': NotRequired[bool],
    'perfType': NotRequired[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'correspondence', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
    'color': NotRequired[Literal['white', 'black']],
    'analysed': NotRequired[bool],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'ongoing': NotRequired[bool],
    'finished': NotRequired[bool],
    'literate': NotRequired[bool],
    'lastFen': NotRequired[bool],
    'sort': NotRequired[Literal['dateAsc', 'dateDesc']],
}, total=False)

LichessUserPerfResponse = Any
LichessUserPerfParams = TypedDict('LichessUserPerfParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'perf': Required[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'correspondence', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
}, total=False)

LichessUserRatingHistoryResponse = Any
LichessUserRatingHistoryParams = TypedDict('LichessUserRatingHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

LichessUserTournamentsCreatedResponse = Any
LichessUserTournamentsCreatedParams = TypedDict('LichessUserTournamentsCreatedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'nb': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
}, total=False)

LichessUserTournamentsPlayedResponse = Any
LichessUserTournamentsPlayedParams = TypedDict('LichessUserTournamentsPlayedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'nb': NotRequired[int],
    'performance': NotRequired[bool],
}, total=False)

LichessUsersStatusResponse = Any
LichessUsersStatusParams = TypedDict('LichessUsersStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ids': Required[str],
    'withSignal': NotRequired[bool],
    'withGameIds': NotRequired[bool],
    'withGameMetas': NotRequired[bool],
}, total=False)

LichessVersionResponse = Any
LichessVersionParams = TypedDict('LichessVersionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class LichessGroup:
    @overload
    def broadcast(self, **params: Unpack[LichessBroadcastStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast(self, **params: Unpack[LichessBroadcastTextResponseParams]) -> str: ...
    @overload
    def broadcast(self, **params: Unpack[LichessBroadcastDefaultParams]) -> LichessBroadcastResponse: ...
    @overload
    def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnTextResponseParams]) -> str: ...
    @overload
    def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnDefaultParams]) -> LichessBroadcastPgnResponse: ...
    @overload
    def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerTextResponseParams]) -> str: ...
    @overload
    def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerDefaultParams]) -> LichessBroadcastPlayerResponse: ...
    @overload
    def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersTextResponseParams]) -> str: ...
    @overload
    def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersDefaultParams]) -> LichessBroadcastPlayersResponse: ...
    @overload
    def broadcast_round(self, **params: Unpack[LichessBroadcastRoundStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_round(self, **params: Unpack[LichessBroadcastRoundTextResponseParams]) -> str: ...
    @overload
    def broadcast_round(self, **params: Unpack[LichessBroadcastRoundDefaultParams]) -> LichessBroadcastRoundResponse: ...
    @overload
    def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnTextResponseParams]) -> str: ...
    @overload
    def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnDefaultParams]) -> LichessBroadcastRoundPgnResponse: ...
    @overload
    def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsTextResponseParams]) -> str: ...
    @overload
    def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsDefaultParams]) -> LichessBroadcastTeamsResponse: ...
    @overload
    def broadcasts(self, **params: Unpack[LichessBroadcastsStreamParams]) -> BinaryIO: ...
    @overload
    def broadcasts(self, **params: Unpack[LichessBroadcastsTextResponseParams]) -> str: ...
    @overload
    def broadcasts(self, **params: Unpack[LichessBroadcastsDefaultParams]) -> LichessBroadcastsResponse: ...
    @overload
    def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserStreamParams]) -> BinaryIO: ...
    @overload
    def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserTextResponseParams]) -> str: ...
    @overload
    def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserDefaultParams]) -> LichessBroadcastsByUserResponse: ...
    @overload
    def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchTextResponseParams]) -> str: ...
    @overload
    def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchDefaultParams]) -> LichessBroadcastsSearchResponse: ...
    @overload
    def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopStreamParams]) -> BinaryIO: ...
    @overload
    def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopTextResponseParams]) -> str: ...
    @overload
    def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopDefaultParams]) -> LichessBroadcastsTopResponse: ...
    @overload
    def cloud_eval(self, **params: Unpack[LichessCloudEvalStreamParams]) -> BinaryIO: ...
    @overload
    def cloud_eval(self, **params: Unpack[LichessCloudEvalTextResponseParams]) -> str: ...
    @overload
    def cloud_eval(self, **params: Unpack[LichessCloudEvalDefaultParams]) -> LichessCloudEvalResponse: ...
    @overload
    def crosstable(self, **params: Unpack[LichessCrosstableStreamParams]) -> BinaryIO: ...
    @overload
    def crosstable(self, **params: Unpack[LichessCrosstableTextResponseParams]) -> str: ...
    @overload
    def crosstable(self, **params: Unpack[LichessCrosstableDefaultParams]) -> LichessCrosstableResponse: ...
    @overload
    def enums(self, **params: Unpack[LichessEnumsStreamParams]) -> BinaryIO: ...
    @overload
    def enums(self, **params: Unpack[LichessEnumsTextResponseParams]) -> str: ...
    @overload
    def enums(self, **params: Unpack[LichessEnumsDefaultParams]) -> LichessEnumsResponse: ...
    @overload
    def fide_player(self, **params: Unpack[LichessFidePlayerStreamParams]) -> BinaryIO: ...
    @overload
    def fide_player(self, **params: Unpack[LichessFidePlayerTextResponseParams]) -> str: ...
    @overload
    def fide_player(self, **params: Unpack[LichessFidePlayerDefaultParams]) -> LichessFidePlayerResponse: ...
    @overload
    def fide_ratings(self, **params: Unpack[LichessFideRatingsStreamParams]) -> BinaryIO: ...
    @overload
    def fide_ratings(self, **params: Unpack[LichessFideRatingsTextResponseParams]) -> str: ...
    @overload
    def fide_ratings(self, **params: Unpack[LichessFideRatingsDefaultParams]) -> LichessFideRatingsResponse: ...
    @overload
    def fide_search(self, **params: Unpack[LichessFideSearchStreamParams]) -> BinaryIO: ...
    @overload
    def fide_search(self, **params: Unpack[LichessFideSearchTextResponseParams]) -> str: ...
    @overload
    def fide_search(self, **params: Unpack[LichessFideSearchDefaultParams]) -> LichessFideSearchResponse: ...
    @overload
    def game(self, **params: Unpack[LichessGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[LichessGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[LichessGameDefaultParams]) -> LichessGameResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[LichessLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[LichessLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[LichessLeaderboardDefaultParams]) -> LichessLeaderboardResponse: ...
    @overload
    def leaderboards(self, **params: Unpack[LichessLeaderboardsStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboards(self, **params: Unpack[LichessLeaderboardsTextResponseParams]) -> str: ...
    @overload
    def leaderboards(self, **params: Unpack[LichessLeaderboardsDefaultParams]) -> LichessLeaderboardsResponse: ...
    @overload
    def opening_masters(self, **params: Unpack[LichessOpeningMastersStreamParams]) -> BinaryIO: ...
    @overload
    def opening_masters(self, **params: Unpack[LichessOpeningMastersTextResponseParams]) -> str: ...
    @overload
    def opening_masters(self, **params: Unpack[LichessOpeningMastersDefaultParams]) -> LichessOpeningMastersResponse: ...
    @overload
    def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteTextResponseParams]) -> str: ...
    @overload
    def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteDefaultParams]) -> LichessPlayerAutocompleteResponse: ...
    @overload
    def puzzle(self, **params: Unpack[LichessPuzzleStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle(self, **params: Unpack[LichessPuzzleTextResponseParams]) -> str: ...
    @overload
    def puzzle(self, **params: Unpack[LichessPuzzleDefaultParams]) -> LichessPuzzleResponse: ...
    @overload
    def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchTextResponseParams]) -> str: ...
    @overload
    def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchDefaultParams]) -> LichessPuzzleBatchResponse: ...
    @overload
    def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyTextResponseParams]) -> str: ...
    @overload
    def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyDefaultParams]) -> LichessPuzzleDailyResponse: ...
    @overload
    def puzzle_many(self, **params: Unpack[LichessPuzzleManyStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_many(self, **params: Unpack[LichessPuzzleManyTextResponseParams]) -> str: ...
    @overload
    def puzzle_many(self, **params: Unpack[LichessPuzzleManyDefaultParams]) -> LichessPuzzleManyResponse: ...
    @overload
    def puzzle_next(self, **params: Unpack[LichessPuzzleNextStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_next(self, **params: Unpack[LichessPuzzleNextTextResponseParams]) -> str: ...
    @overload
    def puzzle_next(self, **params: Unpack[LichessPuzzleNextDefaultParams]) -> LichessPuzzleNextResponse: ...
    @overload
    def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesTextResponseParams]) -> str: ...
    @overload
    def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesDefaultParams]) -> LichessPuzzleThemesResponse: ...
    @overload
    def simuls(self, **params: Unpack[LichessSimulsStreamParams]) -> BinaryIO: ...
    @overload
    def simuls(self, **params: Unpack[LichessSimulsTextResponseParams]) -> str: ...
    @overload
    def simuls(self, **params: Unpack[LichessSimulsDefaultParams]) -> LichessSimulsResponse: ...
    @overload
    def streamers(self, **params: Unpack[LichessStreamersStreamParams]) -> BinaryIO: ...
    @overload
    def streamers(self, **params: Unpack[LichessStreamersTextResponseParams]) -> str: ...
    @overload
    def streamers(self, **params: Unpack[LichessStreamersDefaultParams]) -> LichessStreamersResponse: ...
    @overload
    def studies(self, **params: Unpack[LichessStudiesStreamParams]) -> BinaryIO: ...
    @overload
    def studies(self, **params: Unpack[LichessStudiesTextResponseParams]) -> str: ...
    @overload
    def studies(self, **params: Unpack[LichessStudiesDefaultParams]) -> LichessStudiesResponse: ...
    @overload
    def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnStreamParams]) -> BinaryIO: ...
    @overload
    def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnTextResponseParams]) -> str: ...
    @overload
    def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnDefaultParams]) -> LichessStudyChapterPgnResponse: ...
    @overload
    def study_pgn(self, **params: Unpack[LichessStudyPgnStreamParams]) -> BinaryIO: ...
    @overload
    def study_pgn(self, **params: Unpack[LichessStudyPgnTextResponseParams]) -> str: ...
    @overload
    def study_pgn(self, **params: Unpack[LichessStudyPgnDefaultParams]) -> LichessStudyPgnResponse: ...
    @overload
    def swiss(self, **params: Unpack[LichessSwissStreamParams]) -> BinaryIO: ...
    @overload
    def swiss(self, **params: Unpack[LichessSwissTextResponseParams]) -> str: ...
    @overload
    def swiss(self, **params: Unpack[LichessSwissDefaultParams]) -> LichessSwissResponse: ...
    @overload
    def swiss_games(self, **params: Unpack[LichessSwissGamesStreamParams]) -> BinaryIO: ...
    @overload
    def swiss_games(self, **params: Unpack[LichessSwissGamesTextResponseParams]) -> str: ...
    @overload
    def swiss_games(self, **params: Unpack[LichessSwissGamesDefaultParams]) -> LichessSwissGamesResponse: ...
    @overload
    def swiss_results(self, **params: Unpack[LichessSwissResultsStreamParams]) -> BinaryIO: ...
    @overload
    def swiss_results(self, **params: Unpack[LichessSwissResultsTextResponseParams]) -> str: ...
    @overload
    def swiss_results(self, **params: Unpack[LichessSwissResultsDefaultParams]) -> LichessSwissResultsResponse: ...
    @overload
    def swiss_trf(self, **params: Unpack[LichessSwissTrfStreamParams]) -> BinaryIO: ...
    @overload
    def swiss_trf(self, **params: Unpack[LichessSwissTrfTextResponseParams]) -> str: ...
    @overload
    def swiss_trf(self, **params: Unpack[LichessSwissTrfDefaultParams]) -> LichessSwissTrfResponse: ...
    @overload
    def tablebase(self, **params: Unpack[LichessTablebaseStreamParams]) -> BinaryIO: ...
    @overload
    def tablebase(self, **params: Unpack[LichessTablebaseTextResponseParams]) -> str: ...
    @overload
    def tablebase(self, **params: Unpack[LichessTablebaseDefaultParams]) -> LichessTablebaseResponse: ...
    @overload
    def team(self, **params: Unpack[LichessTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[LichessTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[LichessTeamDefaultParams]) -> LichessTeamResponse: ...
    @overload
    def team_arena(self, **params: Unpack[LichessTeamArenaStreamParams]) -> BinaryIO: ...
    @overload
    def team_arena(self, **params: Unpack[LichessTeamArenaTextResponseParams]) -> str: ...
    @overload
    def team_arena(self, **params: Unpack[LichessTeamArenaDefaultParams]) -> LichessTeamArenaResponse: ...
    @overload
    def team_swiss(self, **params: Unpack[LichessTeamSwissStreamParams]) -> BinaryIO: ...
    @overload
    def team_swiss(self, **params: Unpack[LichessTeamSwissTextResponseParams]) -> str: ...
    @overload
    def team_swiss(self, **params: Unpack[LichessTeamSwissDefaultParams]) -> LichessTeamSwissResponse: ...
    @overload
    def teams(self, **params: Unpack[LichessTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[LichessTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[LichessTeamsDefaultParams]) -> LichessTeamsResponse: ...
    @overload
    def teams_search(self, **params: Unpack[LichessTeamsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def teams_search(self, **params: Unpack[LichessTeamsSearchTextResponseParams]) -> str: ...
    @overload
    def teams_search(self, **params: Unpack[LichessTeamsSearchDefaultParams]) -> LichessTeamsSearchResponse: ...
    @overload
    def tournament(self, **params: Unpack[LichessTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def tournament(self, **params: Unpack[LichessTournamentTextResponseParams]) -> str: ...
    @overload
    def tournament(self, **params: Unpack[LichessTournamentDefaultParams]) -> LichessTournamentResponse: ...
    @overload
    def tournament_games(self, **params: Unpack[LichessTournamentGamesStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_games(self, **params: Unpack[LichessTournamentGamesTextResponseParams]) -> str: ...
    @overload
    def tournament_games(self, **params: Unpack[LichessTournamentGamesDefaultParams]) -> LichessTournamentGamesResponse: ...
    @overload
    def tournament_results(self, **params: Unpack[LichessTournamentResultsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_results(self, **params: Unpack[LichessTournamentResultsTextResponseParams]) -> str: ...
    @overload
    def tournament_results(self, **params: Unpack[LichessTournamentResultsDefaultParams]) -> LichessTournamentResultsResponse: ...
    @overload
    def tournament_teams(self, **params: Unpack[LichessTournamentTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_teams(self, **params: Unpack[LichessTournamentTeamsTextResponseParams]) -> str: ...
    @overload
    def tournament_teams(self, **params: Unpack[LichessTournamentTeamsDefaultParams]) -> LichessTournamentTeamsResponse: ...
    @overload
    def tournaments(self, **params: Unpack[LichessTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments(self, **params: Unpack[LichessTournamentsTextResponseParams]) -> str: ...
    @overload
    def tournaments(self, **params: Unpack[LichessTournamentsDefaultParams]) -> LichessTournamentsResponse: ...
    @overload
    def tv_channels(self, **params: Unpack[LichessTvChannelsStreamParams]) -> BinaryIO: ...
    @overload
    def tv_channels(self, **params: Unpack[LichessTvChannelsTextResponseParams]) -> str: ...
    @overload
    def tv_channels(self, **params: Unpack[LichessTvChannelsDefaultParams]) -> LichessTvChannelsResponse: ...
    @overload
    def tv_games(self, **params: Unpack[LichessTvGamesStreamParams]) -> BinaryIO: ...
    @overload
    def tv_games(self, **params: Unpack[LichessTvGamesTextResponseParams]) -> str: ...
    @overload
    def tv_games(self, **params: Unpack[LichessTvGamesDefaultParams]) -> LichessTvGamesResponse: ...
    @overload
    def user(self, **params: Unpack[LichessUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[LichessUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[LichessUserDefaultParams]) -> LichessUserResponse: ...
    @overload
    def user_activity(self, **params: Unpack[LichessUserActivityStreamParams]) -> BinaryIO: ...
    @overload
    def user_activity(self, **params: Unpack[LichessUserActivityTextResponseParams]) -> str: ...
    @overload
    def user_activity(self, **params: Unpack[LichessUserActivityDefaultParams]) -> LichessUserActivityResponse: ...
    @overload
    def user_current_game(self, **params: Unpack[LichessUserCurrentGameStreamParams]) -> BinaryIO: ...
    @overload
    def user_current_game(self, **params: Unpack[LichessUserCurrentGameTextResponseParams]) -> str: ...
    @overload
    def user_current_game(self, **params: Unpack[LichessUserCurrentGameDefaultParams]) -> LichessUserCurrentGameResponse: ...
    @overload
    def user_games(self, **params: Unpack[LichessUserGamesStreamParams]) -> BinaryIO: ...
    @overload
    def user_games(self, **params: Unpack[LichessUserGamesTextResponseParams]) -> str: ...
    @overload
    def user_games(self, **params: Unpack[LichessUserGamesDefaultParams]) -> LichessUserGamesResponse: ...
    @overload
    def user_perf(self, **params: Unpack[LichessUserPerfStreamParams]) -> BinaryIO: ...
    @overload
    def user_perf(self, **params: Unpack[LichessUserPerfTextResponseParams]) -> str: ...
    @overload
    def user_perf(self, **params: Unpack[LichessUserPerfDefaultParams]) -> LichessUserPerfResponse: ...
    @overload
    def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryTextResponseParams]) -> str: ...
    @overload
    def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryDefaultParams]) -> LichessUserRatingHistoryResponse: ...
    @overload
    def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedStreamParams]) -> BinaryIO: ...
    @overload
    def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedTextResponseParams]) -> str: ...
    @overload
    def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedDefaultParams]) -> LichessUserTournamentsCreatedResponse: ...
    @overload
    def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedStreamParams]) -> BinaryIO: ...
    @overload
    def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedTextResponseParams]) -> str: ...
    @overload
    def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedDefaultParams]) -> LichessUserTournamentsPlayedResponse: ...
    @overload
    def users_status(self, **params: Unpack[LichessUsersStatusStreamParams]) -> BinaryIO: ...
    @overload
    def users_status(self, **params: Unpack[LichessUsersStatusTextResponseParams]) -> str: ...
    @overload
    def users_status(self, **params: Unpack[LichessUsersStatusDefaultParams]) -> LichessUsersStatusResponse: ...
    @overload
    def version(self, **params: Unpack[LichessVersionStreamParams]) -> BinaryIO: ...
    @overload
    def version(self, **params: Unpack[LichessVersionTextResponseParams]) -> str: ...
    @overload
    def version(self, **params: Unpack[LichessVersionDefaultParams]) -> LichessVersionResponse: ...

OperationId = Literal[
    'lichess-broadcast',
    'lichess-broadcast-pgn',
    'lichess-broadcast-player',
    'lichess-broadcast-players',
    'lichess-broadcast-round',
    'lichess-broadcast-round-pgn',
    'lichess-broadcast-teams',
    'lichess-broadcasts',
    'lichess-broadcasts-by-user',
    'lichess-broadcasts-search',
    'lichess-broadcasts-top',
    'lichess-cloud-eval',
    'lichess-crosstable',
    'lichess-enums',
    'lichess-fide-player',
    'lichess-fide-ratings',
    'lichess-fide-search',
    'lichess-game',
    'lichess-leaderboard',
    'lichess-leaderboards',
    'lichess-opening-masters',
    'lichess-player-autocomplete',
    'lichess-puzzle',
    'lichess-puzzle-batch',
    'lichess-puzzle-daily',
    'lichess-puzzle-many',
    'lichess-puzzle-next',
    'lichess-puzzle-themes',
    'lichess-simuls',
    'lichess-streamers',
    'lichess-studies',
    'lichess-study-chapter-pgn',
    'lichess-study-pgn',
    'lichess-swiss',
    'lichess-swiss-games',
    'lichess-swiss-results',
    'lichess-swiss-trf',
    'lichess-tablebase',
    'lichess-team',
    'lichess-team-arena',
    'lichess-team-swiss',
    'lichess-teams',
    'lichess-teams-search',
    'lichess-tournament',
    'lichess-tournament-games',
    'lichess-tournament-results',
    'lichess-tournament-teams',
    'lichess-tournaments',
    'lichess-tv-channels',
    'lichess-tv-games',
    'lichess-user',
    'lichess-user-activity',
    'lichess-user-current-game',
    'lichess-user-games',
    'lichess-user-perf',
    'lichess-user-rating-history',
    'lichess-user-tournaments-created',
    'lichess-user-tournaments-played',
    'lichess-users-status',
    'lichess-version',
]

class CrawloraClient:
    lichess: LichessGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcast'],
        params: LichessBroadcastParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcast-pgn'],
        params: LichessBroadcastPgnParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastPgnResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcast-player'],
        params: LichessBroadcastPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcast-players'],
        params: LichessBroadcastPlayersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastPlayersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcast-round'],
        params: LichessBroadcastRoundParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastRoundResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcast-round-pgn'],
        params: LichessBroadcastRoundPgnParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastRoundPgnResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcast-teams'],
        params: LichessBroadcastTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcasts'],
        params: LichessBroadcastsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcasts-by-user'],
        params: LichessBroadcastsByUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastsByUserResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcasts-search'],
        params: LichessBroadcastsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-broadcasts-top'],
        params: LichessBroadcastsTopParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastsTopResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-cloud-eval'],
        params: LichessCloudEvalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessCloudEvalResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-crosstable'],
        params: LichessCrosstableParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessCrosstableResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-enums'],
        params: LichessEnumsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessEnumsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-fide-player'],
        params: LichessFidePlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessFidePlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-fide-ratings'],
        params: LichessFideRatingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessFideRatingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-fide-search'],
        params: LichessFideSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessFideSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-game'],
        params: LichessGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-leaderboard'],
        params: LichessLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessLeaderboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-leaderboards'],
        params: LichessLeaderboardsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessLeaderboardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-opening-masters'],
        params: LichessOpeningMastersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessOpeningMastersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-player-autocomplete'],
        params: LichessPlayerAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPlayerAutocompleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-puzzle'],
        params: LichessPuzzleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-puzzle-batch'],
        params: LichessPuzzleBatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleBatchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-puzzle-daily'],
        params: LichessPuzzleDailyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleDailyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-puzzle-many'],
        params: LichessPuzzleManyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleManyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-puzzle-next'],
        params: LichessPuzzleNextParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleNextResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-puzzle-themes'],
        params: LichessPuzzleThemesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleThemesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-simuls'],
        params: LichessSimulsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSimulsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-streamers'],
        params: LichessStreamersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessStreamersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-studies'],
        params: LichessStudiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessStudiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-study-chapter-pgn'],
        params: LichessStudyChapterPgnParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessStudyChapterPgnResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-study-pgn'],
        params: LichessStudyPgnParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessStudyPgnResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-swiss'],
        params: LichessSwissParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSwissResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-swiss-games'],
        params: LichessSwissGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSwissGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-swiss-results'],
        params: LichessSwissResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSwissResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-swiss-trf'],
        params: LichessSwissTrfParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSwissTrfResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-tablebase'],
        params: LichessTablebaseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTablebaseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-team'],
        params: LichessTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-team-arena'],
        params: LichessTeamArenaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamArenaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-team-swiss'],
        params: LichessTeamSwissParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamSwissResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-teams'],
        params: LichessTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-teams-search'],
        params: LichessTeamsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-tournament'],
        params: LichessTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-tournament-games'],
        params: LichessTournamentGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-tournament-results'],
        params: LichessTournamentResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-tournament-teams'],
        params: LichessTournamentTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-tournaments'],
        params: LichessTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-tv-channels'],
        params: LichessTvChannelsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTvChannelsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-tv-games'],
        params: LichessTvGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTvGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-user'],
        params: LichessUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-user-activity'],
        params: LichessUserActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-user-current-game'],
        params: LichessUserCurrentGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserCurrentGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-user-games'],
        params: LichessUserGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-user-perf'],
        params: LichessUserPerfParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserPerfResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-user-rating-history'],
        params: LichessUserRatingHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserRatingHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-user-tournaments-created'],
        params: LichessUserTournamentsCreatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserTournamentsCreatedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-user-tournaments-played'],
        params: LichessUserTournamentsPlayedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserTournamentsPlayedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-users-status'],
        params: LichessUsersStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUsersStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['lichess-version'],
        params: LichessVersionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessVersionResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcast'],
        params: LichessBroadcastParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcast-pgn'],
        params: LichessBroadcastPgnParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastPgnResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcast-player'],
        params: LichessBroadcastPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcast-players'],
        params: LichessBroadcastPlayersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastPlayersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcast-round'],
        params: LichessBroadcastRoundParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastRoundResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcast-round-pgn'],
        params: LichessBroadcastRoundPgnParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastRoundPgnResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcast-teams'],
        params: LichessBroadcastTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcasts'],
        params: LichessBroadcastsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcasts-by-user'],
        params: LichessBroadcastsByUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastsByUserResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcasts-search'],
        params: LichessBroadcastsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-broadcasts-top'],
        params: LichessBroadcastsTopParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessBroadcastsTopResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-cloud-eval'],
        params: LichessCloudEvalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessCloudEvalResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-crosstable'],
        params: LichessCrosstableParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessCrosstableResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-enums'],
        params: LichessEnumsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessEnumsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-fide-player'],
        params: LichessFidePlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessFidePlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-fide-ratings'],
        params: LichessFideRatingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessFideRatingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-fide-search'],
        params: LichessFideSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessFideSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-game'],
        params: LichessGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-leaderboard'],
        params: LichessLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessLeaderboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-leaderboards'],
        params: LichessLeaderboardsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessLeaderboardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-opening-masters'],
        params: LichessOpeningMastersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessOpeningMastersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-player-autocomplete'],
        params: LichessPlayerAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPlayerAutocompleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-puzzle'],
        params: LichessPuzzleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-puzzle-batch'],
        params: LichessPuzzleBatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleBatchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-puzzle-daily'],
        params: LichessPuzzleDailyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleDailyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-puzzle-many'],
        params: LichessPuzzleManyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleManyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-puzzle-next'],
        params: LichessPuzzleNextParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleNextResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-puzzle-themes'],
        params: LichessPuzzleThemesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessPuzzleThemesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-simuls'],
        params: LichessSimulsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSimulsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-streamers'],
        params: LichessStreamersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessStreamersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-studies'],
        params: LichessStudiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessStudiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-study-chapter-pgn'],
        params: LichessStudyChapterPgnParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessStudyChapterPgnResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-study-pgn'],
        params: LichessStudyPgnParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessStudyPgnResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-swiss'],
        params: LichessSwissParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSwissResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-swiss-games'],
        params: LichessSwissGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSwissGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-swiss-results'],
        params: LichessSwissResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSwissResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-swiss-trf'],
        params: LichessSwissTrfParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessSwissTrfResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-tablebase'],
        params: LichessTablebaseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTablebaseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-team'],
        params: LichessTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-team-arena'],
        params: LichessTeamArenaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamArenaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-team-swiss'],
        params: LichessTeamSwissParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamSwissResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-teams'],
        params: LichessTeamsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-teams-search'],
        params: LichessTeamsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTeamsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-tournament'],
        params: LichessTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-tournament-games'],
        params: LichessTournamentGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-tournament-results'],
        params: LichessTournamentResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-tournament-teams'],
        params: LichessTournamentTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-tournaments'],
        params: LichessTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTournamentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-tv-channels'],
        params: LichessTvChannelsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTvChannelsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-tv-games'],
        params: LichessTvGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessTvGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-user'],
        params: LichessUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-user-activity'],
        params: LichessUserActivityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-user-current-game'],
        params: LichessUserCurrentGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserCurrentGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-user-games'],
        params: LichessUserGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-user-perf'],
        params: LichessUserPerfParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserPerfResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-user-rating-history'],
        params: LichessUserRatingHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserRatingHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-user-tournaments-created'],
        params: LichessUserTournamentsCreatedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserTournamentsCreatedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-user-tournaments-played'],
        params: LichessUserTournamentsPlayedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUserTournamentsPlayedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-users-status'],
        params: LichessUsersStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessUsersStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['lichess-version'],
        params: LichessVersionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LichessVersionResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class LichessClient(CrawloraClient):
    def __enter__(self) -> LichessClient: ...
    @overload
    def broadcast(self, **params: Unpack[LichessBroadcastStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast(self, **params: Unpack[LichessBroadcastTextResponseParams]) -> str: ...
    @overload
    def broadcast(self, **params: Unpack[LichessBroadcastDefaultParams]) -> LichessBroadcastResponse: ...
    @overload
    def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnTextResponseParams]) -> str: ...
    @overload
    def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnDefaultParams]) -> LichessBroadcastPgnResponse: ...
    @overload
    def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerTextResponseParams]) -> str: ...
    @overload
    def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerDefaultParams]) -> LichessBroadcastPlayerResponse: ...
    @overload
    def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersTextResponseParams]) -> str: ...
    @overload
    def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersDefaultParams]) -> LichessBroadcastPlayersResponse: ...
    @overload
    def broadcast_round(self, **params: Unpack[LichessBroadcastRoundStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_round(self, **params: Unpack[LichessBroadcastRoundTextResponseParams]) -> str: ...
    @overload
    def broadcast_round(self, **params: Unpack[LichessBroadcastRoundDefaultParams]) -> LichessBroadcastRoundResponse: ...
    @overload
    def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnTextResponseParams]) -> str: ...
    @overload
    def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnDefaultParams]) -> LichessBroadcastRoundPgnResponse: ...
    @overload
    def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsTextResponseParams]) -> str: ...
    @overload
    def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsDefaultParams]) -> LichessBroadcastTeamsResponse: ...
    @overload
    def broadcasts(self, **params: Unpack[LichessBroadcastsStreamParams]) -> BinaryIO: ...
    @overload
    def broadcasts(self, **params: Unpack[LichessBroadcastsTextResponseParams]) -> str: ...
    @overload
    def broadcasts(self, **params: Unpack[LichessBroadcastsDefaultParams]) -> LichessBroadcastsResponse: ...
    @overload
    def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserStreamParams]) -> BinaryIO: ...
    @overload
    def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserTextResponseParams]) -> str: ...
    @overload
    def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserDefaultParams]) -> LichessBroadcastsByUserResponse: ...
    @overload
    def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchTextResponseParams]) -> str: ...
    @overload
    def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchDefaultParams]) -> LichessBroadcastsSearchResponse: ...
    @overload
    def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopStreamParams]) -> BinaryIO: ...
    @overload
    def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopTextResponseParams]) -> str: ...
    @overload
    def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopDefaultParams]) -> LichessBroadcastsTopResponse: ...
    @overload
    def cloud_eval(self, **params: Unpack[LichessCloudEvalStreamParams]) -> BinaryIO: ...
    @overload
    def cloud_eval(self, **params: Unpack[LichessCloudEvalTextResponseParams]) -> str: ...
    @overload
    def cloud_eval(self, **params: Unpack[LichessCloudEvalDefaultParams]) -> LichessCloudEvalResponse: ...
    @overload
    def crosstable(self, **params: Unpack[LichessCrosstableStreamParams]) -> BinaryIO: ...
    @overload
    def crosstable(self, **params: Unpack[LichessCrosstableTextResponseParams]) -> str: ...
    @overload
    def crosstable(self, **params: Unpack[LichessCrosstableDefaultParams]) -> LichessCrosstableResponse: ...
    @overload
    def enums(self, **params: Unpack[LichessEnumsStreamParams]) -> BinaryIO: ...
    @overload
    def enums(self, **params: Unpack[LichessEnumsTextResponseParams]) -> str: ...
    @overload
    def enums(self, **params: Unpack[LichessEnumsDefaultParams]) -> LichessEnumsResponse: ...
    @overload
    def fide_player(self, **params: Unpack[LichessFidePlayerStreamParams]) -> BinaryIO: ...
    @overload
    def fide_player(self, **params: Unpack[LichessFidePlayerTextResponseParams]) -> str: ...
    @overload
    def fide_player(self, **params: Unpack[LichessFidePlayerDefaultParams]) -> LichessFidePlayerResponse: ...
    @overload
    def fide_ratings(self, **params: Unpack[LichessFideRatingsStreamParams]) -> BinaryIO: ...
    @overload
    def fide_ratings(self, **params: Unpack[LichessFideRatingsTextResponseParams]) -> str: ...
    @overload
    def fide_ratings(self, **params: Unpack[LichessFideRatingsDefaultParams]) -> LichessFideRatingsResponse: ...
    @overload
    def fide_search(self, **params: Unpack[LichessFideSearchStreamParams]) -> BinaryIO: ...
    @overload
    def fide_search(self, **params: Unpack[LichessFideSearchTextResponseParams]) -> str: ...
    @overload
    def fide_search(self, **params: Unpack[LichessFideSearchDefaultParams]) -> LichessFideSearchResponse: ...
    @overload
    def game(self, **params: Unpack[LichessGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[LichessGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[LichessGameDefaultParams]) -> LichessGameResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[LichessLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[LichessLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[LichessLeaderboardDefaultParams]) -> LichessLeaderboardResponse: ...
    @overload
    def leaderboards(self, **params: Unpack[LichessLeaderboardsStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboards(self, **params: Unpack[LichessLeaderboardsTextResponseParams]) -> str: ...
    @overload
    def leaderboards(self, **params: Unpack[LichessLeaderboardsDefaultParams]) -> LichessLeaderboardsResponse: ...
    @overload
    def opening_masters(self, **params: Unpack[LichessOpeningMastersStreamParams]) -> BinaryIO: ...
    @overload
    def opening_masters(self, **params: Unpack[LichessOpeningMastersTextResponseParams]) -> str: ...
    @overload
    def opening_masters(self, **params: Unpack[LichessOpeningMastersDefaultParams]) -> LichessOpeningMastersResponse: ...
    @overload
    def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteTextResponseParams]) -> str: ...
    @overload
    def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteDefaultParams]) -> LichessPlayerAutocompleteResponse: ...
    @overload
    def puzzle(self, **params: Unpack[LichessPuzzleStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle(self, **params: Unpack[LichessPuzzleTextResponseParams]) -> str: ...
    @overload
    def puzzle(self, **params: Unpack[LichessPuzzleDefaultParams]) -> LichessPuzzleResponse: ...
    @overload
    def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchTextResponseParams]) -> str: ...
    @overload
    def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchDefaultParams]) -> LichessPuzzleBatchResponse: ...
    @overload
    def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyTextResponseParams]) -> str: ...
    @overload
    def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyDefaultParams]) -> LichessPuzzleDailyResponse: ...
    @overload
    def puzzle_many(self, **params: Unpack[LichessPuzzleManyStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_many(self, **params: Unpack[LichessPuzzleManyTextResponseParams]) -> str: ...
    @overload
    def puzzle_many(self, **params: Unpack[LichessPuzzleManyDefaultParams]) -> LichessPuzzleManyResponse: ...
    @overload
    def puzzle_next(self, **params: Unpack[LichessPuzzleNextStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_next(self, **params: Unpack[LichessPuzzleNextTextResponseParams]) -> str: ...
    @overload
    def puzzle_next(self, **params: Unpack[LichessPuzzleNextDefaultParams]) -> LichessPuzzleNextResponse: ...
    @overload
    def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesStreamParams]) -> BinaryIO: ...
    @overload
    def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesTextResponseParams]) -> str: ...
    @overload
    def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesDefaultParams]) -> LichessPuzzleThemesResponse: ...
    @overload
    def simuls(self, **params: Unpack[LichessSimulsStreamParams]) -> BinaryIO: ...
    @overload
    def simuls(self, **params: Unpack[LichessSimulsTextResponseParams]) -> str: ...
    @overload
    def simuls(self, **params: Unpack[LichessSimulsDefaultParams]) -> LichessSimulsResponse: ...
    @overload
    def streamers(self, **params: Unpack[LichessStreamersStreamParams]) -> BinaryIO: ...
    @overload
    def streamers(self, **params: Unpack[LichessStreamersTextResponseParams]) -> str: ...
    @overload
    def streamers(self, **params: Unpack[LichessStreamersDefaultParams]) -> LichessStreamersResponse: ...
    @overload
    def studies(self, **params: Unpack[LichessStudiesStreamParams]) -> BinaryIO: ...
    @overload
    def studies(self, **params: Unpack[LichessStudiesTextResponseParams]) -> str: ...
    @overload
    def studies(self, **params: Unpack[LichessStudiesDefaultParams]) -> LichessStudiesResponse: ...
    @overload
    def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnStreamParams]) -> BinaryIO: ...
    @overload
    def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnTextResponseParams]) -> str: ...
    @overload
    def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnDefaultParams]) -> LichessStudyChapterPgnResponse: ...
    @overload
    def study_pgn(self, **params: Unpack[LichessStudyPgnStreamParams]) -> BinaryIO: ...
    @overload
    def study_pgn(self, **params: Unpack[LichessStudyPgnTextResponseParams]) -> str: ...
    @overload
    def study_pgn(self, **params: Unpack[LichessStudyPgnDefaultParams]) -> LichessStudyPgnResponse: ...
    @overload
    def swiss(self, **params: Unpack[LichessSwissStreamParams]) -> BinaryIO: ...
    @overload
    def swiss(self, **params: Unpack[LichessSwissTextResponseParams]) -> str: ...
    @overload
    def swiss(self, **params: Unpack[LichessSwissDefaultParams]) -> LichessSwissResponse: ...
    @overload
    def swiss_games(self, **params: Unpack[LichessSwissGamesStreamParams]) -> BinaryIO: ...
    @overload
    def swiss_games(self, **params: Unpack[LichessSwissGamesTextResponseParams]) -> str: ...
    @overload
    def swiss_games(self, **params: Unpack[LichessSwissGamesDefaultParams]) -> LichessSwissGamesResponse: ...
    @overload
    def swiss_results(self, **params: Unpack[LichessSwissResultsStreamParams]) -> BinaryIO: ...
    @overload
    def swiss_results(self, **params: Unpack[LichessSwissResultsTextResponseParams]) -> str: ...
    @overload
    def swiss_results(self, **params: Unpack[LichessSwissResultsDefaultParams]) -> LichessSwissResultsResponse: ...
    @overload
    def swiss_trf(self, **params: Unpack[LichessSwissTrfStreamParams]) -> BinaryIO: ...
    @overload
    def swiss_trf(self, **params: Unpack[LichessSwissTrfTextResponseParams]) -> str: ...
    @overload
    def swiss_trf(self, **params: Unpack[LichessSwissTrfDefaultParams]) -> LichessSwissTrfResponse: ...
    @overload
    def tablebase(self, **params: Unpack[LichessTablebaseStreamParams]) -> BinaryIO: ...
    @overload
    def tablebase(self, **params: Unpack[LichessTablebaseTextResponseParams]) -> str: ...
    @overload
    def tablebase(self, **params: Unpack[LichessTablebaseDefaultParams]) -> LichessTablebaseResponse: ...
    @overload
    def team(self, **params: Unpack[LichessTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[LichessTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[LichessTeamDefaultParams]) -> LichessTeamResponse: ...
    @overload
    def team_arena(self, **params: Unpack[LichessTeamArenaStreamParams]) -> BinaryIO: ...
    @overload
    def team_arena(self, **params: Unpack[LichessTeamArenaTextResponseParams]) -> str: ...
    @overload
    def team_arena(self, **params: Unpack[LichessTeamArenaDefaultParams]) -> LichessTeamArenaResponse: ...
    @overload
    def team_swiss(self, **params: Unpack[LichessTeamSwissStreamParams]) -> BinaryIO: ...
    @overload
    def team_swiss(self, **params: Unpack[LichessTeamSwissTextResponseParams]) -> str: ...
    @overload
    def team_swiss(self, **params: Unpack[LichessTeamSwissDefaultParams]) -> LichessTeamSwissResponse: ...
    @overload
    def teams(self, **params: Unpack[LichessTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[LichessTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[LichessTeamsDefaultParams]) -> LichessTeamsResponse: ...
    @overload
    def teams_search(self, **params: Unpack[LichessTeamsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def teams_search(self, **params: Unpack[LichessTeamsSearchTextResponseParams]) -> str: ...
    @overload
    def teams_search(self, **params: Unpack[LichessTeamsSearchDefaultParams]) -> LichessTeamsSearchResponse: ...
    @overload
    def tournament(self, **params: Unpack[LichessTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def tournament(self, **params: Unpack[LichessTournamentTextResponseParams]) -> str: ...
    @overload
    def tournament(self, **params: Unpack[LichessTournamentDefaultParams]) -> LichessTournamentResponse: ...
    @overload
    def tournament_games(self, **params: Unpack[LichessTournamentGamesStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_games(self, **params: Unpack[LichessTournamentGamesTextResponseParams]) -> str: ...
    @overload
    def tournament_games(self, **params: Unpack[LichessTournamentGamesDefaultParams]) -> LichessTournamentGamesResponse: ...
    @overload
    def tournament_results(self, **params: Unpack[LichessTournamentResultsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_results(self, **params: Unpack[LichessTournamentResultsTextResponseParams]) -> str: ...
    @overload
    def tournament_results(self, **params: Unpack[LichessTournamentResultsDefaultParams]) -> LichessTournamentResultsResponse: ...
    @overload
    def tournament_teams(self, **params: Unpack[LichessTournamentTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_teams(self, **params: Unpack[LichessTournamentTeamsTextResponseParams]) -> str: ...
    @overload
    def tournament_teams(self, **params: Unpack[LichessTournamentTeamsDefaultParams]) -> LichessTournamentTeamsResponse: ...
    @overload
    def tournaments(self, **params: Unpack[LichessTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments(self, **params: Unpack[LichessTournamentsTextResponseParams]) -> str: ...
    @overload
    def tournaments(self, **params: Unpack[LichessTournamentsDefaultParams]) -> LichessTournamentsResponse: ...
    @overload
    def tv_channels(self, **params: Unpack[LichessTvChannelsStreamParams]) -> BinaryIO: ...
    @overload
    def tv_channels(self, **params: Unpack[LichessTvChannelsTextResponseParams]) -> str: ...
    @overload
    def tv_channels(self, **params: Unpack[LichessTvChannelsDefaultParams]) -> LichessTvChannelsResponse: ...
    @overload
    def tv_games(self, **params: Unpack[LichessTvGamesStreamParams]) -> BinaryIO: ...
    @overload
    def tv_games(self, **params: Unpack[LichessTvGamesTextResponseParams]) -> str: ...
    @overload
    def tv_games(self, **params: Unpack[LichessTvGamesDefaultParams]) -> LichessTvGamesResponse: ...
    @overload
    def user(self, **params: Unpack[LichessUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[LichessUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[LichessUserDefaultParams]) -> LichessUserResponse: ...
    @overload
    def user_activity(self, **params: Unpack[LichessUserActivityStreamParams]) -> BinaryIO: ...
    @overload
    def user_activity(self, **params: Unpack[LichessUserActivityTextResponseParams]) -> str: ...
    @overload
    def user_activity(self, **params: Unpack[LichessUserActivityDefaultParams]) -> LichessUserActivityResponse: ...
    @overload
    def user_current_game(self, **params: Unpack[LichessUserCurrentGameStreamParams]) -> BinaryIO: ...
    @overload
    def user_current_game(self, **params: Unpack[LichessUserCurrentGameTextResponseParams]) -> str: ...
    @overload
    def user_current_game(self, **params: Unpack[LichessUserCurrentGameDefaultParams]) -> LichessUserCurrentGameResponse: ...
    @overload
    def user_games(self, **params: Unpack[LichessUserGamesStreamParams]) -> BinaryIO: ...
    @overload
    def user_games(self, **params: Unpack[LichessUserGamesTextResponseParams]) -> str: ...
    @overload
    def user_games(self, **params: Unpack[LichessUserGamesDefaultParams]) -> LichessUserGamesResponse: ...
    @overload
    def user_perf(self, **params: Unpack[LichessUserPerfStreamParams]) -> BinaryIO: ...
    @overload
    def user_perf(self, **params: Unpack[LichessUserPerfTextResponseParams]) -> str: ...
    @overload
    def user_perf(self, **params: Unpack[LichessUserPerfDefaultParams]) -> LichessUserPerfResponse: ...
    @overload
    def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryTextResponseParams]) -> str: ...
    @overload
    def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryDefaultParams]) -> LichessUserRatingHistoryResponse: ...
    @overload
    def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedStreamParams]) -> BinaryIO: ...
    @overload
    def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedTextResponseParams]) -> str: ...
    @overload
    def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedDefaultParams]) -> LichessUserTournamentsCreatedResponse: ...
    @overload
    def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedStreamParams]) -> BinaryIO: ...
    @overload
    def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedTextResponseParams]) -> str: ...
    @overload
    def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedDefaultParams]) -> LichessUserTournamentsPlayedResponse: ...
    @overload
    def users_status(self, **params: Unpack[LichessUsersStatusStreamParams]) -> BinaryIO: ...
    @overload
    def users_status(self, **params: Unpack[LichessUsersStatusTextResponseParams]) -> str: ...
    @overload
    def users_status(self, **params: Unpack[LichessUsersStatusDefaultParams]) -> LichessUsersStatusResponse: ...
    @overload
    def version(self, **params: Unpack[LichessVersionStreamParams]) -> BinaryIO: ...
    @overload
    def version(self, **params: Unpack[LichessVersionTextResponseParams]) -> str: ...
    @overload
    def version(self, **params: Unpack[LichessVersionDefaultParams]) -> LichessVersionResponse: ...

class AsyncLichessClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncLichessClient: ...
    lichess: _AsyncLichessGroup
    @overload
    async def broadcast(self, **params: Unpack[LichessBroadcastStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast(self, **params: Unpack[LichessBroadcastTextResponseParams]) -> str: ...
    @overload
    async def broadcast(self, **params: Unpack[LichessBroadcastDefaultParams]) -> LichessBroadcastResponse: ...
    @overload
    async def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnTextResponseParams]) -> str: ...
    @overload
    async def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnDefaultParams]) -> LichessBroadcastPgnResponse: ...
    @overload
    async def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerTextResponseParams]) -> str: ...
    @overload
    async def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerDefaultParams]) -> LichessBroadcastPlayerResponse: ...
    @overload
    async def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersTextResponseParams]) -> str: ...
    @overload
    async def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersDefaultParams]) -> LichessBroadcastPlayersResponse: ...
    @overload
    async def broadcast_round(self, **params: Unpack[LichessBroadcastRoundStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_round(self, **params: Unpack[LichessBroadcastRoundTextResponseParams]) -> str: ...
    @overload
    async def broadcast_round(self, **params: Unpack[LichessBroadcastRoundDefaultParams]) -> LichessBroadcastRoundResponse: ...
    @overload
    async def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnTextResponseParams]) -> str: ...
    @overload
    async def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnDefaultParams]) -> LichessBroadcastRoundPgnResponse: ...
    @overload
    async def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsTextResponseParams]) -> str: ...
    @overload
    async def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsDefaultParams]) -> LichessBroadcastTeamsResponse: ...
    @overload
    async def broadcasts(self, **params: Unpack[LichessBroadcastsStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcasts(self, **params: Unpack[LichessBroadcastsTextResponseParams]) -> str: ...
    @overload
    async def broadcasts(self, **params: Unpack[LichessBroadcastsDefaultParams]) -> LichessBroadcastsResponse: ...
    @overload
    async def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserTextResponseParams]) -> str: ...
    @overload
    async def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserDefaultParams]) -> LichessBroadcastsByUserResponse: ...
    @overload
    async def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchTextResponseParams]) -> str: ...
    @overload
    async def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchDefaultParams]) -> LichessBroadcastsSearchResponse: ...
    @overload
    async def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopTextResponseParams]) -> str: ...
    @overload
    async def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopDefaultParams]) -> LichessBroadcastsTopResponse: ...
    @overload
    async def cloud_eval(self, **params: Unpack[LichessCloudEvalStreamParams]) -> BinaryIO: ...
    @overload
    async def cloud_eval(self, **params: Unpack[LichessCloudEvalTextResponseParams]) -> str: ...
    @overload
    async def cloud_eval(self, **params: Unpack[LichessCloudEvalDefaultParams]) -> LichessCloudEvalResponse: ...
    @overload
    async def crosstable(self, **params: Unpack[LichessCrosstableStreamParams]) -> BinaryIO: ...
    @overload
    async def crosstable(self, **params: Unpack[LichessCrosstableTextResponseParams]) -> str: ...
    @overload
    async def crosstable(self, **params: Unpack[LichessCrosstableDefaultParams]) -> LichessCrosstableResponse: ...
    @overload
    async def enums(self, **params: Unpack[LichessEnumsStreamParams]) -> BinaryIO: ...
    @overload
    async def enums(self, **params: Unpack[LichessEnumsTextResponseParams]) -> str: ...
    @overload
    async def enums(self, **params: Unpack[LichessEnumsDefaultParams]) -> LichessEnumsResponse: ...
    @overload
    async def fide_player(self, **params: Unpack[LichessFidePlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def fide_player(self, **params: Unpack[LichessFidePlayerTextResponseParams]) -> str: ...
    @overload
    async def fide_player(self, **params: Unpack[LichessFidePlayerDefaultParams]) -> LichessFidePlayerResponse: ...
    @overload
    async def fide_ratings(self, **params: Unpack[LichessFideRatingsStreamParams]) -> BinaryIO: ...
    @overload
    async def fide_ratings(self, **params: Unpack[LichessFideRatingsTextResponseParams]) -> str: ...
    @overload
    async def fide_ratings(self, **params: Unpack[LichessFideRatingsDefaultParams]) -> LichessFideRatingsResponse: ...
    @overload
    async def fide_search(self, **params: Unpack[LichessFideSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def fide_search(self, **params: Unpack[LichessFideSearchTextResponseParams]) -> str: ...
    @overload
    async def fide_search(self, **params: Unpack[LichessFideSearchDefaultParams]) -> LichessFideSearchResponse: ...
    @overload
    async def game(self, **params: Unpack[LichessGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[LichessGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[LichessGameDefaultParams]) -> LichessGameResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[LichessLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[LichessLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[LichessLeaderboardDefaultParams]) -> LichessLeaderboardResponse: ...
    @overload
    async def leaderboards(self, **params: Unpack[LichessLeaderboardsStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboards(self, **params: Unpack[LichessLeaderboardsTextResponseParams]) -> str: ...
    @overload
    async def leaderboards(self, **params: Unpack[LichessLeaderboardsDefaultParams]) -> LichessLeaderboardsResponse: ...
    @overload
    async def opening_masters(self, **params: Unpack[LichessOpeningMastersStreamParams]) -> BinaryIO: ...
    @overload
    async def opening_masters(self, **params: Unpack[LichessOpeningMastersTextResponseParams]) -> str: ...
    @overload
    async def opening_masters(self, **params: Unpack[LichessOpeningMastersDefaultParams]) -> LichessOpeningMastersResponse: ...
    @overload
    async def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteDefaultParams]) -> LichessPlayerAutocompleteResponse: ...
    @overload
    async def puzzle(self, **params: Unpack[LichessPuzzleStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle(self, **params: Unpack[LichessPuzzleTextResponseParams]) -> str: ...
    @overload
    async def puzzle(self, **params: Unpack[LichessPuzzleDefaultParams]) -> LichessPuzzleResponse: ...
    @overload
    async def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchTextResponseParams]) -> str: ...
    @overload
    async def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchDefaultParams]) -> LichessPuzzleBatchResponse: ...
    @overload
    async def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyTextResponseParams]) -> str: ...
    @overload
    async def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyDefaultParams]) -> LichessPuzzleDailyResponse: ...
    @overload
    async def puzzle_many(self, **params: Unpack[LichessPuzzleManyStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_many(self, **params: Unpack[LichessPuzzleManyTextResponseParams]) -> str: ...
    @overload
    async def puzzle_many(self, **params: Unpack[LichessPuzzleManyDefaultParams]) -> LichessPuzzleManyResponse: ...
    @overload
    async def puzzle_next(self, **params: Unpack[LichessPuzzleNextStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_next(self, **params: Unpack[LichessPuzzleNextTextResponseParams]) -> str: ...
    @overload
    async def puzzle_next(self, **params: Unpack[LichessPuzzleNextDefaultParams]) -> LichessPuzzleNextResponse: ...
    @overload
    async def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesTextResponseParams]) -> str: ...
    @overload
    async def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesDefaultParams]) -> LichessPuzzleThemesResponse: ...
    @overload
    async def simuls(self, **params: Unpack[LichessSimulsStreamParams]) -> BinaryIO: ...
    @overload
    async def simuls(self, **params: Unpack[LichessSimulsTextResponseParams]) -> str: ...
    @overload
    async def simuls(self, **params: Unpack[LichessSimulsDefaultParams]) -> LichessSimulsResponse: ...
    @overload
    async def streamers(self, **params: Unpack[LichessStreamersStreamParams]) -> BinaryIO: ...
    @overload
    async def streamers(self, **params: Unpack[LichessStreamersTextResponseParams]) -> str: ...
    @overload
    async def streamers(self, **params: Unpack[LichessStreamersDefaultParams]) -> LichessStreamersResponse: ...
    @overload
    async def studies(self, **params: Unpack[LichessStudiesStreamParams]) -> BinaryIO: ...
    @overload
    async def studies(self, **params: Unpack[LichessStudiesTextResponseParams]) -> str: ...
    @overload
    async def studies(self, **params: Unpack[LichessStudiesDefaultParams]) -> LichessStudiesResponse: ...
    @overload
    async def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnStreamParams]) -> BinaryIO: ...
    @overload
    async def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnTextResponseParams]) -> str: ...
    @overload
    async def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnDefaultParams]) -> LichessStudyChapterPgnResponse: ...
    @overload
    async def study_pgn(self, **params: Unpack[LichessStudyPgnStreamParams]) -> BinaryIO: ...
    @overload
    async def study_pgn(self, **params: Unpack[LichessStudyPgnTextResponseParams]) -> str: ...
    @overload
    async def study_pgn(self, **params: Unpack[LichessStudyPgnDefaultParams]) -> LichessStudyPgnResponse: ...
    @overload
    async def swiss(self, **params: Unpack[LichessSwissStreamParams]) -> BinaryIO: ...
    @overload
    async def swiss(self, **params: Unpack[LichessSwissTextResponseParams]) -> str: ...
    @overload
    async def swiss(self, **params: Unpack[LichessSwissDefaultParams]) -> LichessSwissResponse: ...
    @overload
    async def swiss_games(self, **params: Unpack[LichessSwissGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def swiss_games(self, **params: Unpack[LichessSwissGamesTextResponseParams]) -> str: ...
    @overload
    async def swiss_games(self, **params: Unpack[LichessSwissGamesDefaultParams]) -> LichessSwissGamesResponse: ...
    @overload
    async def swiss_results(self, **params: Unpack[LichessSwissResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def swiss_results(self, **params: Unpack[LichessSwissResultsTextResponseParams]) -> str: ...
    @overload
    async def swiss_results(self, **params: Unpack[LichessSwissResultsDefaultParams]) -> LichessSwissResultsResponse: ...
    @overload
    async def swiss_trf(self, **params: Unpack[LichessSwissTrfStreamParams]) -> BinaryIO: ...
    @overload
    async def swiss_trf(self, **params: Unpack[LichessSwissTrfTextResponseParams]) -> str: ...
    @overload
    async def swiss_trf(self, **params: Unpack[LichessSwissTrfDefaultParams]) -> LichessSwissTrfResponse: ...
    @overload
    async def tablebase(self, **params: Unpack[LichessTablebaseStreamParams]) -> BinaryIO: ...
    @overload
    async def tablebase(self, **params: Unpack[LichessTablebaseTextResponseParams]) -> str: ...
    @overload
    async def tablebase(self, **params: Unpack[LichessTablebaseDefaultParams]) -> LichessTablebaseResponse: ...
    @overload
    async def team(self, **params: Unpack[LichessTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[LichessTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[LichessTeamDefaultParams]) -> LichessTeamResponse: ...
    @overload
    async def team_arena(self, **params: Unpack[LichessTeamArenaStreamParams]) -> BinaryIO: ...
    @overload
    async def team_arena(self, **params: Unpack[LichessTeamArenaTextResponseParams]) -> str: ...
    @overload
    async def team_arena(self, **params: Unpack[LichessTeamArenaDefaultParams]) -> LichessTeamArenaResponse: ...
    @overload
    async def team_swiss(self, **params: Unpack[LichessTeamSwissStreamParams]) -> BinaryIO: ...
    @overload
    async def team_swiss(self, **params: Unpack[LichessTeamSwissTextResponseParams]) -> str: ...
    @overload
    async def team_swiss(self, **params: Unpack[LichessTeamSwissDefaultParams]) -> LichessTeamSwissResponse: ...
    @overload
    async def teams(self, **params: Unpack[LichessTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[LichessTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[LichessTeamsDefaultParams]) -> LichessTeamsResponse: ...
    @overload
    async def teams_search(self, **params: Unpack[LichessTeamsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def teams_search(self, **params: Unpack[LichessTeamsSearchTextResponseParams]) -> str: ...
    @overload
    async def teams_search(self, **params: Unpack[LichessTeamsSearchDefaultParams]) -> LichessTeamsSearchResponse: ...
    @overload
    async def tournament(self, **params: Unpack[LichessTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament(self, **params: Unpack[LichessTournamentTextResponseParams]) -> str: ...
    @overload
    async def tournament(self, **params: Unpack[LichessTournamentDefaultParams]) -> LichessTournamentResponse: ...
    @overload
    async def tournament_games(self, **params: Unpack[LichessTournamentGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_games(self, **params: Unpack[LichessTournamentGamesTextResponseParams]) -> str: ...
    @overload
    async def tournament_games(self, **params: Unpack[LichessTournamentGamesDefaultParams]) -> LichessTournamentGamesResponse: ...
    @overload
    async def tournament_results(self, **params: Unpack[LichessTournamentResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_results(self, **params: Unpack[LichessTournamentResultsTextResponseParams]) -> str: ...
    @overload
    async def tournament_results(self, **params: Unpack[LichessTournamentResultsDefaultParams]) -> LichessTournamentResultsResponse: ...
    @overload
    async def tournament_teams(self, **params: Unpack[LichessTournamentTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_teams(self, **params: Unpack[LichessTournamentTeamsTextResponseParams]) -> str: ...
    @overload
    async def tournament_teams(self, **params: Unpack[LichessTournamentTeamsDefaultParams]) -> LichessTournamentTeamsResponse: ...
    @overload
    async def tournaments(self, **params: Unpack[LichessTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments(self, **params: Unpack[LichessTournamentsTextResponseParams]) -> str: ...
    @overload
    async def tournaments(self, **params: Unpack[LichessTournamentsDefaultParams]) -> LichessTournamentsResponse: ...
    @overload
    async def tv_channels(self, **params: Unpack[LichessTvChannelsStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_channels(self, **params: Unpack[LichessTvChannelsTextResponseParams]) -> str: ...
    @overload
    async def tv_channels(self, **params: Unpack[LichessTvChannelsDefaultParams]) -> LichessTvChannelsResponse: ...
    @overload
    async def tv_games(self, **params: Unpack[LichessTvGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_games(self, **params: Unpack[LichessTvGamesTextResponseParams]) -> str: ...
    @overload
    async def tv_games(self, **params: Unpack[LichessTvGamesDefaultParams]) -> LichessTvGamesResponse: ...
    @overload
    async def user(self, **params: Unpack[LichessUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[LichessUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[LichessUserDefaultParams]) -> LichessUserResponse: ...
    @overload
    async def user_activity(self, **params: Unpack[LichessUserActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def user_activity(self, **params: Unpack[LichessUserActivityTextResponseParams]) -> str: ...
    @overload
    async def user_activity(self, **params: Unpack[LichessUserActivityDefaultParams]) -> LichessUserActivityResponse: ...
    @overload
    async def user_current_game(self, **params: Unpack[LichessUserCurrentGameStreamParams]) -> BinaryIO: ...
    @overload
    async def user_current_game(self, **params: Unpack[LichessUserCurrentGameTextResponseParams]) -> str: ...
    @overload
    async def user_current_game(self, **params: Unpack[LichessUserCurrentGameDefaultParams]) -> LichessUserCurrentGameResponse: ...
    @overload
    async def user_games(self, **params: Unpack[LichessUserGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def user_games(self, **params: Unpack[LichessUserGamesTextResponseParams]) -> str: ...
    @overload
    async def user_games(self, **params: Unpack[LichessUserGamesDefaultParams]) -> LichessUserGamesResponse: ...
    @overload
    async def user_perf(self, **params: Unpack[LichessUserPerfStreamParams]) -> BinaryIO: ...
    @overload
    async def user_perf(self, **params: Unpack[LichessUserPerfTextResponseParams]) -> str: ...
    @overload
    async def user_perf(self, **params: Unpack[LichessUserPerfDefaultParams]) -> LichessUserPerfResponse: ...
    @overload
    async def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryTextResponseParams]) -> str: ...
    @overload
    async def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryDefaultParams]) -> LichessUserRatingHistoryResponse: ...
    @overload
    async def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedStreamParams]) -> BinaryIO: ...
    @overload
    async def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedTextResponseParams]) -> str: ...
    @overload
    async def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedDefaultParams]) -> LichessUserTournamentsCreatedResponse: ...
    @overload
    async def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedStreamParams]) -> BinaryIO: ...
    @overload
    async def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedTextResponseParams]) -> str: ...
    @overload
    async def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedDefaultParams]) -> LichessUserTournamentsPlayedResponse: ...
    @overload
    async def users_status(self, **params: Unpack[LichessUsersStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def users_status(self, **params: Unpack[LichessUsersStatusTextResponseParams]) -> str: ...
    @overload
    async def users_status(self, **params: Unpack[LichessUsersStatusDefaultParams]) -> LichessUsersStatusResponse: ...
    @overload
    async def version(self, **params: Unpack[LichessVersionStreamParams]) -> BinaryIO: ...
    @overload
    async def version(self, **params: Unpack[LichessVersionTextResponseParams]) -> str: ...
    @overload
    async def version(self, **params: Unpack[LichessVersionDefaultParams]) -> LichessVersionResponse: ...

class _AsyncLichessGroup:
    @overload
    async def broadcast(self, **params: Unpack[LichessBroadcastStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast(self, **params: Unpack[LichessBroadcastTextResponseParams]) -> str: ...
    @overload
    async def broadcast(self, **params: Unpack[LichessBroadcastDefaultParams]) -> LichessBroadcastResponse: ...
    @overload
    async def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnTextResponseParams]) -> str: ...
    @overload
    async def broadcast_pgn(self, **params: Unpack[LichessBroadcastPgnDefaultParams]) -> LichessBroadcastPgnResponse: ...
    @overload
    async def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerTextResponseParams]) -> str: ...
    @overload
    async def broadcast_player(self, **params: Unpack[LichessBroadcastPlayerDefaultParams]) -> LichessBroadcastPlayerResponse: ...
    @overload
    async def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersTextResponseParams]) -> str: ...
    @overload
    async def broadcast_players(self, **params: Unpack[LichessBroadcastPlayersDefaultParams]) -> LichessBroadcastPlayersResponse: ...
    @overload
    async def broadcast_round(self, **params: Unpack[LichessBroadcastRoundStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_round(self, **params: Unpack[LichessBroadcastRoundTextResponseParams]) -> str: ...
    @overload
    async def broadcast_round(self, **params: Unpack[LichessBroadcastRoundDefaultParams]) -> LichessBroadcastRoundResponse: ...
    @overload
    async def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnTextResponseParams]) -> str: ...
    @overload
    async def broadcast_round_pgn(self, **params: Unpack[LichessBroadcastRoundPgnDefaultParams]) -> LichessBroadcastRoundPgnResponse: ...
    @overload
    async def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsTextResponseParams]) -> str: ...
    @overload
    async def broadcast_teams(self, **params: Unpack[LichessBroadcastTeamsDefaultParams]) -> LichessBroadcastTeamsResponse: ...
    @overload
    async def broadcasts(self, **params: Unpack[LichessBroadcastsStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcasts(self, **params: Unpack[LichessBroadcastsTextResponseParams]) -> str: ...
    @overload
    async def broadcasts(self, **params: Unpack[LichessBroadcastsDefaultParams]) -> LichessBroadcastsResponse: ...
    @overload
    async def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserTextResponseParams]) -> str: ...
    @overload
    async def broadcasts_by_user(self, **params: Unpack[LichessBroadcastsByUserDefaultParams]) -> LichessBroadcastsByUserResponse: ...
    @overload
    async def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchTextResponseParams]) -> str: ...
    @overload
    async def broadcasts_search(self, **params: Unpack[LichessBroadcastsSearchDefaultParams]) -> LichessBroadcastsSearchResponse: ...
    @overload
    async def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopStreamParams]) -> BinaryIO: ...
    @overload
    async def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopTextResponseParams]) -> str: ...
    @overload
    async def broadcasts_top(self, **params: Unpack[LichessBroadcastsTopDefaultParams]) -> LichessBroadcastsTopResponse: ...
    @overload
    async def cloud_eval(self, **params: Unpack[LichessCloudEvalStreamParams]) -> BinaryIO: ...
    @overload
    async def cloud_eval(self, **params: Unpack[LichessCloudEvalTextResponseParams]) -> str: ...
    @overload
    async def cloud_eval(self, **params: Unpack[LichessCloudEvalDefaultParams]) -> LichessCloudEvalResponse: ...
    @overload
    async def crosstable(self, **params: Unpack[LichessCrosstableStreamParams]) -> BinaryIO: ...
    @overload
    async def crosstable(self, **params: Unpack[LichessCrosstableTextResponseParams]) -> str: ...
    @overload
    async def crosstable(self, **params: Unpack[LichessCrosstableDefaultParams]) -> LichessCrosstableResponse: ...
    @overload
    async def enums(self, **params: Unpack[LichessEnumsStreamParams]) -> BinaryIO: ...
    @overload
    async def enums(self, **params: Unpack[LichessEnumsTextResponseParams]) -> str: ...
    @overload
    async def enums(self, **params: Unpack[LichessEnumsDefaultParams]) -> LichessEnumsResponse: ...
    @overload
    async def fide_player(self, **params: Unpack[LichessFidePlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def fide_player(self, **params: Unpack[LichessFidePlayerTextResponseParams]) -> str: ...
    @overload
    async def fide_player(self, **params: Unpack[LichessFidePlayerDefaultParams]) -> LichessFidePlayerResponse: ...
    @overload
    async def fide_ratings(self, **params: Unpack[LichessFideRatingsStreamParams]) -> BinaryIO: ...
    @overload
    async def fide_ratings(self, **params: Unpack[LichessFideRatingsTextResponseParams]) -> str: ...
    @overload
    async def fide_ratings(self, **params: Unpack[LichessFideRatingsDefaultParams]) -> LichessFideRatingsResponse: ...
    @overload
    async def fide_search(self, **params: Unpack[LichessFideSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def fide_search(self, **params: Unpack[LichessFideSearchTextResponseParams]) -> str: ...
    @overload
    async def fide_search(self, **params: Unpack[LichessFideSearchDefaultParams]) -> LichessFideSearchResponse: ...
    @overload
    async def game(self, **params: Unpack[LichessGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[LichessGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[LichessGameDefaultParams]) -> LichessGameResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[LichessLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[LichessLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[LichessLeaderboardDefaultParams]) -> LichessLeaderboardResponse: ...
    @overload
    async def leaderboards(self, **params: Unpack[LichessLeaderboardsStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboards(self, **params: Unpack[LichessLeaderboardsTextResponseParams]) -> str: ...
    @overload
    async def leaderboards(self, **params: Unpack[LichessLeaderboardsDefaultParams]) -> LichessLeaderboardsResponse: ...
    @overload
    async def opening_masters(self, **params: Unpack[LichessOpeningMastersStreamParams]) -> BinaryIO: ...
    @overload
    async def opening_masters(self, **params: Unpack[LichessOpeningMastersTextResponseParams]) -> str: ...
    @overload
    async def opening_masters(self, **params: Unpack[LichessOpeningMastersDefaultParams]) -> LichessOpeningMastersResponse: ...
    @overload
    async def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def player_autocomplete(self, **params: Unpack[LichessPlayerAutocompleteDefaultParams]) -> LichessPlayerAutocompleteResponse: ...
    @overload
    async def puzzle(self, **params: Unpack[LichessPuzzleStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle(self, **params: Unpack[LichessPuzzleTextResponseParams]) -> str: ...
    @overload
    async def puzzle(self, **params: Unpack[LichessPuzzleDefaultParams]) -> LichessPuzzleResponse: ...
    @overload
    async def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchTextResponseParams]) -> str: ...
    @overload
    async def puzzle_batch(self, **params: Unpack[LichessPuzzleBatchDefaultParams]) -> LichessPuzzleBatchResponse: ...
    @overload
    async def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyTextResponseParams]) -> str: ...
    @overload
    async def puzzle_daily(self, **params: Unpack[LichessPuzzleDailyDefaultParams]) -> LichessPuzzleDailyResponse: ...
    @overload
    async def puzzle_many(self, **params: Unpack[LichessPuzzleManyStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_many(self, **params: Unpack[LichessPuzzleManyTextResponseParams]) -> str: ...
    @overload
    async def puzzle_many(self, **params: Unpack[LichessPuzzleManyDefaultParams]) -> LichessPuzzleManyResponse: ...
    @overload
    async def puzzle_next(self, **params: Unpack[LichessPuzzleNextStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_next(self, **params: Unpack[LichessPuzzleNextTextResponseParams]) -> str: ...
    @overload
    async def puzzle_next(self, **params: Unpack[LichessPuzzleNextDefaultParams]) -> LichessPuzzleNextResponse: ...
    @overload
    async def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesStreamParams]) -> BinaryIO: ...
    @overload
    async def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesTextResponseParams]) -> str: ...
    @overload
    async def puzzle_themes(self, **params: Unpack[LichessPuzzleThemesDefaultParams]) -> LichessPuzzleThemesResponse: ...
    @overload
    async def simuls(self, **params: Unpack[LichessSimulsStreamParams]) -> BinaryIO: ...
    @overload
    async def simuls(self, **params: Unpack[LichessSimulsTextResponseParams]) -> str: ...
    @overload
    async def simuls(self, **params: Unpack[LichessSimulsDefaultParams]) -> LichessSimulsResponse: ...
    @overload
    async def streamers(self, **params: Unpack[LichessStreamersStreamParams]) -> BinaryIO: ...
    @overload
    async def streamers(self, **params: Unpack[LichessStreamersTextResponseParams]) -> str: ...
    @overload
    async def streamers(self, **params: Unpack[LichessStreamersDefaultParams]) -> LichessStreamersResponse: ...
    @overload
    async def studies(self, **params: Unpack[LichessStudiesStreamParams]) -> BinaryIO: ...
    @overload
    async def studies(self, **params: Unpack[LichessStudiesTextResponseParams]) -> str: ...
    @overload
    async def studies(self, **params: Unpack[LichessStudiesDefaultParams]) -> LichessStudiesResponse: ...
    @overload
    async def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnStreamParams]) -> BinaryIO: ...
    @overload
    async def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnTextResponseParams]) -> str: ...
    @overload
    async def study_chapter_pgn(self, **params: Unpack[LichessStudyChapterPgnDefaultParams]) -> LichessStudyChapterPgnResponse: ...
    @overload
    async def study_pgn(self, **params: Unpack[LichessStudyPgnStreamParams]) -> BinaryIO: ...
    @overload
    async def study_pgn(self, **params: Unpack[LichessStudyPgnTextResponseParams]) -> str: ...
    @overload
    async def study_pgn(self, **params: Unpack[LichessStudyPgnDefaultParams]) -> LichessStudyPgnResponse: ...
    @overload
    async def swiss(self, **params: Unpack[LichessSwissStreamParams]) -> BinaryIO: ...
    @overload
    async def swiss(self, **params: Unpack[LichessSwissTextResponseParams]) -> str: ...
    @overload
    async def swiss(self, **params: Unpack[LichessSwissDefaultParams]) -> LichessSwissResponse: ...
    @overload
    async def swiss_games(self, **params: Unpack[LichessSwissGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def swiss_games(self, **params: Unpack[LichessSwissGamesTextResponseParams]) -> str: ...
    @overload
    async def swiss_games(self, **params: Unpack[LichessSwissGamesDefaultParams]) -> LichessSwissGamesResponse: ...
    @overload
    async def swiss_results(self, **params: Unpack[LichessSwissResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def swiss_results(self, **params: Unpack[LichessSwissResultsTextResponseParams]) -> str: ...
    @overload
    async def swiss_results(self, **params: Unpack[LichessSwissResultsDefaultParams]) -> LichessSwissResultsResponse: ...
    @overload
    async def swiss_trf(self, **params: Unpack[LichessSwissTrfStreamParams]) -> BinaryIO: ...
    @overload
    async def swiss_trf(self, **params: Unpack[LichessSwissTrfTextResponseParams]) -> str: ...
    @overload
    async def swiss_trf(self, **params: Unpack[LichessSwissTrfDefaultParams]) -> LichessSwissTrfResponse: ...
    @overload
    async def tablebase(self, **params: Unpack[LichessTablebaseStreamParams]) -> BinaryIO: ...
    @overload
    async def tablebase(self, **params: Unpack[LichessTablebaseTextResponseParams]) -> str: ...
    @overload
    async def tablebase(self, **params: Unpack[LichessTablebaseDefaultParams]) -> LichessTablebaseResponse: ...
    @overload
    async def team(self, **params: Unpack[LichessTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[LichessTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[LichessTeamDefaultParams]) -> LichessTeamResponse: ...
    @overload
    async def team_arena(self, **params: Unpack[LichessTeamArenaStreamParams]) -> BinaryIO: ...
    @overload
    async def team_arena(self, **params: Unpack[LichessTeamArenaTextResponseParams]) -> str: ...
    @overload
    async def team_arena(self, **params: Unpack[LichessTeamArenaDefaultParams]) -> LichessTeamArenaResponse: ...
    @overload
    async def team_swiss(self, **params: Unpack[LichessTeamSwissStreamParams]) -> BinaryIO: ...
    @overload
    async def team_swiss(self, **params: Unpack[LichessTeamSwissTextResponseParams]) -> str: ...
    @overload
    async def team_swiss(self, **params: Unpack[LichessTeamSwissDefaultParams]) -> LichessTeamSwissResponse: ...
    @overload
    async def teams(self, **params: Unpack[LichessTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[LichessTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[LichessTeamsDefaultParams]) -> LichessTeamsResponse: ...
    @overload
    async def teams_search(self, **params: Unpack[LichessTeamsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def teams_search(self, **params: Unpack[LichessTeamsSearchTextResponseParams]) -> str: ...
    @overload
    async def teams_search(self, **params: Unpack[LichessTeamsSearchDefaultParams]) -> LichessTeamsSearchResponse: ...
    @overload
    async def tournament(self, **params: Unpack[LichessTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament(self, **params: Unpack[LichessTournamentTextResponseParams]) -> str: ...
    @overload
    async def tournament(self, **params: Unpack[LichessTournamentDefaultParams]) -> LichessTournamentResponse: ...
    @overload
    async def tournament_games(self, **params: Unpack[LichessTournamentGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_games(self, **params: Unpack[LichessTournamentGamesTextResponseParams]) -> str: ...
    @overload
    async def tournament_games(self, **params: Unpack[LichessTournamentGamesDefaultParams]) -> LichessTournamentGamesResponse: ...
    @overload
    async def tournament_results(self, **params: Unpack[LichessTournamentResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_results(self, **params: Unpack[LichessTournamentResultsTextResponseParams]) -> str: ...
    @overload
    async def tournament_results(self, **params: Unpack[LichessTournamentResultsDefaultParams]) -> LichessTournamentResultsResponse: ...
    @overload
    async def tournament_teams(self, **params: Unpack[LichessTournamentTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_teams(self, **params: Unpack[LichessTournamentTeamsTextResponseParams]) -> str: ...
    @overload
    async def tournament_teams(self, **params: Unpack[LichessTournamentTeamsDefaultParams]) -> LichessTournamentTeamsResponse: ...
    @overload
    async def tournaments(self, **params: Unpack[LichessTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments(self, **params: Unpack[LichessTournamentsTextResponseParams]) -> str: ...
    @overload
    async def tournaments(self, **params: Unpack[LichessTournamentsDefaultParams]) -> LichessTournamentsResponse: ...
    @overload
    async def tv_channels(self, **params: Unpack[LichessTvChannelsStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_channels(self, **params: Unpack[LichessTvChannelsTextResponseParams]) -> str: ...
    @overload
    async def tv_channels(self, **params: Unpack[LichessTvChannelsDefaultParams]) -> LichessTvChannelsResponse: ...
    @overload
    async def tv_games(self, **params: Unpack[LichessTvGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_games(self, **params: Unpack[LichessTvGamesTextResponseParams]) -> str: ...
    @overload
    async def tv_games(self, **params: Unpack[LichessTvGamesDefaultParams]) -> LichessTvGamesResponse: ...
    @overload
    async def user(self, **params: Unpack[LichessUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[LichessUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[LichessUserDefaultParams]) -> LichessUserResponse: ...
    @overload
    async def user_activity(self, **params: Unpack[LichessUserActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def user_activity(self, **params: Unpack[LichessUserActivityTextResponseParams]) -> str: ...
    @overload
    async def user_activity(self, **params: Unpack[LichessUserActivityDefaultParams]) -> LichessUserActivityResponse: ...
    @overload
    async def user_current_game(self, **params: Unpack[LichessUserCurrentGameStreamParams]) -> BinaryIO: ...
    @overload
    async def user_current_game(self, **params: Unpack[LichessUserCurrentGameTextResponseParams]) -> str: ...
    @overload
    async def user_current_game(self, **params: Unpack[LichessUserCurrentGameDefaultParams]) -> LichessUserCurrentGameResponse: ...
    @overload
    async def user_games(self, **params: Unpack[LichessUserGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def user_games(self, **params: Unpack[LichessUserGamesTextResponseParams]) -> str: ...
    @overload
    async def user_games(self, **params: Unpack[LichessUserGamesDefaultParams]) -> LichessUserGamesResponse: ...
    @overload
    async def user_perf(self, **params: Unpack[LichessUserPerfStreamParams]) -> BinaryIO: ...
    @overload
    async def user_perf(self, **params: Unpack[LichessUserPerfTextResponseParams]) -> str: ...
    @overload
    async def user_perf(self, **params: Unpack[LichessUserPerfDefaultParams]) -> LichessUserPerfResponse: ...
    @overload
    async def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryTextResponseParams]) -> str: ...
    @overload
    async def user_rating_history(self, **params: Unpack[LichessUserRatingHistoryDefaultParams]) -> LichessUserRatingHistoryResponse: ...
    @overload
    async def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedStreamParams]) -> BinaryIO: ...
    @overload
    async def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedTextResponseParams]) -> str: ...
    @overload
    async def user_tournaments_created(self, **params: Unpack[LichessUserTournamentsCreatedDefaultParams]) -> LichessUserTournamentsCreatedResponse: ...
    @overload
    async def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedStreamParams]) -> BinaryIO: ...
    @overload
    async def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedTextResponseParams]) -> str: ...
    @overload
    async def user_tournaments_played(self, **params: Unpack[LichessUserTournamentsPlayedDefaultParams]) -> LichessUserTournamentsPlayedResponse: ...
    @overload
    async def users_status(self, **params: Unpack[LichessUsersStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def users_status(self, **params: Unpack[LichessUsersStatusTextResponseParams]) -> str: ...
    @overload
    async def users_status(self, **params: Unpack[LichessUsersStatusDefaultParams]) -> LichessUsersStatusResponse: ...
    @overload
    async def version(self, **params: Unpack[LichessVersionStreamParams]) -> BinaryIO: ...
    @overload
    async def version(self, **params: Unpack[LichessVersionTextResponseParams]) -> str: ...
    @overload
    async def version(self, **params: Unpack[LichessVersionDefaultParams]) -> LichessVersionResponse: ...

LichessBroadcastDefaultParams = TypedDict('LichessBroadcastDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LichessBroadcastTextResponseParams = TypedDict('LichessBroadcastTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LichessBroadcastStreamParams = TypedDict('LichessBroadcastStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LichessBroadcastPgnDefaultParams = TypedDict('LichessBroadcastPgnDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
}, total=False)

LichessBroadcastPgnTextResponseParams = TypedDict('LichessBroadcastPgnTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
}, total=False)

LichessBroadcastPgnStreamParams = TypedDict('LichessBroadcastPgnStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
}, total=False)

LichessBroadcastPlayerDefaultParams = TypedDict('LichessBroadcastPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'playerId': Required[str],
}, total=False)

LichessBroadcastPlayerTextResponseParams = TypedDict('LichessBroadcastPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'playerId': Required[str],
}, total=False)

LichessBroadcastPlayerStreamParams = TypedDict('LichessBroadcastPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'playerId': Required[str],
}, total=False)

LichessBroadcastPlayersDefaultParams = TypedDict('LichessBroadcastPlayersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LichessBroadcastPlayersTextResponseParams = TypedDict('LichessBroadcastPlayersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LichessBroadcastPlayersStreamParams = TypedDict('LichessBroadcastPlayersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LichessBroadcastRoundDefaultParams = TypedDict('LichessBroadcastRoundDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LichessBroadcastRoundTextResponseParams = TypedDict('LichessBroadcastRoundTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LichessBroadcastRoundStreamParams = TypedDict('LichessBroadcastRoundStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LichessBroadcastRoundPgnDefaultParams = TypedDict('LichessBroadcastRoundPgnDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
}, total=False)

LichessBroadcastRoundPgnTextResponseParams = TypedDict('LichessBroadcastRoundPgnTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
}, total=False)

LichessBroadcastRoundPgnStreamParams = TypedDict('LichessBroadcastRoundPgnStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
}, total=False)

LichessBroadcastTeamsDefaultParams = TypedDict('LichessBroadcastTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LichessBroadcastTeamsTextResponseParams = TypedDict('LichessBroadcastTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LichessBroadcastTeamsStreamParams = TypedDict('LichessBroadcastTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LichessBroadcastsDefaultParams = TypedDict('LichessBroadcastsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'nb': NotRequired[int],
    'live': NotRequired[bool],
    'html': NotRequired[bool],
}, total=False)

LichessBroadcastsTextResponseParams = TypedDict('LichessBroadcastsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'nb': NotRequired[int],
    'live': NotRequired[bool],
    'html': NotRequired[bool],
}, total=False)

LichessBroadcastsStreamParams = TypedDict('LichessBroadcastsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'nb': NotRequired[int],
    'live': NotRequired[bool],
    'html': NotRequired[bool],
}, total=False)

LichessBroadcastsByUserDefaultParams = TypedDict('LichessBroadcastsByUserDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsByUserTextResponseParams = TypedDict('LichessBroadcastsByUserTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsByUserStreamParams = TypedDict('LichessBroadcastsByUserStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsSearchDefaultParams = TypedDict('LichessBroadcastsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsSearchTextResponseParams = TypedDict('LichessBroadcastsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsSearchStreamParams = TypedDict('LichessBroadcastsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsTopDefaultParams = TypedDict('LichessBroadcastsTopDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsTopTextResponseParams = TypedDict('LichessBroadcastsTopTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
}, total=False)

LichessBroadcastsTopStreamParams = TypedDict('LichessBroadcastsTopStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
}, total=False)

LichessCloudEvalDefaultParams = TypedDict('LichessCloudEvalDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'fen': Required[str],
    'multiPv': NotRequired[int],
    'variant': NotRequired[Literal['standard', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck', 'fromPosition']],
}, total=False)

LichessCloudEvalTextResponseParams = TypedDict('LichessCloudEvalTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'fen': Required[str],
    'multiPv': NotRequired[int],
    'variant': NotRequired[Literal['standard', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck', 'fromPosition']],
}, total=False)

LichessCloudEvalStreamParams = TypedDict('LichessCloudEvalStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'fen': Required[str],
    'multiPv': NotRequired[int],
    'variant': NotRequired[Literal['standard', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck', 'fromPosition']],
}, total=False)

LichessCrosstableDefaultParams = TypedDict('LichessCrosstableDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user1': Required[str],
    'user2': Required[str],
}, total=False)

LichessCrosstableTextResponseParams = TypedDict('LichessCrosstableTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user1': Required[str],
    'user2': Required[str],
}, total=False)

LichessCrosstableStreamParams = TypedDict('LichessCrosstableStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user1': Required[str],
    'user2': Required[str],
}, total=False)

LichessEnumsDefaultParams = TypedDict('LichessEnumsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LichessEnumsTextResponseParams = TypedDict('LichessEnumsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LichessEnumsStreamParams = TypedDict('LichessEnumsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LichessFidePlayerDefaultParams = TypedDict('LichessFidePlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

LichessFidePlayerTextResponseParams = TypedDict('LichessFidePlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

LichessFidePlayerStreamParams = TypedDict('LichessFidePlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

LichessFideRatingsDefaultParams = TypedDict('LichessFideRatingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

LichessFideRatingsTextResponseParams = TypedDict('LichessFideRatingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

LichessFideRatingsStreamParams = TypedDict('LichessFideRatingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

LichessFideSearchDefaultParams = TypedDict('LichessFideSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

LichessFideSearchTextResponseParams = TypedDict('LichessFideSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

LichessFideSearchStreamParams = TypedDict('LichessFideSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

LichessGameDefaultParams = TypedDict('LichessGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'literate': NotRequired[bool],
}, total=False)

LichessGameTextResponseParams = TypedDict('LichessGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'literate': NotRequired[bool],
}, total=False)

LichessGameStreamParams = TypedDict('LichessGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'literate': NotRequired[bool],
}, total=False)

LichessLeaderboardDefaultParams = TypedDict('LichessLeaderboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'perfType': Required[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
    'nb': Required[int],
}, total=False)

LichessLeaderboardTextResponseParams = TypedDict('LichessLeaderboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'perfType': Required[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
    'nb': Required[int],
}, total=False)

LichessLeaderboardStreamParams = TypedDict('LichessLeaderboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'perfType': Required[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
    'nb': Required[int],
}, total=False)

LichessLeaderboardsDefaultParams = TypedDict('LichessLeaderboardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LichessLeaderboardsTextResponseParams = TypedDict('LichessLeaderboardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LichessLeaderboardsStreamParams = TypedDict('LichessLeaderboardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LichessOpeningMastersDefaultParams = TypedDict('LichessOpeningMastersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'fen': NotRequired[str],
    'play': NotRequired[str],
    'since': NotRequired[str],
    'until': NotRequired[str],
    'moves': NotRequired[int],
    'topGames': NotRequired[int],
}, total=False)

LichessOpeningMastersTextResponseParams = TypedDict('LichessOpeningMastersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'fen': NotRequired[str],
    'play': NotRequired[str],
    'since': NotRequired[str],
    'until': NotRequired[str],
    'moves': NotRequired[int],
    'topGames': NotRequired[int],
}, total=False)

LichessOpeningMastersStreamParams = TypedDict('LichessOpeningMastersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'fen': NotRequired[str],
    'play': NotRequired[str],
    'since': NotRequired[str],
    'until': NotRequired[str],
    'moves': NotRequired[int],
    'topGames': NotRequired[int],
}, total=False)

LichessPlayerAutocompleteDefaultParams = TypedDict('LichessPlayerAutocompleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': Required[str],
    'object': NotRequired[bool],
    'names': NotRequired[bool],
    'team': NotRequired[str],
    'tour': NotRequired[str],
    'swiss': NotRequired[str],
    'teacher': NotRequired[bool],
}, total=False)

LichessPlayerAutocompleteTextResponseParams = TypedDict('LichessPlayerAutocompleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': Required[str],
    'object': NotRequired[bool],
    'names': NotRequired[bool],
    'team': NotRequired[str],
    'tour': NotRequired[str],
    'swiss': NotRequired[str],
    'teacher': NotRequired[bool],
}, total=False)

LichessPlayerAutocompleteStreamParams = TypedDict('LichessPlayerAutocompleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': Required[str],
    'object': NotRequired[bool],
    'names': NotRequired[bool],
    'team': NotRequired[str],
    'tour': NotRequired[str],
    'swiss': NotRequired[str],
    'teacher': NotRequired[bool],
}, total=False)

LichessPuzzleDefaultParams = TypedDict('LichessPuzzleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LichessPuzzleTextResponseParams = TypedDict('LichessPuzzleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LichessPuzzleStreamParams = TypedDict('LichessPuzzleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LichessPuzzleBatchDefaultParams = TypedDict('LichessPuzzleBatchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'angle': Required[str],
    'difficulty': NotRequired[Literal['easiest', 'easier', 'normal', 'harder', 'hardest']],
    'nb': NotRequired[int],
    'color': NotRequired[Literal['white', 'black']],
}, total=False)

LichessPuzzleBatchTextResponseParams = TypedDict('LichessPuzzleBatchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'angle': Required[str],
    'difficulty': NotRequired[Literal['easiest', 'easier', 'normal', 'harder', 'hardest']],
    'nb': NotRequired[int],
    'color': NotRequired[Literal['white', 'black']],
}, total=False)

LichessPuzzleBatchStreamParams = TypedDict('LichessPuzzleBatchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'angle': Required[str],
    'difficulty': NotRequired[Literal['easiest', 'easier', 'normal', 'harder', 'hardest']],
    'nb': NotRequired[int],
    'color': NotRequired[Literal['white', 'black']],
}, total=False)

LichessPuzzleDailyDefaultParams = TypedDict('LichessPuzzleDailyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LichessPuzzleDailyTextResponseParams = TypedDict('LichessPuzzleDailyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LichessPuzzleDailyStreamParams = TypedDict('LichessPuzzleDailyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LichessPuzzleManyDefaultParams = TypedDict('LichessPuzzleManyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ids': Required[str],
}, total=False)

LichessPuzzleManyTextResponseParams = TypedDict('LichessPuzzleManyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ids': Required[str],
}, total=False)

LichessPuzzleManyStreamParams = TypedDict('LichessPuzzleManyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ids': Required[str],
}, total=False)

LichessPuzzleNextDefaultParams = TypedDict('LichessPuzzleNextDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'angle': NotRequired[str],
    'difficulty': NotRequired[Literal['easiest', 'easier', 'normal', 'harder', 'hardest']],
    'color': NotRequired[Literal['white', 'black']],
}, total=False)

LichessPuzzleNextTextResponseParams = TypedDict('LichessPuzzleNextTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'angle': NotRequired[str],
    'difficulty': NotRequired[Literal['easiest', 'easier', 'normal', 'harder', 'hardest']],
    'color': NotRequired[Literal['white', 'black']],
}, total=False)

LichessPuzzleNextStreamParams = TypedDict('LichessPuzzleNextStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'angle': NotRequired[str],
    'difficulty': NotRequired[Literal['easiest', 'easier', 'normal', 'harder', 'hardest']],
    'color': NotRequired[Literal['white', 'black']],
}, total=False)

LichessPuzzleThemesDefaultParams = TypedDict('LichessPuzzleThemesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LichessPuzzleThemesTextResponseParams = TypedDict('LichessPuzzleThemesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LichessPuzzleThemesStreamParams = TypedDict('LichessPuzzleThemesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LichessSimulsDefaultParams = TypedDict('LichessSimulsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LichessSimulsTextResponseParams = TypedDict('LichessSimulsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LichessSimulsStreamParams = TypedDict('LichessSimulsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LichessStreamersDefaultParams = TypedDict('LichessStreamersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LichessStreamersTextResponseParams = TypedDict('LichessStreamersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LichessStreamersStreamParams = TypedDict('LichessStreamersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LichessStudiesDefaultParams = TypedDict('LichessStudiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'topics': NotRequired[bool],
    'max': NotRequired[int],
}, total=False)

LichessStudiesTextResponseParams = TypedDict('LichessStudiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'topics': NotRequired[bool],
    'max': NotRequired[int],
}, total=False)

LichessStudiesStreamParams = TypedDict('LichessStudiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'topics': NotRequired[bool],
    'max': NotRequired[int],
}, total=False)

LichessStudyChapterPgnDefaultParams = TypedDict('LichessStudyChapterPgnDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'studyId': Required[str],
    'chapterId': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
    'variations': NotRequired[bool],
    'orientation': NotRequired[bool],
}, total=False)

LichessStudyChapterPgnTextResponseParams = TypedDict('LichessStudyChapterPgnTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'studyId': Required[str],
    'chapterId': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
    'variations': NotRequired[bool],
    'orientation': NotRequired[bool],
}, total=False)

LichessStudyChapterPgnStreamParams = TypedDict('LichessStudyChapterPgnStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'studyId': Required[str],
    'chapterId': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
    'variations': NotRequired[bool],
    'orientation': NotRequired[bool],
}, total=False)

LichessStudyPgnDefaultParams = TypedDict('LichessStudyPgnDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'studyId': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
    'variations': NotRequired[bool],
    'orientation': NotRequired[bool],
}, total=False)

LichessStudyPgnTextResponseParams = TypedDict('LichessStudyPgnTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'studyId': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
    'variations': NotRequired[bool],
    'orientation': NotRequired[bool],
}, total=False)

LichessStudyPgnStreamParams = TypedDict('LichessStudyPgnStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'studyId': Required[str],
    'clocks': NotRequired[bool],
    'comments': NotRequired[bool],
    'variations': NotRequired[bool],
    'orientation': NotRequired[bool],
}, total=False)

LichessSwissDefaultParams = TypedDict('LichessSwissDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LichessSwissTextResponseParams = TypedDict('LichessSwissTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LichessSwissStreamParams = TypedDict('LichessSwissStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LichessSwissGamesDefaultParams = TypedDict('LichessSwissGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'player': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
}, total=False)

LichessSwissGamesTextResponseParams = TypedDict('LichessSwissGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'player': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
}, total=False)

LichessSwissGamesStreamParams = TypedDict('LichessSwissGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'player': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
}, total=False)

LichessSwissResultsDefaultParams = TypedDict('LichessSwissResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'nb': NotRequired[int],
}, total=False)

LichessSwissResultsTextResponseParams = TypedDict('LichessSwissResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'nb': NotRequired[int],
}, total=False)

LichessSwissResultsStreamParams = TypedDict('LichessSwissResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'nb': NotRequired[int],
}, total=False)

LichessSwissTrfDefaultParams = TypedDict('LichessSwissTrfDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LichessSwissTrfTextResponseParams = TypedDict('LichessSwissTrfTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LichessSwissTrfStreamParams = TypedDict('LichessSwissTrfStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LichessTablebaseDefaultParams = TypedDict('LichessTablebaseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'variant': Required[Literal['standard', 'atomic', 'antichess']],
    'fen': Required[str],
    'dtc': NotRequired[Literal['never', 'auxiliary', 'always']],
}, total=False)

LichessTablebaseTextResponseParams = TypedDict('LichessTablebaseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'variant': Required[Literal['standard', 'atomic', 'antichess']],
    'fen': Required[str],
    'dtc': NotRequired[Literal['never', 'auxiliary', 'always']],
}, total=False)

LichessTablebaseStreamParams = TypedDict('LichessTablebaseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'variant': Required[Literal['standard', 'atomic', 'antichess']],
    'fen': Required[str],
    'dtc': NotRequired[Literal['never', 'auxiliary', 'always']],
}, total=False)

LichessTeamDefaultParams = TypedDict('LichessTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'teamId': Required[str],
}, total=False)

LichessTeamTextResponseParams = TypedDict('LichessTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'teamId': Required[str],
}, total=False)

LichessTeamStreamParams = TypedDict('LichessTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'teamId': Required[str],
}, total=False)

LichessTeamArenaDefaultParams = TypedDict('LichessTeamArenaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'teamId': Required[str],
    'max': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
    'createdBy': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

LichessTeamArenaTextResponseParams = TypedDict('LichessTeamArenaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'teamId': Required[str],
    'max': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
    'createdBy': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

LichessTeamArenaStreamParams = TypedDict('LichessTeamArenaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'teamId': Required[str],
    'max': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
    'createdBy': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

LichessTeamSwissDefaultParams = TypedDict('LichessTeamSwissDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'teamId': Required[str],
    'max': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
    'createdBy': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

LichessTeamSwissTextResponseParams = TypedDict('LichessTeamSwissTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'teamId': Required[str],
    'max': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
    'createdBy': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

LichessTeamSwissStreamParams = TypedDict('LichessTeamSwissStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'teamId': Required[str],
    'max': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
    'createdBy': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

LichessTeamsDefaultParams = TypedDict('LichessTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
}, total=False)

LichessTeamsTextResponseParams = TypedDict('LichessTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
}, total=False)

LichessTeamsStreamParams = TypedDict('LichessTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
}, total=False)

LichessTeamsSearchDefaultParams = TypedDict('LichessTeamsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessTeamsSearchTextResponseParams = TypedDict('LichessTeamsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessTeamsSearchStreamParams = TypedDict('LichessTeamsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessTournamentDefaultParams = TypedDict('LichessTournamentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessTournamentTextResponseParams = TypedDict('LichessTournamentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessTournamentStreamParams = TypedDict('LichessTournamentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

LichessTournamentGamesDefaultParams = TypedDict('LichessTournamentGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'player': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
}, total=False)

LichessTournamentGamesTextResponseParams = TypedDict('LichessTournamentGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'player': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
}, total=False)

LichessTournamentGamesStreamParams = TypedDict('LichessTournamentGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'player': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
}, total=False)

LichessTournamentResultsDefaultParams = TypedDict('LichessTournamentResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'nb': NotRequired[int],
    'sheet': NotRequired[bool],
}, total=False)

LichessTournamentResultsTextResponseParams = TypedDict('LichessTournamentResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'nb': NotRequired[int],
    'sheet': NotRequired[bool],
}, total=False)

LichessTournamentResultsStreamParams = TypedDict('LichessTournamentResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'nb': NotRequired[int],
    'sheet': NotRequired[bool],
}, total=False)

LichessTournamentTeamsDefaultParams = TypedDict('LichessTournamentTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LichessTournamentTeamsTextResponseParams = TypedDict('LichessTournamentTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LichessTournamentTeamsStreamParams = TypedDict('LichessTournamentTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LichessTournamentsDefaultParams = TypedDict('LichessTournamentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LichessTournamentsTextResponseParams = TypedDict('LichessTournamentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LichessTournamentsStreamParams = TypedDict('LichessTournamentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LichessTvChannelsDefaultParams = TypedDict('LichessTvChannelsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LichessTvChannelsTextResponseParams = TypedDict('LichessTvChannelsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LichessTvChannelsStreamParams = TypedDict('LichessTvChannelsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LichessTvGamesDefaultParams = TypedDict('LichessTvGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'channel': Required[Literal['best', 'bot', 'blitz', 'racingKings', 'ultraBullet', 'bullet', 'classical', 'threeCheck', 'antichess', 'computer', 'horde', 'rapid', 'atomic', 'crazyhouse', 'chess960', 'kingOfTheHill']],
    'nb': NotRequired[int],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'opening': NotRequired[bool],
}, total=False)

LichessTvGamesTextResponseParams = TypedDict('LichessTvGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'channel': Required[Literal['best', 'bot', 'blitz', 'racingKings', 'ultraBullet', 'bullet', 'classical', 'threeCheck', 'antichess', 'computer', 'horde', 'rapid', 'atomic', 'crazyhouse', 'chess960', 'kingOfTheHill']],
    'nb': NotRequired[int],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'opening': NotRequired[bool],
}, total=False)

LichessTvGamesStreamParams = TypedDict('LichessTvGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'channel': Required[Literal['best', 'bot', 'blitz', 'racingKings', 'ultraBullet', 'bullet', 'classical', 'threeCheck', 'antichess', 'computer', 'horde', 'rapid', 'atomic', 'crazyhouse', 'chess960', 'kingOfTheHill']],
    'nb': NotRequired[int],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'opening': NotRequired[bool],
}, total=False)

LichessUserDefaultParams = TypedDict('LichessUserDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'trophies': NotRequired[bool],
    'profile': NotRequired[bool],
    'rank': NotRequired[bool],
}, total=False)

LichessUserTextResponseParams = TypedDict('LichessUserTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'trophies': NotRequired[bool],
    'profile': NotRequired[bool],
    'rank': NotRequired[bool],
}, total=False)

LichessUserStreamParams = TypedDict('LichessUserStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'trophies': NotRequired[bool],
    'profile': NotRequired[bool],
    'rank': NotRequired[bool],
}, total=False)

LichessUserActivityDefaultParams = TypedDict('LichessUserActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

LichessUserActivityTextResponseParams = TypedDict('LichessUserActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

LichessUserActivityStreamParams = TypedDict('LichessUserActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

LichessUserCurrentGameDefaultParams = TypedDict('LichessUserCurrentGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'literate': NotRequired[bool],
}, total=False)

LichessUserCurrentGameTextResponseParams = TypedDict('LichessUserCurrentGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'literate': NotRequired[bool],
}, total=False)

LichessUserCurrentGameStreamParams = TypedDict('LichessUserCurrentGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'literate': NotRequired[bool],
}, total=False)

LichessUserGamesDefaultParams = TypedDict('LichessUserGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'max': NotRequired[int],
    'since': NotRequired[int],
    'until': NotRequired[int],
    'vs': NotRequired[str],
    'rated': NotRequired[bool],
    'perfType': NotRequired[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'correspondence', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
    'color': NotRequired[Literal['white', 'black']],
    'analysed': NotRequired[bool],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'ongoing': NotRequired[bool],
    'finished': NotRequired[bool],
    'literate': NotRequired[bool],
    'lastFen': NotRequired[bool],
    'sort': NotRequired[Literal['dateAsc', 'dateDesc']],
}, total=False)

LichessUserGamesTextResponseParams = TypedDict('LichessUserGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'max': NotRequired[int],
    'since': NotRequired[int],
    'until': NotRequired[int],
    'vs': NotRequired[str],
    'rated': NotRequired[bool],
    'perfType': NotRequired[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'correspondence', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
    'color': NotRequired[Literal['white', 'black']],
    'analysed': NotRequired[bool],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'ongoing': NotRequired[bool],
    'finished': NotRequired[bool],
    'literate': NotRequired[bool],
    'lastFen': NotRequired[bool],
    'sort': NotRequired[Literal['dateAsc', 'dateDesc']],
}, total=False)

LichessUserGamesStreamParams = TypedDict('LichessUserGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'max': NotRequired[int],
    'since': NotRequired[int],
    'until': NotRequired[int],
    'vs': NotRequired[str],
    'rated': NotRequired[bool],
    'perfType': NotRequired[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'correspondence', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
    'color': NotRequired[Literal['white', 'black']],
    'analysed': NotRequired[bool],
    'moves': NotRequired[bool],
    'pgnInJson': NotRequired[bool],
    'tags': NotRequired[bool],
    'clocks': NotRequired[bool],
    'evals': NotRequired[bool],
    'accuracy': NotRequired[bool],
    'opening': NotRequired[bool],
    'division': NotRequired[bool],
    'ongoing': NotRequired[bool],
    'finished': NotRequired[bool],
    'literate': NotRequired[bool],
    'lastFen': NotRequired[bool],
    'sort': NotRequired[Literal['dateAsc', 'dateDesc']],
}, total=False)

LichessUserPerfDefaultParams = TypedDict('LichessUserPerfDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'perf': Required[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'correspondence', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
}, total=False)

LichessUserPerfTextResponseParams = TypedDict('LichessUserPerfTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'perf': Required[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'correspondence', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
}, total=False)

LichessUserPerfStreamParams = TypedDict('LichessUserPerfStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'perf': Required[Literal['ultraBullet', 'bullet', 'blitz', 'rapid', 'classical', 'correspondence', 'chess960', 'crazyhouse', 'antichess', 'atomic', 'horde', 'kingOfTheHill', 'racingKings', 'threeCheck']],
}, total=False)

LichessUserRatingHistoryDefaultParams = TypedDict('LichessUserRatingHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

LichessUserRatingHistoryTextResponseParams = TypedDict('LichessUserRatingHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

LichessUserRatingHistoryStreamParams = TypedDict('LichessUserRatingHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

LichessUserTournamentsCreatedDefaultParams = TypedDict('LichessUserTournamentsCreatedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'nb': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
}, total=False)

LichessUserTournamentsCreatedTextResponseParams = TypedDict('LichessUserTournamentsCreatedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'nb': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
}, total=False)

LichessUserTournamentsCreatedStreamParams = TypedDict('LichessUserTournamentsCreatedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'nb': NotRequired[int],
    'status': NotRequired[Literal['created', 'started', 'finished']],
}, total=False)

LichessUserTournamentsPlayedDefaultParams = TypedDict('LichessUserTournamentsPlayedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'nb': NotRequired[int],
    'performance': NotRequired[bool],
}, total=False)

LichessUserTournamentsPlayedTextResponseParams = TypedDict('LichessUserTournamentsPlayedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'nb': NotRequired[int],
    'performance': NotRequired[bool],
}, total=False)

LichessUserTournamentsPlayedStreamParams = TypedDict('LichessUserTournamentsPlayedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'nb': NotRequired[int],
    'performance': NotRequired[bool],
}, total=False)

LichessUsersStatusDefaultParams = TypedDict('LichessUsersStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ids': Required[str],
    'withSignal': NotRequired[bool],
    'withGameIds': NotRequired[bool],
    'withGameMetas': NotRequired[bool],
}, total=False)

LichessUsersStatusTextResponseParams = TypedDict('LichessUsersStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ids': Required[str],
    'withSignal': NotRequired[bool],
    'withGameIds': NotRequired[bool],
    'withGameMetas': NotRequired[bool],
}, total=False)

LichessUsersStatusStreamParams = TypedDict('LichessUsersStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ids': Required[str],
    'withSignal': NotRequired[bool],
    'withGameIds': NotRequired[bool],
    'withGameMetas': NotRequired[bool],
}, total=False)

LichessVersionDefaultParams = TypedDict('LichessVersionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LichessVersionTextResponseParams = TypedDict('LichessVersionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LichessVersionStreamParams = TypedDict('LichessVersionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

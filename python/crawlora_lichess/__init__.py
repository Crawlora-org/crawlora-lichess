"""Typed Lichess client for the Crawlora hosted API."""

from .platform import LichessClient, AsyncLichessClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LichessClient
AsyncClient = AsyncLichessClient
__version__ = '0.3.0'
DISPLAY_NAME = 'Lichess'
PLATFORM = 'lichess'
CONTRACT_REVISION = 'sha256:720f411372d9e033419e2cb35c4ae507b28059a45005f444644d46c721fadd89'

__all__ = [
    "LichessClient", "AsyncLichessClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]

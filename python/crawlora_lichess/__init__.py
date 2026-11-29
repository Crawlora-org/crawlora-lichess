"""Typed Lichess client for the Crawlora hosted API."""

from .platform import LichessClient, AsyncLichessClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LichessClient
AsyncClient = AsyncLichessClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Lichess'
PLATFORM = 'lichess'
CONTRACT_REVISION = 'sha256:6795a922e87db82a6b2de23fbf463765b7063fa071085ed6a2dad99bb1c18c3f'

__all__ = [
    "LichessClient", "AsyncLichessClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]

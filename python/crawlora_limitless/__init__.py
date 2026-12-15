"""Typed Limitless TCG client for the Crawlora hosted API."""

from .platform import LimitlessClient, AsyncLimitlessClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LimitlessClient
AsyncClient = AsyncLimitlessClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Limitless TCG'
PLATFORM = 'limitless'
CONTRACT_REVISION = 'sha256:fe81ee71572546b53c43711b8da2995a66993a4803c74c1d169a957e739ff3be'

__all__ = [
    "LimitlessClient", "AsyncLimitlessClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]

"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class LimitlessClient(CrawloraClient):
    """Synchronous Limitless TCG API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-limitless-python/0.1.0')
        super().__init__(*args, **kwargs)

    def card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-card', params, response_type=response_type, timeout=timeout, headers=headers)

    def card_page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-card-page', params, response_type=response_type, timeout=timeout, headers=headers)

    def cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    def deck(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-deck', params, response_type=response_type, timeout=timeout, headers=headers)

    def deck_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-deck-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    def decklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-decklist', params, response_type=response_type, timeout=timeout, headers=headers)

    def decklists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-decklists', params, response_type=response_type, timeout=timeout, headers=headers)

    def decks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-decks', params, response_type=response_type, timeout=timeout, headers=headers)

    def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-games', params, response_type=response_type, timeout=timeout, headers=headers)

    def onepiece_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-onepiece-card', params, response_type=response_type, timeout=timeout, headers=headers)

    def onepiece_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-onepiece-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_metagame(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-online-metagame', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_metagame_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-online-metagame-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_organizer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-online-organizer', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_pairings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-online-pairings', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-online-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-online-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-online-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    def online_tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-online-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)

    def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-players', params, response_type=response_type, timeout=timeout, headers=headers)

    def pocket_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-pocket-card', params, response_type=response_type, timeout=timeout, headers=headers)

    def pocket_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-pocket-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-tournament-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament_statistics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-tournament-statistics', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournaments_japan(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-tournaments-japan', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournaments_upcoming(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('limitless-tournaments-upcoming', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncLimitlessClient(AsyncCrawloraClient):
    """Asynchronous Limitless TCG API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-limitless-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-card', params, response_type=response_type, timeout=timeout, headers=headers)

    async def card_page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-card-page', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deck(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-deck', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deck_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-deck-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def decklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-decklist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def decklists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-decklists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def decks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-decks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-games', params, response_type=response_type, timeout=timeout, headers=headers)

    async def onepiece_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-onepiece-card', params, response_type=response_type, timeout=timeout, headers=headers)

    async def onepiece_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-onepiece-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_metagame(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-online-metagame', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_metagame_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-online-metagame-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_organizer(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-online-organizer', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_pairings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-online-pairings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-online-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-online-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-online-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    async def online_tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-online-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-players', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pocket_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-pocket-card', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pocket_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-pocket-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-tournament-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament_statistics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-tournament-statistics', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournaments_japan(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-tournaments-japan', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournaments_upcoming(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('limitless-tournaments-upcoming', params, response_type=response_type, timeout=timeout, headers=headers)

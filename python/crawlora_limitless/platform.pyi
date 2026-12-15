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

ModelLimitlessTournamentsResponseDoc = TypedDict('ModelLimitlessTournamentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessTournamentsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessTournamentsResponse = TypedDict('ModelLimitlessTournamentsResponse', {
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'q': NotRequired[str],
    'total_pages': NotRequired[int],
    'tournaments': NotRequired[list[ModelLimitlessTournamentSummary]],
}, total=False)

ModelLimitlessTournamentSummary = TypedDict('ModelLimitlessTournamentSummary', {
    'country': NotRequired[str],
    'country_name': NotRequired[str],
    'date': NotRequired[str],
    'format': NotRequired[ModelLimitlessFormat],
    'id': NotRequired[int],
    'info_url': NotRequired[str],
    'name': NotRequired[str],
    'players': NotRequired[int],
    'url': NotRequired[str],
    'winner': NotRequired[ModelLimitlessPlayerRef],
}, total=False)

ModelLimitlessPlayerRef = TypedDict('ModelLimitlessPlayerRef', {
    'country': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'source': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessFormat = TypedDict('ModelLimitlessFormat', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessJapanTournamentsResponseDoc = TypedDict('ModelLimitlessJapanTournamentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessJapanTournamentsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessJapanTournamentsResponse = TypedDict('ModelLimitlessJapanTournamentsResponse', {
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'total_pages': NotRequired[int],
    'tournaments': NotRequired[list[ModelLimitlessJapanTournamentSummary]],
}, total=False)

ModelLimitlessJapanTournamentSummary = TypedDict('ModelLimitlessJapanTournamentSummary', {
    'date': NotRequired[str],
    'id': NotRequired[int],
    'prefecture': NotRequired[str],
    'shop': NotRequired[str],
    'url': NotRequired[str],
    'winner_deck': NotRequired[ModelLimitlessDeckRef],
    'winner_decklist_id': NotRequired[str],
}, total=False)

ModelLimitlessDeckRef = TypedDict('ModelLimitlessDeckRef', {
    'icons': NotRequired[list[str]],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'url': NotRequired[str],
    'variant_id': NotRequired[str],
}, total=False)

ModelLimitlessTournamentStatisticsResponseDoc = TypedDict('ModelLimitlessTournamentStatisticsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessTournamentStatisticsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessTournamentStatisticsResponse = TypedDict('ModelLimitlessTournamentStatisticsResponse', {
    'country': NotRequired[str],
    'country_name': NotRequired[str],
    'coverage_note': NotRequired[str],
    'date': NotRequired[str],
    'decks': NotRequired[list[ModelLimitlessTournamentDeckStat]],
    'division': NotRequired[str],
    'divisions': NotRequired[list[str]],
    'fetched_at': NotRequired[str],
    'format': NotRequired[ModelLimitlessFormat],
    'id': NotRequired[int],
    'labs_url': NotRequired[str],
    'name': NotRequired[str],
    'pairings_url': NotRequired[str],
    'players': NotRequired[int],
    'roster_url': NotRequired[str],
    'stream_graphics': NotRequired[list[str]],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessTournamentDeckStat = TypedDict('ModelLimitlessTournamentDeckStat', {
    'count': NotRequired[int],
    'icons': NotRequired[list[str]],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'points': NotRequired[int],
    'rank': NotRequired[int],
    'share_pct': NotRequired[float],
    'url': NotRequired[str],
    'variant_id': NotRequired[str],
    'variants': NotRequired[list[ModelLimitlessDeckVariantCount]],
}, total=False)

ModelLimitlessDeckVariantCount = TypedDict('ModelLimitlessDeckVariantCount', {
    'count': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessTournamentCardsResponseDoc = TypedDict('ModelLimitlessTournamentCardsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessTournamentCardsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessTournamentCardsResponse = TypedDict('ModelLimitlessTournamentCardsResponse', {
    'country': NotRequired[str],
    'country_name': NotRequired[str],
    'date': NotRequired[str],
    'deck': NotRequired[str],
    'deck_name': NotRequired[str],
    'decklist_count': NotRequired[int],
    'decks': NotRequired[list[ModelLimitlessAverageChoice]],
    'division': NotRequired[str],
    'divisions': NotRequired[list[str]],
    'fetched_at': NotRequired[str],
    'format': NotRequired[ModelLimitlessFormat],
    'id': NotRequired[int],
    'label': NotRequired[str],
    'lang': NotRequired[str],
    'mode': NotRequired[str],
    'name': NotRequired[str],
    'note': NotRequired[str],
    'players': NotRequired[int],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'sections': NotRequired[list[ModelLimitlessAverageCardSection]],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessAverageCardSection = TypedDict('ModelLimitlessAverageCardSection', {
    'avg_count': NotRequired[float],
    'cards': NotRequired[list[ModelLimitlessAverageCard]],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessAverageCard = TypedDict('ModelLimitlessAverageCard', {
    'avg_count': NotRequired[float],
    'id': NotRequired[str],
    'lang': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'set': NotRequired[str],
    'set_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessAverageChoice = TypedDict('ModelLimitlessAverageChoice', {
    'decklists': NotRequired[int],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelLimitlessTournamentResponseDoc = TypedDict('ModelLimitlessTournamentResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessTournamentResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessTournamentResponse = TypedDict('ModelLimitlessTournamentResponse', {
    'country': NotRequired[str],
    'country_name': NotRequired[str],
    'date': NotRequired[str],
    'division': NotRequired[str],
    'divisions': NotRequired[list[str]],
    'fetched_at': NotRequired[str],
    'format': NotRequired[ModelLimitlessFormat],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'official_url': NotRequired[str],
    'pairings_url': NotRequired[str],
    'players': NotRequired[int],
    'roster_url': NotRequired[str],
    'shop': NotRequired[str],
    'source': NotRequired[str],
    'standings': NotRequired[list[ModelLimitlessStanding]],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessStanding = TypedDict('ModelLimitlessStanding', {
    'deck': NotRequired[ModelLimitlessDeckRef],
    'decklist_id': NotRequired[str],
    'decklist_url': NotRequired[str],
    'placing': NotRequired[int],
    'player': NotRequired[ModelLimitlessPlayerRef],
}, total=False)

ModelLimitlessPocketCardsResponseDoc = TypedDict('ModelLimitlessPocketCardsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessPocketCardsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessPocketCardsResponse = TypedDict('ModelLimitlessPocketCardsResponse', {
    'cards': NotRequired[list[ModelLimitlessPocketCardSummary]],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'q': NotRequired[str],
    'sort': NotRequired[str],
    'summary': NotRequired[str],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
    'unique': NotRequired[str],
}, total=False)

ModelLimitlessPocketCardSummary = TypedDict('ModelLimitlessPocketCardSummary', {
    'category': NotRequired[str],
    'energy_type': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'rarity': NotRequired[str],
    'set': NotRequired[str],
    'set_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessPocketCardResponseDoc = TypedDict('ModelLimitlessPocketCardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessPocketCardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessPocketCardResponse = TypedDict('ModelLimitlessPocketCardResponse', {
    'abilities': NotRequired[list[ModelLimitlessCardAbility]],
    'artist': NotRequired[str],
    'attacks': NotRequired[list[ModelLimitlessCardAttack]],
    'category': NotRequired[str],
    'effect': NotRequired[str],
    'energy_type': NotRequired[str],
    'evolves_from': NotRequired[str],
    'fetched_at': NotRequired[str],
    'flavor': NotRequired[str],
    'hp': NotRequired[int],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'pack': NotRequired[str],
    'rarity': NotRequired[str],
    'retreat': NotRequired[int],
    'rules': NotRequired[list[str]],
    'set': NotRequired[str],
    'set_name': NotRequired[str],
    'subtype': NotRequired[str],
    'url': NotRequired[str],
    'versions': NotRequired[list[ModelLimitlessPocketCardVersion]],
    'weakness': NotRequired[str],
}, total=False)

ModelLimitlessPocketCardVersion = TypedDict('ModelLimitlessPocketCardVersion', {
    'current': NotRequired[bool],
    'number': NotRequired[str],
    'rarity': NotRequired[str],
    'set': NotRequired[str],
    'set_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessCardAttack = TypedDict('ModelLimitlessCardAttack', {
    'cost': NotRequired[str],
    'damage': NotRequired[str],
    'effect': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessCardAbility = TypedDict('ModelLimitlessCardAbility', {
    'effect': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessPlayersResponseDoc = TypedDict('ModelLimitlessPlayersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessPlayersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessPlayersResponse = TypedDict('ModelLimitlessPlayersResponse', {
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'metric': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'players': NotRequired[list[ModelLimitlessPlayerRanking]],
    'q': NotRequired[str],
    'rank': NotRequired[str],
    'total_pages': NotRequired[int],
    'zone': NotRequired[str],
}, total=False)

ModelLimitlessPlayerRanking = TypedDict('ModelLimitlessPlayerRanking', {
    'country_name': NotRequired[str],
    'links': NotRequired[list[str]],
    'player': NotRequired[ModelLimitlessPlayerRef],
    'rank': NotRequired[int],
    'value': NotRequired[float],
    'value_text': NotRequired[str],
}, total=False)

ModelLimitlessPlayerResponseDoc = TypedDict('ModelLimitlessPlayerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessPlayerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessPlayerResponse = TypedDict('ModelLimitlessPlayerResponse', {
    'all_results': NotRequired[bool],
    'country': NotRequired[str],
    'country_name': NotRequired[str],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'id': NotRequired[str],
    'links': NotRequired[list[str]],
    'money_won_usd': NotRequired[float],
    'name': NotRequired[str],
    'points_earned': NotRequired[int],
    'results': NotRequired[list[ModelLimitlessPlayerResult]],
    'source': NotRequired[str],
    'top_cuts': NotRequired[list[ModelLimitlessTopCutStats]],
    'travel_awards': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessTopCutStats = TypedDict('ModelLimitlessTopCutStats', {
    'category': NotRequired[str],
    'first': NotRequired[int],
    'second': NotRequired[int],
    'top4': NotRequired[int],
    'top8': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelLimitlessPlayerResult = TypedDict('ModelLimitlessPlayerResult', {
    'cash_usd': NotRequired[float],
    'date': NotRequired[str],
    'deck': NotRequired[ModelLimitlessDeckRef],
    'decklist_id': NotRequired[str],
    'decklist_url': NotRequired[str],
    'match_history_url': NotRequired[str],
    'placing': NotRequired[int],
    'points': NotRequired[int],
    'season': NotRequired[str],
    'tournament': NotRequired[ModelLimitlessTournamentRef],
}, total=False)

ModelLimitlessTournamentRef = TypedDict('ModelLimitlessTournamentRef', {
    'date': NotRequired[str],
    'division': NotRequired[str],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'source': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlineTournamentsResponseDoc = TypedDict('ModelLimitlessOnlineTournamentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnlineTournamentsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnlineTournamentsResponse = TypedDict('ModelLimitlessOnlineTournamentsResponse', {
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'game': NotRequired[str],
    'has_more': NotRequired[bool],
    'limit': NotRequired[int],
    'organizer_id': NotRequired[int],
    'page': NotRequired[int],
    'tournaments': NotRequired[list[ModelLimitlessOnlineTournamentSummary]],
}, total=False)

ModelLimitlessOnlineTournamentSummary = TypedDict('ModelLimitlessOnlineTournamentSummary', {
    'date': NotRequired[str],
    'format': NotRequired[str],
    'game': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'organizer_id': NotRequired[int],
    'players': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlineTournamentResponseDoc = TypedDict('ModelLimitlessOnlineTournamentResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnlineTournamentResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnlineTournamentResponse = TypedDict('ModelLimitlessOnlineTournamentResponse', {
    'banned_cards': NotRequired[dict[str, Any]],
    'date': NotRequired[str],
    'decklists': NotRequired[bool],
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'game': NotRequired[str],
    'id': NotRequired[str],
    'is_online': NotRequired[bool],
    'is_public': NotRequired[bool],
    'multideck': NotRequired[bool],
    'name': NotRequired[str],
    'organizer': NotRequired[ModelLimitlessOnlineOrganizer],
    'phases': NotRequired[list[ModelLimitlessOnlinePhase]],
    'platform': NotRequired[str],
    'players': NotRequired[int],
    'special_rules': NotRequired[list[str]],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlinePhase = TypedDict('ModelLimitlessOnlinePhase', {
    'mode': NotRequired[str],
    'phase': NotRequired[int],
    'rounds': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelLimitlessOnlineOrganizer = TypedDict('ModelLimitlessOnlineOrganizer', {
    'id': NotRequired[int],
    'logo': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessOnlineStandingsResponseDoc = TypedDict('ModelLimitlessOnlineStandingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnlineStandingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnlineStandingsResponse = TypedDict('ModelLimitlessOnlineStandingsResponse', {
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'standings': NotRequired[list[ModelLimitlessOnlineStanding]],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlineStanding = TypedDict('ModelLimitlessOnlineStanding', {
    'country': NotRequired[str],
    'deck': NotRequired[ModelLimitlessOnlineDeck],
    'decklist': NotRequired[dict[str, Any]],
    'decklists': NotRequired[dict[str, Any]],
    'decks': NotRequired[dict[str, ModelLimitlessOnlineDeck]],
    'drop': NotRequired[int],
    'name': NotRequired[str],
    'placing': NotRequired[int],
    'player': NotRequired[str],
    'record': NotRequired[ModelLimitlessOnlineRecord],
}, total=False)

ModelLimitlessOnlineRecord = TypedDict('ModelLimitlessOnlineRecord', {
    'losses': NotRequired[int],
    'ties': NotRequired[int],
    'wins': NotRequired[int],
}, total=False)

ModelLimitlessOnlineDeck = TypedDict('ModelLimitlessOnlineDeck', {
    'icons': NotRequired[list[str]],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessOnlineScheduleResponseDoc = TypedDict('ModelLimitlessOnlineScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnlineScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnlineScheduleResponse = TypedDict('ModelLimitlessOnlineScheduleResponse', {
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'game': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'platform': NotRequired[str],
    'status': NotRequired[str],
    'time': NotRequired[str],
    'total_pages': NotRequired[int],
    'tournaments': NotRequired[list[ModelLimitlessOnlineScheduleRow]],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlineScheduleRow = TypedDict('ModelLimitlessOnlineScheduleRow', {
    'attributes': NotRequired[dict[str, str]],
    'capacity': NotRequired[int],
    'date': NotRequired[str],
    'format': NotRequired[str],
    'game': NotRequired[str],
    'id': NotRequired[str],
    'in_person': NotRequired[bool],
    'name': NotRequired[str],
    'organizer': NotRequired[ModelLimitlessOnlineOrganizerRef],
    'platform': NotRequired[ModelLimitlessOnlinePlatformRef],
    'players': NotRequired[int],
    'register_url': NotRequired[str],
    'registration_open': NotRequired[bool],
    'registrations': NotRequired[str],
    'tags': NotRequired[list[str]],
    'url': NotRequired[str],
    'winner': NotRequired[ModelLimitlessOnlineWinnerRef],
}, total=False)

ModelLimitlessOnlineWinnerRef = TypedDict('ModelLimitlessOnlineWinnerRef', {
    'country': NotRequired[str],
    'name': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelLimitlessOnlinePlatformRef = TypedDict('ModelLimitlessOnlinePlatformRef', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessOnlineOrganizerRef = TypedDict('ModelLimitlessOnlineOrganizerRef', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlinePairingsResponseDoc = TypedDict('ModelLimitlessOnlinePairingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnlinePairingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnlinePairingsResponse = TypedDict('ModelLimitlessOnlinePairingsResponse', {
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'pairings': NotRequired[list[ModelLimitlessOnlinePairing]],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlinePairing = TypedDict('ModelLimitlessOnlinePairing', {
    'bans': NotRequired[dict[str, Any]],
    'games': NotRequired[dict[str, Any]],
    'match': NotRequired[str],
    'phase': NotRequired[int],
    'player1': NotRequired[str],
    'player2': NotRequired[str],
    'result': NotRequired[Literal['player1', 'player2', 'tie', 'double_loss', 'bye', 'tardiness_loss', 'pending', 'unknown']],
    'round': NotRequired[int],
    'table': NotRequired[int],
    'winner': NotRequired[str],
}, total=False)

ModelLimitlessOnlineOrganizerResponseDoc = TypedDict('ModelLimitlessOnlineOrganizerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnlineOrganizerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnlineOrganizerResponse = TypedDict('ModelLimitlessOnlineOrganizerResponse', {
    'completed': NotRequired[list[ModelLimitlessOnlineScheduleRow]],
    'description': NotRequired[str],
    'description_html': NotRequired[str],
    'fetched_at': NotRequired[str],
    'id': NotRequired[int],
    'in_progress': NotRequired[list[ModelLimitlessOnlineScheduleRow]],
    'links': NotRequired[list[str]],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'series': NotRequired[list[ModelLimitlessOnlineSeries]],
    'socials': NotRequired[list[ModelLimitlessOnlineSocialLink]],
    'upcoming': NotRequired[list[ModelLimitlessOnlineScheduleRow]],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlineSocialLink = TypedDict('ModelLimitlessOnlineSocialLink', {
    'kind': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlineSeries = TypedDict('ModelLimitlessOnlineSeries', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'status': NotRequired[str],
    'tournaments': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlineMetagameFiltersResponseDoc = TypedDict('ModelLimitlessOnlineMetagameFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnlineMetagameFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnlineMetagameFiltersResponse = TypedDict('ModelLimitlessOnlineMetagameFiltersResponse', {
    'combine_supported': NotRequired[bool],
    'default_set': NotRequired[str],
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'formats': NotRequired[list[ModelLimitlessFilterOption]],
    'game': NotRequired[str],
    'games': NotRequired[list[ModelLimitlessFilterOption]],
    'rotation_required': NotRequired[bool],
    'sets': NotRequired[list[ModelLimitlessMetagameSetOption]],
}, total=False)

ModelLimitlessMetagameSetOption = TypedDict('ModelLimitlessMetagameSetOption', {
    'group': NotRequired[str],
    'label': NotRequired[str],
    'rotation': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelLimitlessFilterOption = TypedDict('ModelLimitlessFilterOption', {
    'group': NotRequired[str],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelLimitlessOnlineMetagameResponseDoc = TypedDict('ModelLimitlessOnlineMetagameResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnlineMetagameResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnlineMetagameResponse = TypedDict('ModelLimitlessOnlineMetagameResponse', {
    'combine': NotRequired[bool],
    'decks': NotRequired[list[ModelLimitlessOnlineMetagameDeck]],
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'format_name': NotRequired[str],
    'game': NotRequired[str],
    'game_name': NotRequired[str],
    'match_unit': NotRequired[str],
    'matches': NotRequired[int],
    'players': NotRequired[int],
    'set': NotRequired[ModelLimitlessOnlineMetagameSet],
    'stats_note': NotRequired[str],
    'tournaments': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessOnlineMetagameSet = TypedDict('ModelLimitlessOnlineMetagameSet', {
    'code': NotRequired[str],
    'name': NotRequired[str],
    'rotation': NotRequired[str],
}, total=False)

ModelLimitlessOnlineMetagameDeck = TypedDict('ModelLimitlessOnlineMetagameDeck', {
    'count': NotRequired[int],
    'icons': NotRequired[list[str]],
    'losses': NotRequired[int],
    'matchups_url': NotRequired[str],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'share': NotRequired[float],
    'share_pct': NotRequired[float],
    'slug': NotRequired[str],
    'ties': NotRequired[int],
    'url': NotRequired[str],
    'win_rate': NotRequired[float],
    'win_rate_pct': NotRequired[float],
    'wins': NotRequired[int],
}, total=False)

ModelLimitlessOnePieceCardsResponseDoc = TypedDict('ModelLimitlessOnePieceCardsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnePieceCardsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnePieceCardsResponse = TypedDict('ModelLimitlessOnePieceCardsResponse', {
    'cards': NotRequired[list[ModelLimitlessOnePieceCardSummary]],
    'fetched_at': NotRequired[str],
    'lang': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'q': NotRequired[str],
    'sort': NotRequired[str],
    'summary': NotRequired[str],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
    'unique': NotRequired[str],
}, total=False)

ModelLimitlessOnePieceCardSummary = TypedDict('ModelLimitlessOnePieceCardSummary', {
    'category': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'language': NotRequired[str],
    'name': NotRequired[str],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'rarity': NotRequired[str],
    'url': NotRequired[str],
    'variant': NotRequired[int],
}, total=False)

ModelLimitlessOnePieceCardResponseDoc = TypedDict('ModelLimitlessOnePieceCardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessOnePieceCardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessOnePieceCardResponse = TypedDict('ModelLimitlessOnePieceCardResponse', {
    'attribute': NotRequired[str],
    'block': NotRequired[str],
    'cardmarket_url': NotRequired[str],
    'category': NotRequired[str],
    'color': NotRequired[str],
    'cost': NotRequired[int],
    'counter': NotRequired[int],
    'database_id': NotRequired[int],
    'effect': NotRequired[str],
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'illustrator': NotRequired[str],
    'language': NotRequired[str],
    'life': NotRequired[int],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'power': NotRequired[int],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'rarity': NotRequired[str],
    'release_date': NotRequired[str],
    'set': NotRequired[str],
    'set_name': NotRequired[str],
    'set_slug': NotRequired[str],
    'style': NotRequired[str],
    'tcgplayer_id': NotRequired[int],
    'tcgplayer_slug': NotRequired[str],
    'tcgplayer_url': NotRequired[str],
    'trigger': NotRequired[str],
    'types': NotRequired[str],
    'url': NotRequired[str],
    'variant': NotRequired[int],
}, total=False)

ModelLimitlessGamesResponseDoc = TypedDict('ModelLimitlessGamesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessGamesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessGamesResponse = TypedDict('ModelLimitlessGamesResponse', {
    'fetched_at': NotRequired[str],
    'games': NotRequired[list[ModelLimitlessGame]],
}, total=False)

ModelLimitlessGame = TypedDict('ModelLimitlessGame', {
    'formats': NotRequired[list[ModelLimitlessGameOption]],
    'id': NotRequired[str],
    'metagame': NotRequired[bool],
    'name': NotRequired[str],
    'platforms': NotRequired[list[ModelLimitlessGameOption]],
}, total=False)

ModelLimitlessGameOption = TypedDict('ModelLimitlessGameOption', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessFiltersResponseDoc = TypedDict('ModelLimitlessFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessFiltersResponse = TypedDict('ModelLimitlessFiltersResponse', {
    'card_languages': NotRequired[list[str]],
    'card_sorts': NotRequired[list[str]],
    'card_unique': NotRequired[list[str]],
    'deck_ranks': NotRequired[list[str]],
    'decklist_languages': NotRequired[list[str]],
    'decklist_modes': NotRequired[list[str]],
    'decklist_sorts': NotRequired[list[str]],
    'divisions': NotRequired[list[ModelLimitlessFilterOption]],
    'fetched_at': NotRequired[str],
    'format_code_pattern': NotRequired[str],
    'format_codes': NotRequired[list[ModelLimitlessFormatGroup]],
    'formats': NotRequired[list[ModelLimitlessFilterOption]],
    'metagame_games': NotRequired[list[str]],
    'onepiece_card_detail_languages': NotRequired[list[str]],
    'onepiece_card_languages': NotRequired[list[str]],
    'onepiece_card_sorts': NotRequired[list[str]],
    'onepiece_card_unique': NotRequired[list[str]],
    'per_page': NotRequired[list[int]],
    'player_ranks': NotRequired[list[ModelLimitlessFilterOption]],
    'pocket_card_sorts': NotRequired[list[str]],
    'pocket_card_unique': NotRequired[list[str]],
    'regions': NotRequired[list[ModelLimitlessFilterOption]],
    'season_pattern': NotRequired[str],
    'sources': NotRequired[list[str]],
    'times': NotRequired[list[ModelLimitlessFilterOption]],
    'tournament_divisions': NotRequired[list[str]],
    'types': NotRequired[list[ModelLimitlessFilterOption]],
    'zones': NotRequired[list[ModelLimitlessFilterOption]],
}, total=False)

ModelLimitlessFormatGroup = TypedDict('ModelLimitlessFormatGroup', {
    'codes': NotRequired[list[ModelLimitlessFilterOption]],
    'format': NotRequired[str],
}, total=False)

ModelLimitlessDecksResponseDoc = TypedDict('ModelLimitlessDecksResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessDecksResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessDecksResponse = TypedDict('ModelLimitlessDecksResponse', {
    'decks': NotRequired[list[ModelLimitlessArchetypeShare]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'metric': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'q': NotRequired[str],
    'rank': NotRequired[str],
    'total_pages': NotRequired[int],
    'variants': NotRequired[bool],
}, total=False)

ModelLimitlessArchetypeShare = TypedDict('ModelLimitlessArchetypeShare', {
    'annotation': NotRequired[str],
    'icons': NotRequired[list[str]],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'share_pct': NotRequired[float],
    'url': NotRequired[str],
    'value': NotRequired[float],
    'value_text': NotRequired[str],
    'variant_id': NotRequired[str],
}, total=False)

ModelLimitlessDecklistsResponseDoc = TypedDict('ModelLimitlessDecklistsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessDecklistsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessDecklistsResponse = TypedDict('ModelLimitlessDecklistsResponse', {
    'decklists': NotRequired[list[ModelLimitlessDecklistSummary]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[str],
    'total_pages': NotRequired[int],
}, total=False)

ModelLimitlessDecklistSummary = TypedDict('ModelLimitlessDecklistSummary', {
    'format': NotRequired[str],
    'icons': NotRequired[list[str]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'placing': NotRequired[int],
    'player_name': NotRequired[str],
    'points': NotRequired[int],
    'rank': NotRequired[int],
    'tournament': NotRequired[ModelLimitlessTournamentRef],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessDecklistResponseDoc = TypedDict('ModelLimitlessDecklistResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessDecklistResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessDecklistResponse = TypedDict('ModelLimitlessDecklistResponse', {
    'card_count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'lang': NotRequired[str],
    'mode': NotRequired[str],
    'played_by': NotRequired[list[ModelLimitlessDecklistPlacement]],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'sections': NotRequired[list[ModelLimitlessDecklistSection]],
    'source': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessDecklistSection = TypedDict('ModelLimitlessDecklistSection', {
    'cards': NotRequired[list[ModelLimitlessDecklistCard]],
    'count': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessDecklistCard = TypedDict('ModelLimitlessDecklistCard', {
    'count': NotRequired[int],
    'lang': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'set': NotRequired[str],
    'set_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessDecklistPlacement = TypedDict('ModelLimitlessDecklistPlacement', {
    'placing': NotRequired[int],
    'player': NotRequired[ModelLimitlessPlayerRef],
    'tournament': NotRequired[ModelLimitlessTournamentRef],
}, total=False)

ModelLimitlessDeckCardsResponseDoc = TypedDict('ModelLimitlessDeckCardsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessDeckCardsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessDeckCardsResponse = TypedDict('ModelLimitlessDeckCardsResponse', {
    'decklist_count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'format': NotRequired[str],
    'format_name': NotRequired[str],
    'formats': NotRequired[list[ModelLimitlessAverageChoice]],
    'id': NotRequired[int],
    'label': NotRequired[str],
    'lang': NotRequired[str],
    'mode': NotRequired[str],
    'name': NotRequired[str],
    'note': NotRequired[str],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'sections': NotRequired[list[ModelLimitlessAverageCardSection]],
    'total_money_usd': NotRequired[int],
    'total_points': NotRequired[int],
    'url': NotRequired[str],
    'variant': NotRequired[str],
    'variants': NotRequired[list[ModelLimitlessDeckVariant]],
}, total=False)

ModelLimitlessDeckVariant = TypedDict('ModelLimitlessDeckVariant', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessDeckResponseDoc = TypedDict('ModelLimitlessDeckResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessDeckResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessDeckResponse = TypedDict('ModelLimitlessDeckResponse', {
    'core_cards': NotRequired[list[ModelLimitlessCoreCard]],
    'core_cards_format': NotRequired[str],
    'fetched_at': NotRequired[str],
    'highlights': NotRequired[list[str]],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'results': NotRequired[list[ModelLimitlessDeckResult]],
    'stream_matches': NotRequired[list[ModelLimitlessStreamMatch]],
    'top_players': NotRequired[list[ModelLimitlessDeckPlayer]],
    'total_money_usd': NotRequired[int],
    'total_points': NotRequired[int],
    'url': NotRequired[str],
    'variant': NotRequired[str],
    'variants': NotRequired[list[ModelLimitlessDeckVariant]],
}, total=False)

ModelLimitlessDeckPlayer = TypedDict('ModelLimitlessDeckPlayer', {
    'player': NotRequired[ModelLimitlessPlayerRef],
    'points': NotRequired[int],
    'rank': NotRequired[int],
}, total=False)

ModelLimitlessStreamMatch = TypedDict('ModelLimitlessStreamMatch', {
    'deck1': NotRequired[ModelLimitlessDeckRef],
    'deck2': NotRequired[ModelLimitlessDeckRef],
    'player1': NotRequired[str],
    'player2': NotRequired[str],
    'round': NotRequired[str],
    'score': NotRequired[str],
    'tournament': NotRequired[ModelLimitlessTournamentRef],
    'video_url': NotRequired[str],
    'winner': NotRequired[str],
}, total=False)

ModelLimitlessDeckResult = TypedDict('ModelLimitlessDeckResult', {
    'decklist_id': NotRequired[str],
    'decklist_url': NotRequired[str],
    'format': NotRequired[str],
    'icons': NotRequired[list[str]],
    'placing': NotRequired[int],
    'player': NotRequired[ModelLimitlessPlayerRef],
    'tournament': NotRequired[ModelLimitlessTournamentRef],
}, total=False)

ModelLimitlessCoreCard = TypedDict('ModelLimitlessCoreCard', {
    'count': NotRequired[int],
    'detail': NotRequired[str],
    'image_url': NotRequired[str],
    'number': NotRequired[str],
    'set': NotRequired[str],
    'share_pct': NotRequired[float],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessCardsResponseDoc = TypedDict('ModelLimitlessCardsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessCardsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessCardsResponse = TypedDict('ModelLimitlessCardsResponse', {
    'cards': NotRequired[list[ModelLimitlessCardSummary]],
    'fetched_at': NotRequired[str],
    'lang': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'q': NotRequired[str],
    'sort': NotRequired[str],
    'summary': NotRequired[str],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
    'unique': NotRequired[str],
}, total=False)

ModelLimitlessCardSummary = TypedDict('ModelLimitlessCardSummary', {
    'category': NotRequired[str],
    'energy_type': NotRequired[str],
    'image_url': NotRequired[str],
    'japanese': NotRequired[bool],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'rarity': NotRequired[str],
    'set': NotRequired[str],
    'set_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessCardPageResponseDoc = TypedDict('ModelLimitlessCardPageResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessCardPageResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessCardPageResponse = TypedDict('ModelLimitlessCardPageResponse', {
    'artist': NotRequired[str],
    'city_league_decklists_total': NotRequired[int],
    'city_league_decklists_url': NotRequired[str],
    'decklists': NotRequired[list[ModelLimitlessCardDecklistRef]],
    'decklists_total': NotRequired[int],
    'decklists_url': NotRequired[str],
    'fetched_at': NotRequired[str],
    'format_groups': NotRequired[list[ModelLimitlessCardFormatGroup]],
    'legality': NotRequired[list[ModelLimitlessCardLegality]],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'prints': NotRequired[list[ModelLimitlessCardPrint]],
    'regulation_mark': NotRequired[str],
    'set': NotRequired[str],
    'source': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessCardPrint = TypedDict('ModelLimitlessCardPrint', {
    'current': NotRequired[bool],
    'number': NotRequired[str],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'region': NotRequired[str],
    'set': NotRequired[str],
    'set_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelLimitlessCardLegality = TypedDict('ModelLimitlessCardLegality', {
    'format': NotRequired[str],
    'legal': NotRequired[bool],
    'name': NotRequired[str],
    'status': NotRequired[str],
}, total=False)

ModelLimitlessCardFormatGroup = TypedDict('ModelLimitlessCardFormatGroup', {
    'formats': NotRequired[list[ModelLimitlessCardLegality]],
    'name': NotRequired[str],
}, total=False)

ModelLimitlessCardDecklistRef = TypedDict('ModelLimitlessCardDecklistRef', {
    'decklist_id': NotRequired[str],
    'decklist_url': NotRequired[str],
    'icons': NotRequired[list[str]],
    'placing': NotRequired[int],
    'title': NotRequired[str],
    'tournament': NotRequired[ModelLimitlessTournamentRef],
}, total=False)

ModelLimitlessCardResponseDoc = TypedDict('ModelLimitlessCardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelLimitlessCardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelLimitlessCardResponse = TypedDict('ModelLimitlessCardResponse', {
    'ability': NotRequired[ModelLimitlessCardAbility],
    'attacks': NotRequired[list[ModelLimitlessCardAttack]],
    'card_type': NotRequired[str],
    'cardmarket_url': NotRequired[str],
    'effect': NotRequired[str],
    'fetched_at': NotRequired[str],
    'hp': NotRequired[int],
    'language': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'price_eur': NotRequired[float],
    'price_usd': NotRequired[float],
    'rarity': NotRequired[str],
    'region': NotRequired[str],
    'regulation': NotRequired[str],
    'resistance': NotRequired[str],
    'retreat': NotRequired[int],
    'set': NotRequired[str],
    'stage': NotRequired[str],
    'tcgplayer_slug': NotRequired[str],
    'trait': NotRequired[ModelLimitlessCardAbility],
    'translation': NotRequired[bool],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'weakness': NotRequired[str],
}, total=False)

LimitlessCardResponse = ModelLimitlessCardResponseDoc
LimitlessCardParams = TypedDict('LimitlessCardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set': Required[str],
    'number': Required[str],
    'lang': NotRequired[Literal['en', 'de', 'fr', 'it', 'es', 'la', 'pt', 'jp', 'jp-en']],
}, total=False)

LimitlessCardPageResponse = ModelLimitlessCardPageResponseDoc
LimitlessCardPageParams = TypedDict('LimitlessCardPageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set': Required[str],
    'number': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'all_formats': NotRequired[bool],
}, total=False)

LimitlessCardsResponse = ModelLimitlessCardsResponseDoc
LimitlessCardsParams = TypedDict('LimitlessCardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'lang': NotRequired[Literal['en', 'de', 'fr', 'it', 'es', 'la', 'pt', 'jp', 'jp-en', 'all']],
    'unique': NotRequired[Literal['prints', 'cards', 'text']],
    'sort': NotRequired[Literal['set', 'name', 'type', 'usd', 'eur', 'pokedex', 'rarity']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessDeckResponse = ModelLimitlessDeckResponseDoc
LimitlessDeckParams = TypedDict('LimitlessDeckParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'variant': NotRequired[str],
    'format': NotRequired[str],
}, total=False)

LimitlessDeckCardsResponse = ModelLimitlessDeckCardsResponseDoc
LimitlessDeckCardsParams = TypedDict('LimitlessDeckCardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'variant': NotRequired[str],
    'format': NotRequired[str],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessDecklistResponse = ModelLimitlessDecklistResponseDoc
LimitlessDecklistParams = TypedDict('LimitlessDecklistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessDecklistsResponse = ModelLimitlessDecklistsResponseDoc
LimitlessDecklistsParams = TypedDict('LimitlessDecklistsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort': NotRequired[Literal['last', 'rank']],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessDecksResponse = ModelLimitlessDecksResponseDoc
LimitlessDecksParams = TypedDict('LimitlessDecksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'rank': NotRequired[Literal['points', 'money', 'day2s', 'cuts', 'wins']],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'variants': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessFiltersResponse = ModelLimitlessFiltersResponseDoc
LimitlessFiltersParams = TypedDict('LimitlessFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LimitlessGamesResponse = ModelLimitlessGamesResponseDoc
LimitlessGamesParams = TypedDict('LimitlessGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

LimitlessOnepieceCardResponse = ModelLimitlessOnePieceCardResponseDoc
LimitlessOnepieceCardParams = TypedDict('LimitlessOnepieceCardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'variant': NotRequired[int],
    'lang': NotRequired[Literal['en', 'jp']],
}, total=False)

LimitlessOnepieceCardsResponse = ModelLimitlessOnePieceCardsResponseDoc
LimitlessOnepieceCardsParams = TypedDict('LimitlessOnepieceCardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'lang': NotRequired[Literal['en', 'jp', 'all']],
    'unique': NotRequired[Literal['prints', 'cards', 'text']],
    'sort': NotRequired[Literal['set', 'id', 'name', 'category', 'color', 'cost', 'power', 'rarity', 'usd', 'eur']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessOnlineMetagameResponse = ModelLimitlessOnlineMetagameResponseDoc
LimitlessOnlineMetagameParams = TypedDict('LimitlessOnlineMetagameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': NotRequired[Literal['PTCG', 'OP', 'DCG', 'POCKET']],
    'format': NotRequired[str],
    'set': NotRequired[str],
    'rotation': NotRequired[str],
    'combine': NotRequired[bool],
}, total=False)

LimitlessOnlineMetagameFiltersResponse = ModelLimitlessOnlineMetagameFiltersResponseDoc
LimitlessOnlineMetagameFiltersParams = TypedDict('LimitlessOnlineMetagameFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': NotRequired[Literal['PTCG', 'OP', 'DCG', 'POCKET']],
    'format': NotRequired[str],
}, total=False)

LimitlessOnlineOrganizerResponse = ModelLimitlessOnlineOrganizerResponseDoc
LimitlessOnlineOrganizerParams = TypedDict('LimitlessOnlineOrganizerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

LimitlessOnlinePairingsResponse = ModelLimitlessOnlinePairingsResponseDoc
LimitlessOnlinePairingsParams = TypedDict('LimitlessOnlinePairingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LimitlessOnlineScheduleResponse = ModelLimitlessOnlineScheduleResponseDoc
LimitlessOnlineScheduleParams = TypedDict('LimitlessOnlineScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'status': NotRequired[Literal['upcoming', 'ongoing', 'completed']],
    'game': NotRequired[list[Literal['PTCG', 'VGC', 'OP', 'DCG', 'FW', 'DBS', 'BSS', 'GUNDAM', 'LORCANA', 'SWU', 'RB', 'POCKET', 'PGO', 'other']]],
    'format': NotRequired[str],
    'platform': NotRequired[list[Literal['PTCGL', 'PTCGO', 'SIM', 'CAM', 'SWITCH', 'PB', 'TTS']]],
    'type': NotRequired[list[Literal['online', 'irl', '3v3', 'featured', 'special', 'multideck']]],
    'time': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessOnlineStandingsResponse = ModelLimitlessOnlineStandingsResponseDoc
LimitlessOnlineStandingsParams = TypedDict('LimitlessOnlineStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LimitlessOnlineTournamentResponse = ModelLimitlessOnlineTournamentResponseDoc
LimitlessOnlineTournamentParams = TypedDict('LimitlessOnlineTournamentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

LimitlessOnlineTournamentsResponse = ModelLimitlessOnlineTournamentsResponseDoc
LimitlessOnlineTournamentsParams = TypedDict('LimitlessOnlineTournamentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': NotRequired[Literal['PTCG', 'VGC', 'OP', 'DCG', 'FW', 'DBS', 'BSS', 'GUNDAM', 'LORCANA', 'SWU', 'RB', 'POCKET', 'PGO', 'other']],
    'format': NotRequired[str],
    'organizer_id': NotRequired[int],
    'limit': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

LimitlessPlayerResponse = ModelLimitlessPlayerResponseDoc
LimitlessPlayerParams = TypedDict('LimitlessPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'all_results': NotRequired[bool],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
}, total=False)

LimitlessPlayersResponse = ModelLimitlessPlayersResponseDoc
LimitlessPlayersParams = TypedDict('LimitlessPlayersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'rank': NotRequired[Literal['points', 'money', 'day2s', 'cuts', 'wins', 'awards']],
    'zone': NotRequired[str],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessPocketCardResponse = ModelLimitlessPocketCardResponseDoc
LimitlessPocketCardParams = TypedDict('LimitlessPocketCardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set': Required[str],
    'number': Required[str],
}, total=False)

LimitlessPocketCardsResponse = ModelLimitlessPocketCardsResponseDoc
LimitlessPocketCardsParams = TypedDict('LimitlessPocketCardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'unique': NotRequired[Literal['prints', 'cards']],
    'sort': NotRequired[Literal['set', 'name', 'type', 'rarity', 'pokedex']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentResponse = ModelLimitlessTournamentResponseDoc
LimitlessTournamentParams = TypedDict('LimitlessTournamentParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
}, total=False)

LimitlessTournamentCardsResponse = ModelLimitlessTournamentCardsResponseDoc
LimitlessTournamentCardsParams = TypedDict('LimitlessTournamentCardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
    'deck': NotRequired[str],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessTournamentStatisticsResponse = ModelLimitlessTournamentStatisticsResponseDoc
LimitlessTournamentStatisticsParams = TypedDict('LimitlessTournamentStatisticsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
}, total=False)

LimitlessTournamentsResponse = ModelLimitlessTournamentsResponseDoc
LimitlessTournamentsParams = TypedDict('LimitlessTournamentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentsJapanResponse = ModelLimitlessJapanTournamentsResponseDoc
LimitlessTournamentsJapanParams = TypedDict('LimitlessTournamentsJapanParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentsUpcomingResponse = ModelLimitlessTournamentsResponseDoc
LimitlessTournamentsUpcomingParams = TypedDict('LimitlessTournamentsUpcomingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
}, total=False)

class LimitlessGroup:
    @overload
    def card(self, **params: Unpack[LimitlessCardStreamParams]) -> BinaryIO: ...
    @overload
    def card(self, **params: Unpack[LimitlessCardTextResponseParams]) -> str: ...
    @overload
    def card(self, **params: Unpack[LimitlessCardDefaultParams]) -> LimitlessCardResponse: ...
    @overload
    def card_page(self, **params: Unpack[LimitlessCardPageStreamParams]) -> BinaryIO: ...
    @overload
    def card_page(self, **params: Unpack[LimitlessCardPageTextResponseParams]) -> str: ...
    @overload
    def card_page(self, **params: Unpack[LimitlessCardPageDefaultParams]) -> LimitlessCardPageResponse: ...
    @overload
    def cards(self, **params: Unpack[LimitlessCardsStreamParams]) -> BinaryIO: ...
    @overload
    def cards(self, **params: Unpack[LimitlessCardsTextResponseParams]) -> str: ...
    @overload
    def cards(self, **params: Unpack[LimitlessCardsDefaultParams]) -> LimitlessCardsResponse: ...
    @overload
    def deck(self, **params: Unpack[LimitlessDeckStreamParams]) -> BinaryIO: ...
    @overload
    def deck(self, **params: Unpack[LimitlessDeckTextResponseParams]) -> str: ...
    @overload
    def deck(self, **params: Unpack[LimitlessDeckDefaultParams]) -> LimitlessDeckResponse: ...
    @overload
    def deck_cards(self, **params: Unpack[LimitlessDeckCardsStreamParams]) -> BinaryIO: ...
    @overload
    def deck_cards(self, **params: Unpack[LimitlessDeckCardsTextResponseParams]) -> str: ...
    @overload
    def deck_cards(self, **params: Unpack[LimitlessDeckCardsDefaultParams]) -> LimitlessDeckCardsResponse: ...
    @overload
    def decklist(self, **params: Unpack[LimitlessDecklistStreamParams]) -> BinaryIO: ...
    @overload
    def decklist(self, **params: Unpack[LimitlessDecklistTextResponseParams]) -> str: ...
    @overload
    def decklist(self, **params: Unpack[LimitlessDecklistDefaultParams]) -> LimitlessDecklistResponse: ...
    @overload
    def decklists(self, **params: Unpack[LimitlessDecklistsStreamParams]) -> BinaryIO: ...
    @overload
    def decklists(self, **params: Unpack[LimitlessDecklistsTextResponseParams]) -> str: ...
    @overload
    def decklists(self, **params: Unpack[LimitlessDecklistsDefaultParams]) -> LimitlessDecklistsResponse: ...
    @overload
    def decks(self, **params: Unpack[LimitlessDecksStreamParams]) -> BinaryIO: ...
    @overload
    def decks(self, **params: Unpack[LimitlessDecksTextResponseParams]) -> str: ...
    @overload
    def decks(self, **params: Unpack[LimitlessDecksDefaultParams]) -> LimitlessDecksResponse: ...
    @overload
    def filters(self, **params: Unpack[LimitlessFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[LimitlessFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[LimitlessFiltersDefaultParams]) -> LimitlessFiltersResponse: ...
    @overload
    def games(self, **params: Unpack[LimitlessGamesStreamParams]) -> BinaryIO: ...
    @overload
    def games(self, **params: Unpack[LimitlessGamesTextResponseParams]) -> str: ...
    @overload
    def games(self, **params: Unpack[LimitlessGamesDefaultParams]) -> LimitlessGamesResponse: ...
    @overload
    def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardStreamParams]) -> BinaryIO: ...
    @overload
    def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardTextResponseParams]) -> str: ...
    @overload
    def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardDefaultParams]) -> LimitlessOnepieceCardResponse: ...
    @overload
    def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsStreamParams]) -> BinaryIO: ...
    @overload
    def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsTextResponseParams]) -> str: ...
    @overload
    def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsDefaultParams]) -> LimitlessOnepieceCardsResponse: ...
    @overload
    def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameStreamParams]) -> BinaryIO: ...
    @overload
    def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameTextResponseParams]) -> str: ...
    @overload
    def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameDefaultParams]) -> LimitlessOnlineMetagameResponse: ...
    @overload
    def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersTextResponseParams]) -> str: ...
    @overload
    def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersDefaultParams]) -> LimitlessOnlineMetagameFiltersResponse: ...
    @overload
    def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerStreamParams]) -> BinaryIO: ...
    @overload
    def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerTextResponseParams]) -> str: ...
    @overload
    def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerDefaultParams]) -> LimitlessOnlineOrganizerResponse: ...
    @overload
    def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsStreamParams]) -> BinaryIO: ...
    @overload
    def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsTextResponseParams]) -> str: ...
    @overload
    def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsDefaultParams]) -> LimitlessOnlinePairingsResponse: ...
    @overload
    def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleTextResponseParams]) -> str: ...
    @overload
    def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleDefaultParams]) -> LimitlessOnlineScheduleResponse: ...
    @overload
    def online_standings(self, **params: Unpack[LimitlessOnlineStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def online_standings(self, **params: Unpack[LimitlessOnlineStandingsTextResponseParams]) -> str: ...
    @overload
    def online_standings(self, **params: Unpack[LimitlessOnlineStandingsDefaultParams]) -> LimitlessOnlineStandingsResponse: ...
    @overload
    def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentTextResponseParams]) -> str: ...
    @overload
    def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentDefaultParams]) -> LimitlessOnlineTournamentResponse: ...
    @overload
    def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsTextResponseParams]) -> str: ...
    @overload
    def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsDefaultParams]) -> LimitlessOnlineTournamentsResponse: ...
    @overload
    def player(self, **params: Unpack[LimitlessPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[LimitlessPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[LimitlessPlayerDefaultParams]) -> LimitlessPlayerResponse: ...
    @overload
    def players(self, **params: Unpack[LimitlessPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def players(self, **params: Unpack[LimitlessPlayersTextResponseParams]) -> str: ...
    @overload
    def players(self, **params: Unpack[LimitlessPlayersDefaultParams]) -> LimitlessPlayersResponse: ...
    @overload
    def pocket_card(self, **params: Unpack[LimitlessPocketCardStreamParams]) -> BinaryIO: ...
    @overload
    def pocket_card(self, **params: Unpack[LimitlessPocketCardTextResponseParams]) -> str: ...
    @overload
    def pocket_card(self, **params: Unpack[LimitlessPocketCardDefaultParams]) -> LimitlessPocketCardResponse: ...
    @overload
    def pocket_cards(self, **params: Unpack[LimitlessPocketCardsStreamParams]) -> BinaryIO: ...
    @overload
    def pocket_cards(self, **params: Unpack[LimitlessPocketCardsTextResponseParams]) -> str: ...
    @overload
    def pocket_cards(self, **params: Unpack[LimitlessPocketCardsDefaultParams]) -> LimitlessPocketCardsResponse: ...
    @overload
    def tournament(self, **params: Unpack[LimitlessTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def tournament(self, **params: Unpack[LimitlessTournamentTextResponseParams]) -> str: ...
    @overload
    def tournament(self, **params: Unpack[LimitlessTournamentDefaultParams]) -> LimitlessTournamentResponse: ...
    @overload
    def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsTextResponseParams]) -> str: ...
    @overload
    def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsDefaultParams]) -> LimitlessTournamentCardsResponse: ...
    @overload
    def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsTextResponseParams]) -> str: ...
    @overload
    def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsDefaultParams]) -> LimitlessTournamentStatisticsResponse: ...
    @overload
    def tournaments(self, **params: Unpack[LimitlessTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments(self, **params: Unpack[LimitlessTournamentsTextResponseParams]) -> str: ...
    @overload
    def tournaments(self, **params: Unpack[LimitlessTournamentsDefaultParams]) -> LimitlessTournamentsResponse: ...
    @overload
    def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanTextResponseParams]) -> str: ...
    @overload
    def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanDefaultParams]) -> LimitlessTournamentsJapanResponse: ...
    @overload
    def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingTextResponseParams]) -> str: ...
    @overload
    def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingDefaultParams]) -> LimitlessTournamentsUpcomingResponse: ...

OperationId = Literal[
    'limitless-card',
    'limitless-card-page',
    'limitless-cards',
    'limitless-deck',
    'limitless-deck-cards',
    'limitless-decklist',
    'limitless-decklists',
    'limitless-decks',
    'limitless-filters',
    'limitless-games',
    'limitless-onepiece-card',
    'limitless-onepiece-cards',
    'limitless-online-metagame',
    'limitless-online-metagame-filters',
    'limitless-online-organizer',
    'limitless-online-pairings',
    'limitless-online-schedule',
    'limitless-online-standings',
    'limitless-online-tournament',
    'limitless-online-tournaments',
    'limitless-player',
    'limitless-players',
    'limitless-pocket-card',
    'limitless-pocket-cards',
    'limitless-tournament',
    'limitless-tournament-cards',
    'limitless-tournament-statistics',
    'limitless-tournaments',
    'limitless-tournaments-japan',
    'limitless-tournaments-upcoming',
]

class CrawloraClient:
    limitless: LimitlessGroup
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
        operation_id: Literal['limitless-card'],
        params: LimitlessCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessCardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-card-page'],
        params: LimitlessCardPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessCardPageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-cards'],
        params: LimitlessCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessCardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-deck'],
        params: LimitlessDeckParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDeckResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-deck-cards'],
        params: LimitlessDeckCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDeckCardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-decklist'],
        params: LimitlessDecklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDecklistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-decklists'],
        params: LimitlessDecklistsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDecklistsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-decks'],
        params: LimitlessDecksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDecksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-filters'],
        params: LimitlessFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-games'],
        params: LimitlessGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-onepiece-card'],
        params: LimitlessOnepieceCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnepieceCardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-onepiece-cards'],
        params: LimitlessOnepieceCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnepieceCardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-online-metagame'],
        params: LimitlessOnlineMetagameParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineMetagameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-online-metagame-filters'],
        params: LimitlessOnlineMetagameFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineMetagameFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-online-organizer'],
        params: LimitlessOnlineOrganizerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineOrganizerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-online-pairings'],
        params: LimitlessOnlinePairingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlinePairingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-online-schedule'],
        params: LimitlessOnlineScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-online-standings'],
        params: LimitlessOnlineStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-online-tournament'],
        params: LimitlessOnlineTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineTournamentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-online-tournaments'],
        params: LimitlessOnlineTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineTournamentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-player'],
        params: LimitlessPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-players'],
        params: LimitlessPlayersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessPlayersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-pocket-card'],
        params: LimitlessPocketCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessPocketCardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-pocket-cards'],
        params: LimitlessPocketCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessPocketCardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-tournament'],
        params: LimitlessTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-tournament-cards'],
        params: LimitlessTournamentCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentCardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-tournament-statistics'],
        params: LimitlessTournamentStatisticsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentStatisticsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-tournaments'],
        params: LimitlessTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-tournaments-japan'],
        params: LimitlessTournamentsJapanParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentsJapanResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['limitless-tournaments-upcoming'],
        params: LimitlessTournamentsUpcomingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentsUpcomingResponse: ...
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
        operation_id: Literal['limitless-card'],
        params: LimitlessCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessCardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-card-page'],
        params: LimitlessCardPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessCardPageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-cards'],
        params: LimitlessCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessCardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-deck'],
        params: LimitlessDeckParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDeckResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-deck-cards'],
        params: LimitlessDeckCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDeckCardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-decklist'],
        params: LimitlessDecklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDecklistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-decklists'],
        params: LimitlessDecklistsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDecklistsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-decks'],
        params: LimitlessDecksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessDecksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-filters'],
        params: LimitlessFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-games'],
        params: LimitlessGamesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-onepiece-card'],
        params: LimitlessOnepieceCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnepieceCardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-onepiece-cards'],
        params: LimitlessOnepieceCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnepieceCardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-online-metagame'],
        params: LimitlessOnlineMetagameParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineMetagameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-online-metagame-filters'],
        params: LimitlessOnlineMetagameFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineMetagameFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-online-organizer'],
        params: LimitlessOnlineOrganizerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineOrganizerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-online-pairings'],
        params: LimitlessOnlinePairingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlinePairingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-online-schedule'],
        params: LimitlessOnlineScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-online-standings'],
        params: LimitlessOnlineStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-online-tournament'],
        params: LimitlessOnlineTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineTournamentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-online-tournaments'],
        params: LimitlessOnlineTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessOnlineTournamentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-player'],
        params: LimitlessPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-players'],
        params: LimitlessPlayersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessPlayersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-pocket-card'],
        params: LimitlessPocketCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessPocketCardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-pocket-cards'],
        params: LimitlessPocketCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessPocketCardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-tournament'],
        params: LimitlessTournamentParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-tournament-cards'],
        params: LimitlessTournamentCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentCardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-tournament-statistics'],
        params: LimitlessTournamentStatisticsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentStatisticsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-tournaments'],
        params: LimitlessTournamentsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-tournaments-japan'],
        params: LimitlessTournamentsJapanParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentsJapanResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['limitless-tournaments-upcoming'],
        params: LimitlessTournamentsUpcomingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> LimitlessTournamentsUpcomingResponse: ...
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

class LimitlessClient(CrawloraClient):
    def __enter__(self) -> LimitlessClient: ...
    @overload
    def card(self, **params: Unpack[LimitlessCardStreamParams]) -> BinaryIO: ...
    @overload
    def card(self, **params: Unpack[LimitlessCardTextResponseParams]) -> str: ...
    @overload
    def card(self, **params: Unpack[LimitlessCardDefaultParams]) -> LimitlessCardResponse: ...
    @overload
    def card_page(self, **params: Unpack[LimitlessCardPageStreamParams]) -> BinaryIO: ...
    @overload
    def card_page(self, **params: Unpack[LimitlessCardPageTextResponseParams]) -> str: ...
    @overload
    def card_page(self, **params: Unpack[LimitlessCardPageDefaultParams]) -> LimitlessCardPageResponse: ...
    @overload
    def cards(self, **params: Unpack[LimitlessCardsStreamParams]) -> BinaryIO: ...
    @overload
    def cards(self, **params: Unpack[LimitlessCardsTextResponseParams]) -> str: ...
    @overload
    def cards(self, **params: Unpack[LimitlessCardsDefaultParams]) -> LimitlessCardsResponse: ...
    @overload
    def deck(self, **params: Unpack[LimitlessDeckStreamParams]) -> BinaryIO: ...
    @overload
    def deck(self, **params: Unpack[LimitlessDeckTextResponseParams]) -> str: ...
    @overload
    def deck(self, **params: Unpack[LimitlessDeckDefaultParams]) -> LimitlessDeckResponse: ...
    @overload
    def deck_cards(self, **params: Unpack[LimitlessDeckCardsStreamParams]) -> BinaryIO: ...
    @overload
    def deck_cards(self, **params: Unpack[LimitlessDeckCardsTextResponseParams]) -> str: ...
    @overload
    def deck_cards(self, **params: Unpack[LimitlessDeckCardsDefaultParams]) -> LimitlessDeckCardsResponse: ...
    @overload
    def decklist(self, **params: Unpack[LimitlessDecklistStreamParams]) -> BinaryIO: ...
    @overload
    def decklist(self, **params: Unpack[LimitlessDecklistTextResponseParams]) -> str: ...
    @overload
    def decklist(self, **params: Unpack[LimitlessDecklistDefaultParams]) -> LimitlessDecklistResponse: ...
    @overload
    def decklists(self, **params: Unpack[LimitlessDecklistsStreamParams]) -> BinaryIO: ...
    @overload
    def decklists(self, **params: Unpack[LimitlessDecklistsTextResponseParams]) -> str: ...
    @overload
    def decklists(self, **params: Unpack[LimitlessDecklistsDefaultParams]) -> LimitlessDecklistsResponse: ...
    @overload
    def decks(self, **params: Unpack[LimitlessDecksStreamParams]) -> BinaryIO: ...
    @overload
    def decks(self, **params: Unpack[LimitlessDecksTextResponseParams]) -> str: ...
    @overload
    def decks(self, **params: Unpack[LimitlessDecksDefaultParams]) -> LimitlessDecksResponse: ...
    @overload
    def filters(self, **params: Unpack[LimitlessFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[LimitlessFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[LimitlessFiltersDefaultParams]) -> LimitlessFiltersResponse: ...
    @overload
    def games(self, **params: Unpack[LimitlessGamesStreamParams]) -> BinaryIO: ...
    @overload
    def games(self, **params: Unpack[LimitlessGamesTextResponseParams]) -> str: ...
    @overload
    def games(self, **params: Unpack[LimitlessGamesDefaultParams]) -> LimitlessGamesResponse: ...
    @overload
    def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardStreamParams]) -> BinaryIO: ...
    @overload
    def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardTextResponseParams]) -> str: ...
    @overload
    def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardDefaultParams]) -> LimitlessOnepieceCardResponse: ...
    @overload
    def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsStreamParams]) -> BinaryIO: ...
    @overload
    def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsTextResponseParams]) -> str: ...
    @overload
    def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsDefaultParams]) -> LimitlessOnepieceCardsResponse: ...
    @overload
    def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameStreamParams]) -> BinaryIO: ...
    @overload
    def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameTextResponseParams]) -> str: ...
    @overload
    def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameDefaultParams]) -> LimitlessOnlineMetagameResponse: ...
    @overload
    def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersTextResponseParams]) -> str: ...
    @overload
    def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersDefaultParams]) -> LimitlessOnlineMetagameFiltersResponse: ...
    @overload
    def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerStreamParams]) -> BinaryIO: ...
    @overload
    def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerTextResponseParams]) -> str: ...
    @overload
    def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerDefaultParams]) -> LimitlessOnlineOrganizerResponse: ...
    @overload
    def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsStreamParams]) -> BinaryIO: ...
    @overload
    def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsTextResponseParams]) -> str: ...
    @overload
    def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsDefaultParams]) -> LimitlessOnlinePairingsResponse: ...
    @overload
    def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleTextResponseParams]) -> str: ...
    @overload
    def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleDefaultParams]) -> LimitlessOnlineScheduleResponse: ...
    @overload
    def online_standings(self, **params: Unpack[LimitlessOnlineStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def online_standings(self, **params: Unpack[LimitlessOnlineStandingsTextResponseParams]) -> str: ...
    @overload
    def online_standings(self, **params: Unpack[LimitlessOnlineStandingsDefaultParams]) -> LimitlessOnlineStandingsResponse: ...
    @overload
    def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentTextResponseParams]) -> str: ...
    @overload
    def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentDefaultParams]) -> LimitlessOnlineTournamentResponse: ...
    @overload
    def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsTextResponseParams]) -> str: ...
    @overload
    def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsDefaultParams]) -> LimitlessOnlineTournamentsResponse: ...
    @overload
    def player(self, **params: Unpack[LimitlessPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[LimitlessPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[LimitlessPlayerDefaultParams]) -> LimitlessPlayerResponse: ...
    @overload
    def players(self, **params: Unpack[LimitlessPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def players(self, **params: Unpack[LimitlessPlayersTextResponseParams]) -> str: ...
    @overload
    def players(self, **params: Unpack[LimitlessPlayersDefaultParams]) -> LimitlessPlayersResponse: ...
    @overload
    def pocket_card(self, **params: Unpack[LimitlessPocketCardStreamParams]) -> BinaryIO: ...
    @overload
    def pocket_card(self, **params: Unpack[LimitlessPocketCardTextResponseParams]) -> str: ...
    @overload
    def pocket_card(self, **params: Unpack[LimitlessPocketCardDefaultParams]) -> LimitlessPocketCardResponse: ...
    @overload
    def pocket_cards(self, **params: Unpack[LimitlessPocketCardsStreamParams]) -> BinaryIO: ...
    @overload
    def pocket_cards(self, **params: Unpack[LimitlessPocketCardsTextResponseParams]) -> str: ...
    @overload
    def pocket_cards(self, **params: Unpack[LimitlessPocketCardsDefaultParams]) -> LimitlessPocketCardsResponse: ...
    @overload
    def tournament(self, **params: Unpack[LimitlessTournamentStreamParams]) -> BinaryIO: ...
    @overload
    def tournament(self, **params: Unpack[LimitlessTournamentTextResponseParams]) -> str: ...
    @overload
    def tournament(self, **params: Unpack[LimitlessTournamentDefaultParams]) -> LimitlessTournamentResponse: ...
    @overload
    def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsTextResponseParams]) -> str: ...
    @overload
    def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsDefaultParams]) -> LimitlessTournamentCardsResponse: ...
    @overload
    def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsTextResponseParams]) -> str: ...
    @overload
    def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsDefaultParams]) -> LimitlessTournamentStatisticsResponse: ...
    @overload
    def tournaments(self, **params: Unpack[LimitlessTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments(self, **params: Unpack[LimitlessTournamentsTextResponseParams]) -> str: ...
    @overload
    def tournaments(self, **params: Unpack[LimitlessTournamentsDefaultParams]) -> LimitlessTournamentsResponse: ...
    @overload
    def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanTextResponseParams]) -> str: ...
    @overload
    def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanDefaultParams]) -> LimitlessTournamentsJapanResponse: ...
    @overload
    def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingStreamParams]) -> BinaryIO: ...
    @overload
    def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingTextResponseParams]) -> str: ...
    @overload
    def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingDefaultParams]) -> LimitlessTournamentsUpcomingResponse: ...

class AsyncLimitlessClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncLimitlessClient: ...
    limitless: _AsyncLimitlessGroup
    @overload
    async def card(self, **params: Unpack[LimitlessCardStreamParams]) -> BinaryIO: ...
    @overload
    async def card(self, **params: Unpack[LimitlessCardTextResponseParams]) -> str: ...
    @overload
    async def card(self, **params: Unpack[LimitlessCardDefaultParams]) -> LimitlessCardResponse: ...
    @overload
    async def card_page(self, **params: Unpack[LimitlessCardPageStreamParams]) -> BinaryIO: ...
    @overload
    async def card_page(self, **params: Unpack[LimitlessCardPageTextResponseParams]) -> str: ...
    @overload
    async def card_page(self, **params: Unpack[LimitlessCardPageDefaultParams]) -> LimitlessCardPageResponse: ...
    @overload
    async def cards(self, **params: Unpack[LimitlessCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def cards(self, **params: Unpack[LimitlessCardsTextResponseParams]) -> str: ...
    @overload
    async def cards(self, **params: Unpack[LimitlessCardsDefaultParams]) -> LimitlessCardsResponse: ...
    @overload
    async def deck(self, **params: Unpack[LimitlessDeckStreamParams]) -> BinaryIO: ...
    @overload
    async def deck(self, **params: Unpack[LimitlessDeckTextResponseParams]) -> str: ...
    @overload
    async def deck(self, **params: Unpack[LimitlessDeckDefaultParams]) -> LimitlessDeckResponse: ...
    @overload
    async def deck_cards(self, **params: Unpack[LimitlessDeckCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def deck_cards(self, **params: Unpack[LimitlessDeckCardsTextResponseParams]) -> str: ...
    @overload
    async def deck_cards(self, **params: Unpack[LimitlessDeckCardsDefaultParams]) -> LimitlessDeckCardsResponse: ...
    @overload
    async def decklist(self, **params: Unpack[LimitlessDecklistStreamParams]) -> BinaryIO: ...
    @overload
    async def decklist(self, **params: Unpack[LimitlessDecklistTextResponseParams]) -> str: ...
    @overload
    async def decklist(self, **params: Unpack[LimitlessDecklistDefaultParams]) -> LimitlessDecklistResponse: ...
    @overload
    async def decklists(self, **params: Unpack[LimitlessDecklistsStreamParams]) -> BinaryIO: ...
    @overload
    async def decklists(self, **params: Unpack[LimitlessDecklistsTextResponseParams]) -> str: ...
    @overload
    async def decklists(self, **params: Unpack[LimitlessDecklistsDefaultParams]) -> LimitlessDecklistsResponse: ...
    @overload
    async def decks(self, **params: Unpack[LimitlessDecksStreamParams]) -> BinaryIO: ...
    @overload
    async def decks(self, **params: Unpack[LimitlessDecksTextResponseParams]) -> str: ...
    @overload
    async def decks(self, **params: Unpack[LimitlessDecksDefaultParams]) -> LimitlessDecksResponse: ...
    @overload
    async def filters(self, **params: Unpack[LimitlessFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[LimitlessFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[LimitlessFiltersDefaultParams]) -> LimitlessFiltersResponse: ...
    @overload
    async def games(self, **params: Unpack[LimitlessGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def games(self, **params: Unpack[LimitlessGamesTextResponseParams]) -> str: ...
    @overload
    async def games(self, **params: Unpack[LimitlessGamesDefaultParams]) -> LimitlessGamesResponse: ...
    @overload
    async def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardStreamParams]) -> BinaryIO: ...
    @overload
    async def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardTextResponseParams]) -> str: ...
    @overload
    async def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardDefaultParams]) -> LimitlessOnepieceCardResponse: ...
    @overload
    async def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsTextResponseParams]) -> str: ...
    @overload
    async def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsDefaultParams]) -> LimitlessOnepieceCardsResponse: ...
    @overload
    async def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameStreamParams]) -> BinaryIO: ...
    @overload
    async def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameTextResponseParams]) -> str: ...
    @overload
    async def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameDefaultParams]) -> LimitlessOnlineMetagameResponse: ...
    @overload
    async def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersTextResponseParams]) -> str: ...
    @overload
    async def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersDefaultParams]) -> LimitlessOnlineMetagameFiltersResponse: ...
    @overload
    async def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerStreamParams]) -> BinaryIO: ...
    @overload
    async def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerTextResponseParams]) -> str: ...
    @overload
    async def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerDefaultParams]) -> LimitlessOnlineOrganizerResponse: ...
    @overload
    async def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsStreamParams]) -> BinaryIO: ...
    @overload
    async def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsTextResponseParams]) -> str: ...
    @overload
    async def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsDefaultParams]) -> LimitlessOnlinePairingsResponse: ...
    @overload
    async def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleTextResponseParams]) -> str: ...
    @overload
    async def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleDefaultParams]) -> LimitlessOnlineScheduleResponse: ...
    @overload
    async def online_standings(self, **params: Unpack[LimitlessOnlineStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def online_standings(self, **params: Unpack[LimitlessOnlineStandingsTextResponseParams]) -> str: ...
    @overload
    async def online_standings(self, **params: Unpack[LimitlessOnlineStandingsDefaultParams]) -> LimitlessOnlineStandingsResponse: ...
    @overload
    async def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentTextResponseParams]) -> str: ...
    @overload
    async def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentDefaultParams]) -> LimitlessOnlineTournamentResponse: ...
    @overload
    async def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsTextResponseParams]) -> str: ...
    @overload
    async def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsDefaultParams]) -> LimitlessOnlineTournamentsResponse: ...
    @overload
    async def player(self, **params: Unpack[LimitlessPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[LimitlessPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[LimitlessPlayerDefaultParams]) -> LimitlessPlayerResponse: ...
    @overload
    async def players(self, **params: Unpack[LimitlessPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def players(self, **params: Unpack[LimitlessPlayersTextResponseParams]) -> str: ...
    @overload
    async def players(self, **params: Unpack[LimitlessPlayersDefaultParams]) -> LimitlessPlayersResponse: ...
    @overload
    async def pocket_card(self, **params: Unpack[LimitlessPocketCardStreamParams]) -> BinaryIO: ...
    @overload
    async def pocket_card(self, **params: Unpack[LimitlessPocketCardTextResponseParams]) -> str: ...
    @overload
    async def pocket_card(self, **params: Unpack[LimitlessPocketCardDefaultParams]) -> LimitlessPocketCardResponse: ...
    @overload
    async def pocket_cards(self, **params: Unpack[LimitlessPocketCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def pocket_cards(self, **params: Unpack[LimitlessPocketCardsTextResponseParams]) -> str: ...
    @overload
    async def pocket_cards(self, **params: Unpack[LimitlessPocketCardsDefaultParams]) -> LimitlessPocketCardsResponse: ...
    @overload
    async def tournament(self, **params: Unpack[LimitlessTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament(self, **params: Unpack[LimitlessTournamentTextResponseParams]) -> str: ...
    @overload
    async def tournament(self, **params: Unpack[LimitlessTournamentDefaultParams]) -> LimitlessTournamentResponse: ...
    @overload
    async def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsTextResponseParams]) -> str: ...
    @overload
    async def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsDefaultParams]) -> LimitlessTournamentCardsResponse: ...
    @overload
    async def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsTextResponseParams]) -> str: ...
    @overload
    async def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsDefaultParams]) -> LimitlessTournamentStatisticsResponse: ...
    @overload
    async def tournaments(self, **params: Unpack[LimitlessTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments(self, **params: Unpack[LimitlessTournamentsTextResponseParams]) -> str: ...
    @overload
    async def tournaments(self, **params: Unpack[LimitlessTournamentsDefaultParams]) -> LimitlessTournamentsResponse: ...
    @overload
    async def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanTextResponseParams]) -> str: ...
    @overload
    async def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanDefaultParams]) -> LimitlessTournamentsJapanResponse: ...
    @overload
    async def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingTextResponseParams]) -> str: ...
    @overload
    async def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingDefaultParams]) -> LimitlessTournamentsUpcomingResponse: ...

class _AsyncLimitlessGroup:
    @overload
    async def card(self, **params: Unpack[LimitlessCardStreamParams]) -> BinaryIO: ...
    @overload
    async def card(self, **params: Unpack[LimitlessCardTextResponseParams]) -> str: ...
    @overload
    async def card(self, **params: Unpack[LimitlessCardDefaultParams]) -> LimitlessCardResponse: ...
    @overload
    async def card_page(self, **params: Unpack[LimitlessCardPageStreamParams]) -> BinaryIO: ...
    @overload
    async def card_page(self, **params: Unpack[LimitlessCardPageTextResponseParams]) -> str: ...
    @overload
    async def card_page(self, **params: Unpack[LimitlessCardPageDefaultParams]) -> LimitlessCardPageResponse: ...
    @overload
    async def cards(self, **params: Unpack[LimitlessCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def cards(self, **params: Unpack[LimitlessCardsTextResponseParams]) -> str: ...
    @overload
    async def cards(self, **params: Unpack[LimitlessCardsDefaultParams]) -> LimitlessCardsResponse: ...
    @overload
    async def deck(self, **params: Unpack[LimitlessDeckStreamParams]) -> BinaryIO: ...
    @overload
    async def deck(self, **params: Unpack[LimitlessDeckTextResponseParams]) -> str: ...
    @overload
    async def deck(self, **params: Unpack[LimitlessDeckDefaultParams]) -> LimitlessDeckResponse: ...
    @overload
    async def deck_cards(self, **params: Unpack[LimitlessDeckCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def deck_cards(self, **params: Unpack[LimitlessDeckCardsTextResponseParams]) -> str: ...
    @overload
    async def deck_cards(self, **params: Unpack[LimitlessDeckCardsDefaultParams]) -> LimitlessDeckCardsResponse: ...
    @overload
    async def decklist(self, **params: Unpack[LimitlessDecklistStreamParams]) -> BinaryIO: ...
    @overload
    async def decklist(self, **params: Unpack[LimitlessDecklistTextResponseParams]) -> str: ...
    @overload
    async def decklist(self, **params: Unpack[LimitlessDecklistDefaultParams]) -> LimitlessDecklistResponse: ...
    @overload
    async def decklists(self, **params: Unpack[LimitlessDecklistsStreamParams]) -> BinaryIO: ...
    @overload
    async def decklists(self, **params: Unpack[LimitlessDecklistsTextResponseParams]) -> str: ...
    @overload
    async def decklists(self, **params: Unpack[LimitlessDecklistsDefaultParams]) -> LimitlessDecklistsResponse: ...
    @overload
    async def decks(self, **params: Unpack[LimitlessDecksStreamParams]) -> BinaryIO: ...
    @overload
    async def decks(self, **params: Unpack[LimitlessDecksTextResponseParams]) -> str: ...
    @overload
    async def decks(self, **params: Unpack[LimitlessDecksDefaultParams]) -> LimitlessDecksResponse: ...
    @overload
    async def filters(self, **params: Unpack[LimitlessFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[LimitlessFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[LimitlessFiltersDefaultParams]) -> LimitlessFiltersResponse: ...
    @overload
    async def games(self, **params: Unpack[LimitlessGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def games(self, **params: Unpack[LimitlessGamesTextResponseParams]) -> str: ...
    @overload
    async def games(self, **params: Unpack[LimitlessGamesDefaultParams]) -> LimitlessGamesResponse: ...
    @overload
    async def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardStreamParams]) -> BinaryIO: ...
    @overload
    async def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardTextResponseParams]) -> str: ...
    @overload
    async def onepiece_card(self, **params: Unpack[LimitlessOnepieceCardDefaultParams]) -> LimitlessOnepieceCardResponse: ...
    @overload
    async def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsTextResponseParams]) -> str: ...
    @overload
    async def onepiece_cards(self, **params: Unpack[LimitlessOnepieceCardsDefaultParams]) -> LimitlessOnepieceCardsResponse: ...
    @overload
    async def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameStreamParams]) -> BinaryIO: ...
    @overload
    async def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameTextResponseParams]) -> str: ...
    @overload
    async def online_metagame(self, **params: Unpack[LimitlessOnlineMetagameDefaultParams]) -> LimitlessOnlineMetagameResponse: ...
    @overload
    async def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersTextResponseParams]) -> str: ...
    @overload
    async def online_metagame_filters(self, **params: Unpack[LimitlessOnlineMetagameFiltersDefaultParams]) -> LimitlessOnlineMetagameFiltersResponse: ...
    @overload
    async def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerStreamParams]) -> BinaryIO: ...
    @overload
    async def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerTextResponseParams]) -> str: ...
    @overload
    async def online_organizer(self, **params: Unpack[LimitlessOnlineOrganizerDefaultParams]) -> LimitlessOnlineOrganizerResponse: ...
    @overload
    async def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsStreamParams]) -> BinaryIO: ...
    @overload
    async def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsTextResponseParams]) -> str: ...
    @overload
    async def online_pairings(self, **params: Unpack[LimitlessOnlinePairingsDefaultParams]) -> LimitlessOnlinePairingsResponse: ...
    @overload
    async def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleTextResponseParams]) -> str: ...
    @overload
    async def online_schedule(self, **params: Unpack[LimitlessOnlineScheduleDefaultParams]) -> LimitlessOnlineScheduleResponse: ...
    @overload
    async def online_standings(self, **params: Unpack[LimitlessOnlineStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def online_standings(self, **params: Unpack[LimitlessOnlineStandingsTextResponseParams]) -> str: ...
    @overload
    async def online_standings(self, **params: Unpack[LimitlessOnlineStandingsDefaultParams]) -> LimitlessOnlineStandingsResponse: ...
    @overload
    async def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentTextResponseParams]) -> str: ...
    @overload
    async def online_tournament(self, **params: Unpack[LimitlessOnlineTournamentDefaultParams]) -> LimitlessOnlineTournamentResponse: ...
    @overload
    async def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsTextResponseParams]) -> str: ...
    @overload
    async def online_tournaments(self, **params: Unpack[LimitlessOnlineTournamentsDefaultParams]) -> LimitlessOnlineTournamentsResponse: ...
    @overload
    async def player(self, **params: Unpack[LimitlessPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[LimitlessPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[LimitlessPlayerDefaultParams]) -> LimitlessPlayerResponse: ...
    @overload
    async def players(self, **params: Unpack[LimitlessPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def players(self, **params: Unpack[LimitlessPlayersTextResponseParams]) -> str: ...
    @overload
    async def players(self, **params: Unpack[LimitlessPlayersDefaultParams]) -> LimitlessPlayersResponse: ...
    @overload
    async def pocket_card(self, **params: Unpack[LimitlessPocketCardStreamParams]) -> BinaryIO: ...
    @overload
    async def pocket_card(self, **params: Unpack[LimitlessPocketCardTextResponseParams]) -> str: ...
    @overload
    async def pocket_card(self, **params: Unpack[LimitlessPocketCardDefaultParams]) -> LimitlessPocketCardResponse: ...
    @overload
    async def pocket_cards(self, **params: Unpack[LimitlessPocketCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def pocket_cards(self, **params: Unpack[LimitlessPocketCardsTextResponseParams]) -> str: ...
    @overload
    async def pocket_cards(self, **params: Unpack[LimitlessPocketCardsDefaultParams]) -> LimitlessPocketCardsResponse: ...
    @overload
    async def tournament(self, **params: Unpack[LimitlessTournamentStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament(self, **params: Unpack[LimitlessTournamentTextResponseParams]) -> str: ...
    @overload
    async def tournament(self, **params: Unpack[LimitlessTournamentDefaultParams]) -> LimitlessTournamentResponse: ...
    @overload
    async def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsTextResponseParams]) -> str: ...
    @overload
    async def tournament_cards(self, **params: Unpack[LimitlessTournamentCardsDefaultParams]) -> LimitlessTournamentCardsResponse: ...
    @overload
    async def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsTextResponseParams]) -> str: ...
    @overload
    async def tournament_statistics(self, **params: Unpack[LimitlessTournamentStatisticsDefaultParams]) -> LimitlessTournamentStatisticsResponse: ...
    @overload
    async def tournaments(self, **params: Unpack[LimitlessTournamentsStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments(self, **params: Unpack[LimitlessTournamentsTextResponseParams]) -> str: ...
    @overload
    async def tournaments(self, **params: Unpack[LimitlessTournamentsDefaultParams]) -> LimitlessTournamentsResponse: ...
    @overload
    async def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanTextResponseParams]) -> str: ...
    @overload
    async def tournaments_japan(self, **params: Unpack[LimitlessTournamentsJapanDefaultParams]) -> LimitlessTournamentsJapanResponse: ...
    @overload
    async def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingStreamParams]) -> BinaryIO: ...
    @overload
    async def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingTextResponseParams]) -> str: ...
    @overload
    async def tournaments_upcoming(self, **params: Unpack[LimitlessTournamentsUpcomingDefaultParams]) -> LimitlessTournamentsUpcomingResponse: ...

LimitlessCardDefaultParams = TypedDict('LimitlessCardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set': Required[str],
    'number': Required[str],
    'lang': NotRequired[Literal['en', 'de', 'fr', 'it', 'es', 'la', 'pt', 'jp', 'jp-en']],
}, total=False)

LimitlessCardTextResponseParams = TypedDict('LimitlessCardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set': Required[str],
    'number': Required[str],
    'lang': NotRequired[Literal['en', 'de', 'fr', 'it', 'es', 'la', 'pt', 'jp', 'jp-en']],
}, total=False)

LimitlessCardStreamParams = TypedDict('LimitlessCardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set': Required[str],
    'number': Required[str],
    'lang': NotRequired[Literal['en', 'de', 'fr', 'it', 'es', 'la', 'pt', 'jp', 'jp-en']],
}, total=False)

LimitlessCardPageDefaultParams = TypedDict('LimitlessCardPageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set': Required[str],
    'number': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'all_formats': NotRequired[bool],
}, total=False)

LimitlessCardPageTextResponseParams = TypedDict('LimitlessCardPageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set': Required[str],
    'number': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'all_formats': NotRequired[bool],
}, total=False)

LimitlessCardPageStreamParams = TypedDict('LimitlessCardPageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set': Required[str],
    'number': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'all_formats': NotRequired[bool],
}, total=False)

LimitlessCardsDefaultParams = TypedDict('LimitlessCardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'lang': NotRequired[Literal['en', 'de', 'fr', 'it', 'es', 'la', 'pt', 'jp', 'jp-en', 'all']],
    'unique': NotRequired[Literal['prints', 'cards', 'text']],
    'sort': NotRequired[Literal['set', 'name', 'type', 'usd', 'eur', 'pokedex', 'rarity']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessCardsTextResponseParams = TypedDict('LimitlessCardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'lang': NotRequired[Literal['en', 'de', 'fr', 'it', 'es', 'la', 'pt', 'jp', 'jp-en', 'all']],
    'unique': NotRequired[Literal['prints', 'cards', 'text']],
    'sort': NotRequired[Literal['set', 'name', 'type', 'usd', 'eur', 'pokedex', 'rarity']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessCardsStreamParams = TypedDict('LimitlessCardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'lang': NotRequired[Literal['en', 'de', 'fr', 'it', 'es', 'la', 'pt', 'jp', 'jp-en', 'all']],
    'unique': NotRequired[Literal['prints', 'cards', 'text']],
    'sort': NotRequired[Literal['set', 'name', 'type', 'usd', 'eur', 'pokedex', 'rarity']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessDeckDefaultParams = TypedDict('LimitlessDeckDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'variant': NotRequired[str],
    'format': NotRequired[str],
}, total=False)

LimitlessDeckTextResponseParams = TypedDict('LimitlessDeckTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'variant': NotRequired[str],
    'format': NotRequired[str],
}, total=False)

LimitlessDeckStreamParams = TypedDict('LimitlessDeckStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'variant': NotRequired[str],
    'format': NotRequired[str],
}, total=False)

LimitlessDeckCardsDefaultParams = TypedDict('LimitlessDeckCardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'variant': NotRequired[str],
    'format': NotRequired[str],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessDeckCardsTextResponseParams = TypedDict('LimitlessDeckCardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'variant': NotRequired[str],
    'format': NotRequired[str],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessDeckCardsStreamParams = TypedDict('LimitlessDeckCardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'variant': NotRequired[str],
    'format': NotRequired[str],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessDecklistDefaultParams = TypedDict('LimitlessDecklistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessDecklistTextResponseParams = TypedDict('LimitlessDecklistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessDecklistStreamParams = TypedDict('LimitlessDecklistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessDecklistsDefaultParams = TypedDict('LimitlessDecklistsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort': NotRequired[Literal['last', 'rank']],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessDecklistsTextResponseParams = TypedDict('LimitlessDecklistsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort': NotRequired[Literal['last', 'rank']],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessDecklistsStreamParams = TypedDict('LimitlessDecklistsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort': NotRequired[Literal['last', 'rank']],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessDecksDefaultParams = TypedDict('LimitlessDecksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'rank': NotRequired[Literal['points', 'money', 'day2s', 'cuts', 'wins']],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'variants': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessDecksTextResponseParams = TypedDict('LimitlessDecksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'rank': NotRequired[Literal['points', 'money', 'day2s', 'cuts', 'wins']],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'variants': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessDecksStreamParams = TypedDict('LimitlessDecksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'rank': NotRequired[Literal['points', 'money', 'day2s', 'cuts', 'wins']],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'variants': NotRequired[bool],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessFiltersDefaultParams = TypedDict('LimitlessFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LimitlessFiltersTextResponseParams = TypedDict('LimitlessFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LimitlessFiltersStreamParams = TypedDict('LimitlessFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LimitlessGamesDefaultParams = TypedDict('LimitlessGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

LimitlessGamesTextResponseParams = TypedDict('LimitlessGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

LimitlessGamesStreamParams = TypedDict('LimitlessGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

LimitlessOnepieceCardDefaultParams = TypedDict('LimitlessOnepieceCardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'variant': NotRequired[int],
    'lang': NotRequired[Literal['en', 'jp']],
}, total=False)

LimitlessOnepieceCardTextResponseParams = TypedDict('LimitlessOnepieceCardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'variant': NotRequired[int],
    'lang': NotRequired[Literal['en', 'jp']],
}, total=False)

LimitlessOnepieceCardStreamParams = TypedDict('LimitlessOnepieceCardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'variant': NotRequired[int],
    'lang': NotRequired[Literal['en', 'jp']],
}, total=False)

LimitlessOnepieceCardsDefaultParams = TypedDict('LimitlessOnepieceCardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'lang': NotRequired[Literal['en', 'jp', 'all']],
    'unique': NotRequired[Literal['prints', 'cards', 'text']],
    'sort': NotRequired[Literal['set', 'id', 'name', 'category', 'color', 'cost', 'power', 'rarity', 'usd', 'eur']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessOnepieceCardsTextResponseParams = TypedDict('LimitlessOnepieceCardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'lang': NotRequired[Literal['en', 'jp', 'all']],
    'unique': NotRequired[Literal['prints', 'cards', 'text']],
    'sort': NotRequired[Literal['set', 'id', 'name', 'category', 'color', 'cost', 'power', 'rarity', 'usd', 'eur']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessOnepieceCardsStreamParams = TypedDict('LimitlessOnepieceCardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'lang': NotRequired[Literal['en', 'jp', 'all']],
    'unique': NotRequired[Literal['prints', 'cards', 'text']],
    'sort': NotRequired[Literal['set', 'id', 'name', 'category', 'color', 'cost', 'power', 'rarity', 'usd', 'eur']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessOnlineMetagameDefaultParams = TypedDict('LimitlessOnlineMetagameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': NotRequired[Literal['PTCG', 'OP', 'DCG', 'POCKET']],
    'format': NotRequired[str],
    'set': NotRequired[str],
    'rotation': NotRequired[str],
    'combine': NotRequired[bool],
}, total=False)

LimitlessOnlineMetagameTextResponseParams = TypedDict('LimitlessOnlineMetagameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': NotRequired[Literal['PTCG', 'OP', 'DCG', 'POCKET']],
    'format': NotRequired[str],
    'set': NotRequired[str],
    'rotation': NotRequired[str],
    'combine': NotRequired[bool],
}, total=False)

LimitlessOnlineMetagameStreamParams = TypedDict('LimitlessOnlineMetagameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': NotRequired[Literal['PTCG', 'OP', 'DCG', 'POCKET']],
    'format': NotRequired[str],
    'set': NotRequired[str],
    'rotation': NotRequired[str],
    'combine': NotRequired[bool],
}, total=False)

LimitlessOnlineMetagameFiltersDefaultParams = TypedDict('LimitlessOnlineMetagameFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': NotRequired[Literal['PTCG', 'OP', 'DCG', 'POCKET']],
    'format': NotRequired[str],
}, total=False)

LimitlessOnlineMetagameFiltersTextResponseParams = TypedDict('LimitlessOnlineMetagameFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': NotRequired[Literal['PTCG', 'OP', 'DCG', 'POCKET']],
    'format': NotRequired[str],
}, total=False)

LimitlessOnlineMetagameFiltersStreamParams = TypedDict('LimitlessOnlineMetagameFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': NotRequired[Literal['PTCG', 'OP', 'DCG', 'POCKET']],
    'format': NotRequired[str],
}, total=False)

LimitlessOnlineOrganizerDefaultParams = TypedDict('LimitlessOnlineOrganizerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

LimitlessOnlineOrganizerTextResponseParams = TypedDict('LimitlessOnlineOrganizerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

LimitlessOnlineOrganizerStreamParams = TypedDict('LimitlessOnlineOrganizerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

LimitlessOnlinePairingsDefaultParams = TypedDict('LimitlessOnlinePairingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LimitlessOnlinePairingsTextResponseParams = TypedDict('LimitlessOnlinePairingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LimitlessOnlinePairingsStreamParams = TypedDict('LimitlessOnlinePairingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LimitlessOnlineScheduleDefaultParams = TypedDict('LimitlessOnlineScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'status': NotRequired[Literal['upcoming', 'ongoing', 'completed']],
    'game': NotRequired[list[Literal['PTCG', 'VGC', 'OP', 'DCG', 'FW', 'DBS', 'BSS', 'GUNDAM', 'LORCANA', 'SWU', 'RB', 'POCKET', 'PGO', 'other']]],
    'format': NotRequired[str],
    'platform': NotRequired[list[Literal['PTCGL', 'PTCGO', 'SIM', 'CAM', 'SWITCH', 'PB', 'TTS']]],
    'type': NotRequired[list[Literal['online', 'irl', '3v3', 'featured', 'special', 'multideck']]],
    'time': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessOnlineScheduleTextResponseParams = TypedDict('LimitlessOnlineScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'status': NotRequired[Literal['upcoming', 'ongoing', 'completed']],
    'game': NotRequired[list[Literal['PTCG', 'VGC', 'OP', 'DCG', 'FW', 'DBS', 'BSS', 'GUNDAM', 'LORCANA', 'SWU', 'RB', 'POCKET', 'PGO', 'other']]],
    'format': NotRequired[str],
    'platform': NotRequired[list[Literal['PTCGL', 'PTCGO', 'SIM', 'CAM', 'SWITCH', 'PB', 'TTS']]],
    'type': NotRequired[list[Literal['online', 'irl', '3v3', 'featured', 'special', 'multideck']]],
    'time': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessOnlineScheduleStreamParams = TypedDict('LimitlessOnlineScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'status': NotRequired[Literal['upcoming', 'ongoing', 'completed']],
    'game': NotRequired[list[Literal['PTCG', 'VGC', 'OP', 'DCG', 'FW', 'DBS', 'BSS', 'GUNDAM', 'LORCANA', 'SWU', 'RB', 'POCKET', 'PGO', 'other']]],
    'format': NotRequired[str],
    'platform': NotRequired[list[Literal['PTCGL', 'PTCGO', 'SIM', 'CAM', 'SWITCH', 'PB', 'TTS']]],
    'type': NotRequired[list[Literal['online', 'irl', '3v3', 'featured', 'special', 'multideck']]],
    'time': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessOnlineStandingsDefaultParams = TypedDict('LimitlessOnlineStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LimitlessOnlineStandingsTextResponseParams = TypedDict('LimitlessOnlineStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LimitlessOnlineStandingsStreamParams = TypedDict('LimitlessOnlineStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LimitlessOnlineTournamentDefaultParams = TypedDict('LimitlessOnlineTournamentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

LimitlessOnlineTournamentTextResponseParams = TypedDict('LimitlessOnlineTournamentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

LimitlessOnlineTournamentStreamParams = TypedDict('LimitlessOnlineTournamentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

LimitlessOnlineTournamentsDefaultParams = TypedDict('LimitlessOnlineTournamentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': NotRequired[Literal['PTCG', 'VGC', 'OP', 'DCG', 'FW', 'DBS', 'BSS', 'GUNDAM', 'LORCANA', 'SWU', 'RB', 'POCKET', 'PGO', 'other']],
    'format': NotRequired[str],
    'organizer_id': NotRequired[int],
    'limit': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

LimitlessOnlineTournamentsTextResponseParams = TypedDict('LimitlessOnlineTournamentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': NotRequired[Literal['PTCG', 'VGC', 'OP', 'DCG', 'FW', 'DBS', 'BSS', 'GUNDAM', 'LORCANA', 'SWU', 'RB', 'POCKET', 'PGO', 'other']],
    'format': NotRequired[str],
    'organizer_id': NotRequired[int],
    'limit': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

LimitlessOnlineTournamentsStreamParams = TypedDict('LimitlessOnlineTournamentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': NotRequired[Literal['PTCG', 'VGC', 'OP', 'DCG', 'FW', 'DBS', 'BSS', 'GUNDAM', 'LORCANA', 'SWU', 'RB', 'POCKET', 'PGO', 'other']],
    'format': NotRequired[str],
    'organizer_id': NotRequired[int],
    'limit': NotRequired[int],
    'page': NotRequired[int],
}, total=False)

LimitlessPlayerDefaultParams = TypedDict('LimitlessPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'all_results': NotRequired[bool],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
}, total=False)

LimitlessPlayerTextResponseParams = TypedDict('LimitlessPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'all_results': NotRequired[bool],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
}, total=False)

LimitlessPlayerStreamParams = TypedDict('LimitlessPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'all_results': NotRequired[bool],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
}, total=False)

LimitlessPlayersDefaultParams = TypedDict('LimitlessPlayersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'rank': NotRequired[Literal['points', 'money', 'day2s', 'cuts', 'wins', 'awards']],
    'zone': NotRequired[str],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessPlayersTextResponseParams = TypedDict('LimitlessPlayersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'rank': NotRequired[Literal['points', 'money', 'day2s', 'cuts', 'wins', 'awards']],
    'zone': NotRequired[str],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessPlayersStreamParams = TypedDict('LimitlessPlayersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'rank': NotRequired[Literal['points', 'money', 'day2s', 'cuts', 'wins', 'awards']],
    'zone': NotRequired[str],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'division': NotRequired[list[Literal['ma', 'sr', 'jr']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessPocketCardDefaultParams = TypedDict('LimitlessPocketCardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set': Required[str],
    'number': Required[str],
}, total=False)

LimitlessPocketCardTextResponseParams = TypedDict('LimitlessPocketCardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set': Required[str],
    'number': Required[str],
}, total=False)

LimitlessPocketCardStreamParams = TypedDict('LimitlessPocketCardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set': Required[str],
    'number': Required[str],
}, total=False)

LimitlessPocketCardsDefaultParams = TypedDict('LimitlessPocketCardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'unique': NotRequired[Literal['prints', 'cards']],
    'sort': NotRequired[Literal['set', 'name', 'type', 'rarity', 'pokedex']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessPocketCardsTextResponseParams = TypedDict('LimitlessPocketCardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'unique': NotRequired[Literal['prints', 'cards']],
    'sort': NotRequired[Literal['set', 'name', 'type', 'rarity', 'pokedex']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessPocketCardsStreamParams = TypedDict('LimitlessPocketCardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'unique': NotRequired[Literal['prints', 'cards']],
    'sort': NotRequired[Literal['set', 'name', 'type', 'rarity', 'pokedex']],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentDefaultParams = TypedDict('LimitlessTournamentDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
}, total=False)

LimitlessTournamentTextResponseParams = TypedDict('LimitlessTournamentTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
}, total=False)

LimitlessTournamentStreamParams = TypedDict('LimitlessTournamentStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'source': NotRequired[Literal['global', 'japan']],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
}, total=False)

LimitlessTournamentCardsDefaultParams = TypedDict('LimitlessTournamentCardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
    'deck': NotRequired[str],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessTournamentCardsTextResponseParams = TypedDict('LimitlessTournamentCardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
    'deck': NotRequired[str],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessTournamentCardsStreamParams = TypedDict('LimitlessTournamentCardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
    'deck': NotRequired[str],
    'lang': NotRequired[Literal['en', 'jp', 'de', 'fr', 'it', 'es', 'la', 'pt']],
    'mode': NotRequired[Literal['regular', 'bling', 'cheapest', 'chaos']],
}, total=False)

LimitlessTournamentStatisticsDefaultParams = TypedDict('LimitlessTournamentStatisticsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
}, total=False)

LimitlessTournamentStatisticsTextResponseParams = TypedDict('LimitlessTournamentStatisticsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
}, total=False)

LimitlessTournamentStatisticsStreamParams = TypedDict('LimitlessTournamentStatisticsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'division': NotRequired[Literal['masters', 'seniors', 'juniors']],
}, total=False)

LimitlessTournamentsDefaultParams = TypedDict('LimitlessTournamentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentsTextResponseParams = TypedDict('LimitlessTournamentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentsStreamParams = TypedDict('LimitlessTournamentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentsJapanDefaultParams = TypedDict('LimitlessTournamentsJapanDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentsJapanTextResponseParams = TypedDict('LimitlessTournamentsJapanTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentsJapanStreamParams = TypedDict('LimitlessTournamentsJapanStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'per_page': NotRequired[Literal[25, 50, 100]],
}, total=False)

LimitlessTournamentsUpcomingDefaultParams = TypedDict('LimitlessTournamentsUpcomingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
}, total=False)

LimitlessTournamentsUpcomingTextResponseParams = TypedDict('LimitlessTournamentsUpcomingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
}, total=False)

LimitlessTournamentsUpcomingStreamParams = TypedDict('LimitlessTournamentsUpcomingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'time': NotRequired[str],
    'type': NotRequired[list[Literal['regional', 'international', 'worlds', 'special', 'national', 'cl', 'rl', 'pbl', 'mbl', 'online', 'players_cup', 'invitational']]],
    'format': NotRequired[str],
    'region': NotRequired[list[Literal['eu', 'na', 'la', 'oc', 'asia', 'other']]],
}, total=False)

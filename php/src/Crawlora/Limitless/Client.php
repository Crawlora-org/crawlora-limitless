<?php

declare(strict_types=1);

namespace Crawlora\Limitless;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'limitless';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 30;
    public const OPERATION_IDS = ["limitless-card", "limitless-card-page", "limitless-cards", "limitless-deck", "limitless-deck-cards", "limitless-decklist", "limitless-decklists", "limitless-decks", "limitless-filters", "limitless-games", "limitless-onepiece-card", "limitless-onepiece-cards", "limitless-online-metagame", "limitless-online-metagame-filters", "limitless-online-organizer", "limitless-online-pairings", "limitless-online-schedule", "limitless-online-standings", "limitless-online-tournament", "limitless-online-tournaments", "limitless-player", "limitless-players", "limitless-pocket-card", "limitless-pocket-cards", "limitless-tournament", "limitless-tournament-cards", "limitless-tournament-statistics", "limitless-tournaments", "limitless-tournaments-japan", "limitless-tournaments-upcoming"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"limitless-card": {"bodyParam": null, "bodyRequired": false, "id": "limitless-card", "method": "GET", "params": [{"description": "Set code", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "TEF"}, {"description": "Card number in the set", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "97"}, {"description": "Card language; defaults to en", "enum": ["en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en"], "in": "query", "name": "lang", "type": "string"}], "path": "/limitless/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "number", "required": true, "type": "string"}, {"enum": ["en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en"], "in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-card-page": {"bodyParam": null, "bodyRequired": false, "id": "limitless-card-page", "method": "GET", "params": [{"description": "Set code", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "TEF"}, {"description": "Card number within the set", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "97"}, {"description": "global (default) or japan for a City League print", "enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"description": "Also read the card's full format list (global cards only)", "in": "query", "name": "all_formats", "type": "boolean"}], "path": "/limitless/card/page", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "number", "required": true, "type": "string"}, {"enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"in": "query", "name": "all_formats", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "limitless-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-cards", "method": "GET", "params": [{"description": "Card name or search syntax (max 200 characters)", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "pikachu"}, {"description": "Card language; defaults to en", "enum": ["en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en", "all"], "in": "query", "name": "lang", "type": "string"}, {"description": "prints = every print, cards = one print per card, text = one per unique text; defaults to prints", "enum": ["prints", "cards", "text"], "in": "query", "name": "unique", "type": "string"}, {"description": "Sort order; defaults to set", "enum": ["set", "name", "type", "usd", "eur", "pokedex", "rarity"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page; defaults to 50", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en", "all"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["prints", "cards", "text"], "in": "query", "name": "unique", "type": "string"}, {"enum": ["set", "name", "type", "usd", "eur", "pokedex", "rarity"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-deck": {"bodyParam": null, "bodyRequired": false, "id": "limitless-deck", "method": "GET", "params": [{"description": "Archetype ID from /limitless/decks", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "284"}, {"description": "Variant ID from the variants list; 0 is the archetype without a variant", "in": "query", "name": "variant", "type": "string", "x-example": "3"}, {"description": "Format or rotation code for the core cards and results", "in": "query", "name": "format", "type": "string", "x-example": "expanded"}], "path": "/limitless/deck", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "variant", "type": "string"}, {"in": "query", "name": "format", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-deck-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-deck-cards", "method": "GET", "params": [{"description": "Archetype ID from /limitless/decks", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "284"}, {"description": "Variant ID from the variants list of /limitless/deck", "in": "query", "name": "variant", "type": "string", "x-example": "3"}, {"description": "Format: standard, expanded, standard-jp, expanded-jp or a rotation code such as TEF-30C from the formats list of a previous response", "in": "query", "name": "format", "type": "string", "x-example": "TEF-30C"}, {"description": "Card language; defaults to en", "enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"description": "Print version; defaults to regular", "enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "path": "/limitless/deck/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "variant", "type": "string"}, {"in": "query", "name": "format", "type": "string"}, {"enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-decklist": {"bodyParam": null, "bodyRequired": false, "id": "limitless-decklist", "method": "GET", "params": [{"description": "Decklist ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "29493"}, {"description": "Results database; defaults to global", "enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"description": "Card language; defaults to en", "enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"description": "Print shown for each card; defaults to regular", "enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "path": "/limitless/decklist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-decklists": {"bodyParam": null, "bodyRequired": false, "id": "limitless-decklists", "method": "GET", "params": [{"description": "Order; defaults to last", "enum": ["last", "rank"], "in": "query", "name": "sort", "type": "string"}, {"description": "Comma-separated time windows or season codes", "in": "query", "name": "time", "type": "string", "x-example": "12months"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats or rotation codes", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated divisions", "in": "query", "items": {"enum": ["ma", "sr", "jr"], "type": "string"}, "name": "division", "type": "array"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/decklists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["last", "rank"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"collectionFormat": "csv", "enum": ["ma", "sr", "jr"], "in": "query", "name": "division", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-decks": {"bodyParam": null, "bodyRequired": false, "id": "limitless-decks", "method": "GET", "params": [{"description": "Archetype name search", "in": "query", "name": "q", "type": "string", "x-example": "dragapult"}, {"description": "Ranking metric; defaults to points", "enum": ["points", "money", "day2s", "cuts", "wins"], "in": "query", "name": "rank", "type": "string"}, {"description": "Comma-separated time windows or season codes", "in": "query", "name": "time", "type": "string", "x-example": "12months"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats or rotation codes", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated divisions", "in": "query", "items": {"enum": ["ma", "sr", "jr"], "type": "string"}, "name": "division", "type": "array"}, {"description": "Split archetypes into variants", "in": "query", "name": "variants", "type": "boolean"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/decks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["points", "money", "day2s", "cuts", "wins"], "in": "query", "name": "rank", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"collectionFormat": "csv", "enum": ["ma", "sr", "jr"], "in": "query", "name": "division", "type": "array"}, {"in": "query", "name": "variants", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-filters": {"bodyParam": null, "bodyRequired": false, "id": "limitless-filters", "method": "GET", "params": [], "path": "/limitless/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "limitless-games": {"bodyParam": null, "bodyRequired": false, "id": "limitless-games", "method": "GET", "params": [], "path": "/limitless/games", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "limitless-onepiece-card": {"bodyParam": null, "bodyRequired": false, "id": "limitless-onepiece-card", "method": "GET", "params": [{"description": "Card ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "OP01-001"}, {"description": "Print variant; 0 (default) is the base print", "in": "query", "name": "variant", "type": "integer", "x-example": 0}, {"description": "Text language; defaults to en", "enum": ["en", "jp"], "in": "query", "name": "lang", "type": "string"}], "path": "/limitless/onepiece/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "variant", "type": "integer"}, {"enum": ["en", "jp"], "in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-onepiece-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-onepiece-cards", "method": "GET", "params": [{"description": "Card name or Limitless search syntax (max 200 characters)", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "luffy"}, {"description": "Card language; defaults to en", "enum": ["en", "jp", "all"], "in": "query", "name": "lang", "type": "string"}, {"description": "prints (default), cards (one print per card) or text (one print per language)", "enum": ["prints", "cards", "text"], "in": "query", "name": "unique", "type": "string"}, {"description": "Sort order; defaults to set", "enum": ["set", "id", "name", "category", "color", "cost", "power", "rarity", "usd", "eur"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page; defaults to 50", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/onepiece/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["en", "jp", "all"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["prints", "cards", "text"], "in": "query", "name": "unique", "type": "string"}, {"enum": ["set", "id", "name", "category", "color", "cost", "power", "rarity", "usd", "eur"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-online-metagame": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-metagame", "method": "GET", "params": [{"description": "Game; defaults to PTCG", "enum": ["PTCG", "OP", "DCG", "POCKET"], "in": "query", "name": "game", "type": "string"}, {"description": "Format value for the game from /limitless/online/metagame/filters (PTCG standard, expanded, block, Worlds, WOTC and other formats; OP standard or extra; DCG standard or uc; POCKET standard or noex)", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"description": "Set window code from /limitless/online/metagame/filters, for formats that have set windows", "in": "query", "name": "set", "type": "string", "x-example": "DLR"}, {"description": "Rotation year of the set; required with set for the PTCG standard format, rejected elsewhere", "in": "query", "name": "rotation", "type": "string", "x-example": "2026"}, {"description": "Combine related deck variants into one archetype (PTCG, DCG and POCKET only)", "in": "query", "name": "combine", "type": "boolean"}], "path": "/limitless/online/metagame", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["PTCG", "OP", "DCG", "POCKET"], "in": "query", "name": "game", "type": "string"}, {"in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"in": "query", "name": "rotation", "type": "string"}, {"in": "query", "name": "combine", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "limitless-online-metagame-filters": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-metagame-filters", "method": "GET", "params": [{"description": "Game; defaults to PTCG", "enum": ["PTCG", "OP", "DCG", "POCKET"], "in": "query", "name": "game", "type": "string"}, {"description": "Format whose set windows to list; defaults to the game's default format", "in": "query", "name": "format", "type": "string", "x-example": "standard"}], "path": "/limitless/online/metagame/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["PTCG", "OP", "DCG", "POCKET"], "in": "query", "name": "game", "type": "string"}, {"in": "query", "name": "format", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-online-organizer": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-organizer", "method": "GET", "params": [{"description": "Organizer ID", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 1}], "path": "/limitless/online/organizer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-online-pairings": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-pairings", "method": "GET", "params": [{"description": "24-character tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "6afa7002ee43ef7891475ea2"}], "path": "/limitless/online/pairings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-online-schedule": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-schedule", "method": "GET", "params": [{"description": "Which list; defaults to upcoming", "enum": ["upcoming", "ongoing", "completed"], "in": "query", "name": "status", "type": "string"}, {"collectionFormat": "csv", "description": "Comma-separated game IDs from /limitless/games", "in": "query", "items": {"enum": ["PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"], "type": "string"}, "name": "game", "type": "array"}, {"description": "Comma-separated format IDs from /limitless/games", "in": "query", "name": "format", "type": "string", "x-example": "STANDARD"}, {"collectionFormat": "csv", "description": "Comma-separated platform codes", "in": "query", "items": {"enum": ["PTCGL", "PTCGO", "SIM", "CAM", "SWITCH", "PB", "TTS"], "type": "string"}, "name": "platform", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated tournament types and tags", "in": "query", "items": {"enum": ["online", "irl", "3v3", "featured", "special", "multideck"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Completed only: all or a window such as 7days, 4weeks, 3months or 90days; omitted means the past 4 weeks", "in": "query", "name": "time", "type": "string", "x-example": "7days"}, {"description": "Completed only: 1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Completed only: rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/online/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["upcoming", "ongoing", "completed"], "in": "query", "name": "status", "type": "string"}, {"collectionFormat": "csv", "enum": ["PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"], "in": "query", "name": "game", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["PTCGL", "PTCGO", "SIM", "CAM", "SWITCH", "PB", "TTS"], "in": "query", "name": "platform", "type": "array"}, {"collectionFormat": "csv", "enum": ["online", "irl", "3v3", "featured", "special", "multideck"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "time", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-online-standings": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-standings", "method": "GET", "params": [{"description": "24-character tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "6afa7002ee43ef7891475ea2"}], "path": "/limitless/online/standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-online-tournament": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-tournament", "method": "GET", "params": [{"description": "24-character tournament ID from /limitless/online/tournaments", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "6afa7002ee43ef7891475ea2"}], "path": "/limitless/online/tournament", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-online-tournaments": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-tournaments", "method": "GET", "params": [{"description": "Game ID from /limitless/games", "enum": ["PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"], "in": "query", "name": "game", "type": "string"}, {"description": "Format ID of the chosen game from /limitless/games", "in": "query", "name": "format", "type": "string", "x-example": "STANDARD"}, {"description": "Organizer ID", "in": "query", "name": "organizer_id", "type": "integer", "x-example": 1}, {"description": "Rows per page, 1-500; defaults to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 50}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/limitless/online/tournaments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"], "in": "query", "name": "game", "type": "string"}, {"in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "organizer_id", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-player": {"bodyParam": null, "bodyRequired": false, "id": "limitless-player", "method": "GET", "params": [{"description": "Player ID from /limitless/players (City League IDs such as 0028178916 with source=japan)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "5163"}, {"description": "Results database; defaults to global", "enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"description": "Return the complete tournament history instead of the latest finishes", "in": "query", "name": "all_results", "type": "boolean"}, {"description": "With all_results: comma-separated time windows or season codes", "in": "query", "name": "time", "type": "string", "x-example": "2526"}, {"collectionFormat": "csv", "description": "With all_results: comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "With all_results: comma-separated formats or rotation codes", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "With all_results: comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"collectionFormat": "csv", "description": "With all_results: comma-separated divisions", "in": "query", "items": {"enum": ["ma", "sr", "jr"], "type": "string"}, "name": "division", "type": "array"}], "path": "/limitless/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"in": "query", "name": "all_results", "type": "boolean"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"collectionFormat": "csv", "enum": ["ma", "sr", "jr"], "in": "query", "name": "division", "type": "array"}], "security": ["ApiKeyAuth"]}, "limitless-players": {"bodyParam": null, "bodyRequired": false, "id": "limitless-players", "method": "GET", "params": [{"description": "Player name search", "in": "query", "name": "q", "type": "string", "x-example": "karjala"}, {"description": "Ranking metric; defaults to points", "enum": ["points", "money", "day2s", "cuts", "wins", "awards"], "in": "query", "name": "rank", "type": "string"}, {"description": "Rating zone: all, eu, na, la, oc, asia, other or a two-letter country code from /limitless/filters", "in": "query", "name": "zone", "type": "string", "x-example": "JP"}, {"description": "Comma-separated time windows or season codes", "in": "query", "name": "time", "type": "string", "x-example": "2526"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats or rotation codes", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated divisions", "in": "query", "items": {"enum": ["ma", "sr", "jr"], "type": "string"}, "name": "division", "type": "array"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["points", "money", "day2s", "cuts", "wins", "awards"], "in": "query", "name": "rank", "type": "string"}, {"in": "query", "name": "zone", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"collectionFormat": "csv", "enum": ["ma", "sr", "jr"], "in": "query", "name": "division", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-pocket-card": {"bodyParam": null, "bodyRequired": false, "id": "limitless-pocket-card", "method": "GET", "params": [{"description": "Pocket set code from /limitless/pocket/cards", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "A1"}, {"description": "Card number in the set", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "227"}], "path": "/limitless/pocket/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "number", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-pocket-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-pocket-cards", "method": "GET", "params": [{"description": "Card name or Limitless search syntax (max 200 characters)", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "pikachu"}, {"description": "prints (default, every print) or cards (one print per card)", "enum": ["prints", "cards"], "in": "query", "name": "unique", "type": "string"}, {"description": "Sort order; defaults to set", "enum": ["set", "name", "type", "rarity", "pokedex"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page; defaults to 50", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/pocket/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["prints", "cards"], "in": "query", "name": "unique", "type": "string"}, {"enum": ["set", "name", "type", "rarity", "pokedex"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-tournament": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournament", "method": "GET", "params": [{"description": "Tournament ID from /limitless/tournaments or /limitless/tournaments/japan", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "584"}, {"description": "Results database; defaults to global", "enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"description": "Age division of a global event; defaults to masters", "enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}], "path": "/limitless/tournament", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-tournament-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournament-cards", "method": "GET", "params": [{"description": "Tournament ID from /limitless/tournaments", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "500"}, {"description": "Age division; defaults to masters", "enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}, {"description": "Archetype key from the decks list of a previous response, an archetype id with an optional variant such as 267 or 284.30", "in": "query", "name": "deck", "type": "string", "x-example": "284.30"}, {"description": "Card language; defaults to en", "enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"description": "Print version; defaults to regular", "enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "path": "/limitless/tournament/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}, {"in": "query", "name": "deck", "type": "string"}, {"enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-tournament-statistics": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournament-statistics", "method": "GET", "params": [{"description": "Tournament ID from /limitless/tournaments", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "584"}, {"description": "Age division; defaults to masters", "enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}], "path": "/limitless/tournament/statistics", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-tournaments": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournaments", "method": "GET", "params": [{"description": "Tournament name search (max 200 characters)", "in": "query", "name": "q", "type": "string", "x-example": "Gdansk"}, {"description": "Comma-separated time windows: modern, legacy, 1months, 3months, 6months, 12months or a season code such as 2526 (2025-2026)", "in": "query", "name": "time", "type": "string", "x-example": "2526"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats: standard, expanded, standard-jp, expanded-jp or a rotation code such as TEF-30C from /limitless/filters", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/tournaments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-tournaments-japan": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournaments-japan", "method": "GET", "params": [{"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/tournaments/japan", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-tournaments-upcoming": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournaments-upcoming", "method": "GET", "params": [{"description": "Comma-separated time windows or season codes such as 2627 (2026-2027); legacy and past seasons return no rows", "in": "query", "name": "time", "type": "string", "x-example": "2627"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats: standard, expanded, standard-jp, expanded-jp or a rotation code", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}], "path": "/limitless/tournaments/upcoming", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-limitless-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function card(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-card", $params, $responseType);
    }
    public function card_page(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-card-page", $params, $responseType);
    }
    public function cards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-cards", $params, $responseType);
    }
    public function deck(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-deck", $params, $responseType);
    }
    public function deck_cards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-deck-cards", $params, $responseType);
    }
    public function decklist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-decklist", $params, $responseType);
    }
    public function decklists(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-decklists", $params, $responseType);
    }
    public function decks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-decks", $params, $responseType);
    }
    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-filters", $params, $responseType);
    }
    public function games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-games", $params, $responseType);
    }
    public function onepiece_card(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-onepiece-card", $params, $responseType);
    }
    public function onepiece_cards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-onepiece-cards", $params, $responseType);
    }
    public function online_metagame(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-online-metagame", $params, $responseType);
    }
    public function online_metagame_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-online-metagame-filters", $params, $responseType);
    }
    public function online_organizer(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-online-organizer", $params, $responseType);
    }
    public function online_pairings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-online-pairings", $params, $responseType);
    }
    public function online_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-online-schedule", $params, $responseType);
    }
    public function online_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-online-standings", $params, $responseType);
    }
    public function online_tournament(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-online-tournament", $params, $responseType);
    }
    public function online_tournaments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-online-tournaments", $params, $responseType);
    }
    public function player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-player", $params, $responseType);
    }
    public function players(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-players", $params, $responseType);
    }
    public function pocket_card(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-pocket-card", $params, $responseType);
    }
    public function pocket_cards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-pocket-cards", $params, $responseType);
    }
    public function tournament(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-tournament", $params, $responseType);
    }
    public function tournament_cards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-tournament-cards", $params, $responseType);
    }
    public function tournament_statistics(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-tournament-statistics", $params, $responseType);
    }
    public function tournaments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-tournaments", $params, $responseType);
    }
    public function tournaments_japan(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-tournaments-japan", $params, $responseType);
    }
    public function tournaments_upcoming(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("limitless-tournaments-upcoming", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}

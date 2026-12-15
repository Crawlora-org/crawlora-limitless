require "json"
require "net/http"
require "uri"

module Crawlora
  module Limitless
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"limitless-card": {"bodyParam": null, "bodyRequired": false, "id": "limitless-card", "method": "GET", "params": [{"description": "Set code", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "TEF"}, {"description": "Card number in the set", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "97"}, {"description": "Card language; defaults to en", "enum": ["en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en"], "in": "query", "name": "lang", "type": "string"}], "path": "/limitless/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "number", "required": true, "type": "string"}, {"enum": ["en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en"], "in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-card-page": {"bodyParam": null, "bodyRequired": false, "id": "limitless-card-page", "method": "GET", "params": [{"description": "Set code", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "TEF"}, {"description": "Card number within the set", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "97"}, {"description": "global (default) or japan for a City League print", "enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"description": "Also read the card's full format list (global cards only)", "in": "query", "name": "all_formats", "type": "boolean"}], "path": "/limitless/card/page", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "number", "required": true, "type": "string"}, {"enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"in": "query", "name": "all_formats", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "limitless-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-cards", "method": "GET", "params": [{"description": "Card name or search syntax (max 200 characters)", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "pikachu"}, {"description": "Card language; defaults to en", "enum": ["en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en", "all"], "in": "query", "name": "lang", "type": "string"}, {"description": "prints = every print, cards = one print per card, text = one per unique text; defaults to prints", "enum": ["prints", "cards", "text"], "in": "query", "name": "unique", "type": "string"}, {"description": "Sort order; defaults to set", "enum": ["set", "name", "type", "usd", "eur", "pokedex", "rarity"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page; defaults to 50", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en", "all"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["prints", "cards", "text"], "in": "query", "name": "unique", "type": "string"}, {"enum": ["set", "name", "type", "usd", "eur", "pokedex", "rarity"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-deck": {"bodyParam": null, "bodyRequired": false, "id": "limitless-deck", "method": "GET", "params": [{"description": "Archetype ID from /limitless/decks", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "284"}, {"description": "Variant ID from the variants list; 0 is the archetype without a variant", "in": "query", "name": "variant", "type": "string", "x-example": "3"}, {"description": "Format or rotation code for the core cards and results", "in": "query", "name": "format", "type": "string", "x-example": "expanded"}], "path": "/limitless/deck", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "variant", "type": "string"}, {"in": "query", "name": "format", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-deck-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-deck-cards", "method": "GET", "params": [{"description": "Archetype ID from /limitless/decks", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "284"}, {"description": "Variant ID from the variants list of /limitless/deck", "in": "query", "name": "variant", "type": "string", "x-example": "3"}, {"description": "Format: standard, expanded, standard-jp, expanded-jp or a rotation code such as TEF-30C from the formats list of a previous response", "in": "query", "name": "format", "type": "string", "x-example": "TEF-30C"}, {"description": "Card language; defaults to en", "enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"description": "Print version; defaults to regular", "enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "path": "/limitless/deck/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "variant", "type": "string"}, {"in": "query", "name": "format", "type": "string"}, {"enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-decklist": {"bodyParam": null, "bodyRequired": false, "id": "limitless-decklist", "method": "GET", "params": [{"description": "Decklist ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "29493"}, {"description": "Results database; defaults to global", "enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"description": "Card language; defaults to en", "enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"description": "Print shown for each card; defaults to regular", "enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "path": "/limitless/decklist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-decklists": {"bodyParam": null, "bodyRequired": false, "id": "limitless-decklists", "method": "GET", "params": [{"description": "Order; defaults to last", "enum": ["last", "rank"], "in": "query", "name": "sort", "type": "string"}, {"description": "Comma-separated time windows or season codes", "in": "query", "name": "time", "type": "string", "x-example": "12months"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats or rotation codes", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated divisions", "in": "query", "items": {"enum": ["ma", "sr", "jr"], "type": "string"}, "name": "division", "type": "array"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/decklists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["last", "rank"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"collectionFormat": "csv", "enum": ["ma", "sr", "jr"], "in": "query", "name": "division", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-decks": {"bodyParam": null, "bodyRequired": false, "id": "limitless-decks", "method": "GET", "params": [{"description": "Archetype name search", "in": "query", "name": "q", "type": "string", "x-example": "dragapult"}, {"description": "Ranking metric; defaults to points", "enum": ["points", "money", "day2s", "cuts", "wins"], "in": "query", "name": "rank", "type": "string"}, {"description": "Comma-separated time windows or season codes", "in": "query", "name": "time", "type": "string", "x-example": "12months"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats or rotation codes", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated divisions", "in": "query", "items": {"enum": ["ma", "sr", "jr"], "type": "string"}, "name": "division", "type": "array"}, {"description": "Split archetypes into variants", "in": "query", "name": "variants", "type": "boolean"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/decks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["points", "money", "day2s", "cuts", "wins"], "in": "query", "name": "rank", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"collectionFormat": "csv", "enum": ["ma", "sr", "jr"], "in": "query", "name": "division", "type": "array"}, {"in": "query", "name": "variants", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-filters": {"bodyParam": null, "bodyRequired": false, "id": "limitless-filters", "method": "GET", "params": [], "path": "/limitless/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "limitless-games": {"bodyParam": null, "bodyRequired": false, "id": "limitless-games", "method": "GET", "params": [], "path": "/limitless/games", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "limitless-onepiece-card": {"bodyParam": null, "bodyRequired": false, "id": "limitless-onepiece-card", "method": "GET", "params": [{"description": "Card ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "OP01-001"}, {"description": "Print variant; 0 (default) is the base print", "in": "query", "name": "variant", "type": "integer", "x-example": 0}, {"description": "Text language; defaults to en", "enum": ["en", "jp"], "in": "query", "name": "lang", "type": "string"}], "path": "/limitless/onepiece/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "variant", "type": "integer"}, {"enum": ["en", "jp"], "in": "query", "name": "lang", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-onepiece-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-onepiece-cards", "method": "GET", "params": [{"description": "Card name or Limitless search syntax (max 200 characters)", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "luffy"}, {"description": "Card language; defaults to en", "enum": ["en", "jp", "all"], "in": "query", "name": "lang", "type": "string"}, {"description": "prints (default), cards (one print per card) or text (one print per language)", "enum": ["prints", "cards", "text"], "in": "query", "name": "unique", "type": "string"}, {"description": "Sort order; defaults to set", "enum": ["set", "id", "name", "category", "color", "cost", "power", "rarity", "usd", "eur"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page; defaults to 50", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/onepiece/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["en", "jp", "all"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["prints", "cards", "text"], "in": "query", "name": "unique", "type": "string"}, {"enum": ["set", "id", "name", "category", "color", "cost", "power", "rarity", "usd", "eur"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-online-metagame": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-metagame", "method": "GET", "params": [{"description": "Game; defaults to PTCG", "enum": ["PTCG", "OP", "DCG", "POCKET"], "in": "query", "name": "game", "type": "string"}, {"description": "Format value for the game from /limitless/online/metagame/filters (PTCG standard, expanded, block, Worlds, WOTC and other formats; OP standard or extra; DCG standard or uc; POCKET standard or noex)", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"description": "Set window code from /limitless/online/metagame/filters, for formats that have set windows", "in": "query", "name": "set", "type": "string", "x-example": "DLR"}, {"description": "Rotation year of the set; required with set for the PTCG standard format, rejected elsewhere", "in": "query", "name": "rotation", "type": "string", "x-example": "2026"}, {"description": "Combine related deck variants into one archetype (PTCG, DCG and POCKET only)", "in": "query", "name": "combine", "type": "boolean"}], "path": "/limitless/online/metagame", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["PTCG", "OP", "DCG", "POCKET"], "in": "query", "name": "game", "type": "string"}, {"in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"in": "query", "name": "rotation", "type": "string"}, {"in": "query", "name": "combine", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "limitless-online-metagame-filters": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-metagame-filters", "method": "GET", "params": [{"description": "Game; defaults to PTCG", "enum": ["PTCG", "OP", "DCG", "POCKET"], "in": "query", "name": "game", "type": "string"}, {"description": "Format whose set windows to list; defaults to the game's default format", "in": "query", "name": "format", "type": "string", "x-example": "standard"}], "path": "/limitless/online/metagame/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["PTCG", "OP", "DCG", "POCKET"], "in": "query", "name": "game", "type": "string"}, {"in": "query", "name": "format", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-online-organizer": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-organizer", "method": "GET", "params": [{"description": "Organizer ID", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 1}], "path": "/limitless/online/organizer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-online-pairings": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-pairings", "method": "GET", "params": [{"description": "24-character tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "6afa7002ee43ef7891475ea2"}], "path": "/limitless/online/pairings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-online-schedule": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-schedule", "method": "GET", "params": [{"description": "Which list; defaults to upcoming", "enum": ["upcoming", "ongoing", "completed"], "in": "query", "name": "status", "type": "string"}, {"collectionFormat": "csv", "description": "Comma-separated game IDs from /limitless/games", "in": "query", "items": {"enum": ["PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"], "type": "string"}, "name": "game", "type": "array"}, {"description": "Comma-separated format IDs from /limitless/games", "in": "query", "name": "format", "type": "string", "x-example": "STANDARD"}, {"collectionFormat": "csv", "description": "Comma-separated platform codes", "in": "query", "items": {"enum": ["PTCGL", "PTCGO", "SIM", "CAM", "SWITCH", "PB", "TTS"], "type": "string"}, "name": "platform", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated tournament types and tags", "in": "query", "items": {"enum": ["online", "irl", "3v3", "featured", "special", "multideck"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Completed only: all or a window such as 7days, 4weeks, 3months or 90days; omitted means the past 4 weeks", "in": "query", "name": "time", "type": "string", "x-example": "7days"}, {"description": "Completed only: 1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Completed only: rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/online/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["upcoming", "ongoing", "completed"], "in": "query", "name": "status", "type": "string"}, {"collectionFormat": "csv", "enum": ["PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"], "in": "query", "name": "game", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["PTCGL", "PTCGO", "SIM", "CAM", "SWITCH", "PB", "TTS"], "in": "query", "name": "platform", "type": "array"}, {"collectionFormat": "csv", "enum": ["online", "irl", "3v3", "featured", "special", "multideck"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "time", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-online-standings": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-standings", "method": "GET", "params": [{"description": "24-character tournament ID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "6afa7002ee43ef7891475ea2"}], "path": "/limitless/online/standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-online-tournament": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-tournament", "method": "GET", "params": [{"description": "24-character tournament ID from /limitless/online/tournaments", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "6afa7002ee43ef7891475ea2"}], "path": "/limitless/online/tournament", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-online-tournaments": {"bodyParam": null, "bodyRequired": false, "id": "limitless-online-tournaments", "method": "GET", "params": [{"description": "Game ID from /limitless/games", "enum": ["PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"], "in": "query", "name": "game", "type": "string"}, {"description": "Format ID of the chosen game from /limitless/games", "in": "query", "name": "format", "type": "string", "x-example": "STANDARD"}, {"description": "Organizer ID", "in": "query", "name": "organizer_id", "type": "integer", "x-example": 1}, {"description": "Rows per page, 1-500; defaults to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 50}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/limitless/online/tournaments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"], "in": "query", "name": "game", "type": "string"}, {"in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "organizer_id", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-player": {"bodyParam": null, "bodyRequired": false, "id": "limitless-player", "method": "GET", "params": [{"description": "Player ID from /limitless/players (City League IDs such as 0028178916 with source=japan)", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "5163"}, {"description": "Results database; defaults to global", "enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"description": "Return the complete tournament history instead of the latest finishes", "in": "query", "name": "all_results", "type": "boolean"}, {"description": "With all_results: comma-separated time windows or season codes", "in": "query", "name": "time", "type": "string", "x-example": "2526"}, {"collectionFormat": "csv", "description": "With all_results: comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "With all_results: comma-separated formats or rotation codes", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "With all_results: comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"collectionFormat": "csv", "description": "With all_results: comma-separated divisions", "in": "query", "items": {"enum": ["ma", "sr", "jr"], "type": "string"}, "name": "division", "type": "array"}], "path": "/limitless/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"in": "query", "name": "all_results", "type": "boolean"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"collectionFormat": "csv", "enum": ["ma", "sr", "jr"], "in": "query", "name": "division", "type": "array"}], "security": ["ApiKeyAuth"]}, "limitless-players": {"bodyParam": null, "bodyRequired": false, "id": "limitless-players", "method": "GET", "params": [{"description": "Player name search", "in": "query", "name": "q", "type": "string", "x-example": "karjala"}, {"description": "Ranking metric; defaults to points", "enum": ["points", "money", "day2s", "cuts", "wins", "awards"], "in": "query", "name": "rank", "type": "string"}, {"description": "Rating zone: all, eu, na, la, oc, asia, other or a two-letter country code from /limitless/filters", "in": "query", "name": "zone", "type": "string", "x-example": "JP"}, {"description": "Comma-separated time windows or season codes", "in": "query", "name": "time", "type": "string", "x-example": "2526"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats or rotation codes", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"collectionFormat": "csv", "description": "Comma-separated divisions", "in": "query", "items": {"enum": ["ma", "sr", "jr"], "type": "string"}, "name": "division", "type": "array"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["points", "money", "day2s", "cuts", "wins", "awards"], "in": "query", "name": "rank", "type": "string"}, {"in": "query", "name": "zone", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"collectionFormat": "csv", "enum": ["ma", "sr", "jr"], "in": "query", "name": "division", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-pocket-card": {"bodyParam": null, "bodyRequired": false, "id": "limitless-pocket-card", "method": "GET", "params": [{"description": "Pocket set code from /limitless/pocket/cards", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "A1"}, {"description": "Card number in the set", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "227"}], "path": "/limitless/pocket/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "number", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-pocket-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-pocket-cards", "method": "GET", "params": [{"description": "Card name or Limitless search syntax (max 200 characters)", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "pikachu"}, {"description": "prints (default, every print) or cards (one print per card)", "enum": ["prints", "cards"], "in": "query", "name": "unique", "type": "string"}, {"description": "Sort order; defaults to set", "enum": ["set", "name", "type", "rarity", "pokedex"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page; defaults to 50", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/pocket/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["prints", "cards"], "in": "query", "name": "unique", "type": "string"}, {"enum": ["set", "name", "type", "rarity", "pokedex"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-tournament": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournament", "method": "GET", "params": [{"description": "Tournament ID from /limitless/tournaments or /limitless/tournaments/japan", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "584"}, {"description": "Results database; defaults to global", "enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"description": "Age division of a global event; defaults to masters", "enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}], "path": "/limitless/tournament", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["global", "japan"], "in": "query", "name": "source", "type": "string"}, {"enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-tournament-cards": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournament-cards", "method": "GET", "params": [{"description": "Tournament ID from /limitless/tournaments", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "500"}, {"description": "Age division; defaults to masters", "enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}, {"description": "Archetype key from the decks list of a previous response, an archetype id with an optional variant such as 267 or 284.30", "in": "query", "name": "deck", "type": "string", "x-example": "284.30"}, {"description": "Card language; defaults to en", "enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"description": "Print version; defaults to regular", "enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "path": "/limitless/tournament/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}, {"in": "query", "name": "deck", "type": "string"}, {"enum": ["en", "jp", "de", "fr", "it", "es", "la", "pt"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["regular", "bling", "cheapest", "chaos"], "in": "query", "name": "mode", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-tournament-statistics": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournament-statistics", "method": "GET", "params": [{"description": "Tournament ID from /limitless/tournaments", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "584"}, {"description": "Age division; defaults to masters", "enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}], "path": "/limitless/tournament/statistics", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["masters", "seniors", "juniors"], "in": "query", "name": "division", "type": "string"}], "security": ["ApiKeyAuth"]}, "limitless-tournaments": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournaments", "method": "GET", "params": [{"description": "Tournament name search (max 200 characters)", "in": "query", "name": "q", "type": "string", "x-example": "Gdansk"}, {"description": "Comma-separated time windows: modern, legacy, 1months, 3months, 6months, 12months or a season code such as 2526 (2025-2026)", "in": "query", "name": "time", "type": "string", "x-example": "2526"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats: standard, expanded, standard-jp, expanded-jp or a rotation code such as TEF-30C from /limitless/filters", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}, {"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/tournaments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-tournaments-japan": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournaments-japan", "method": "GET", "params": [{"description": "1-based page", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Rows per page", "enum": [25, 50, 100], "in": "query", "name": "per_page", "type": "integer"}], "path": "/limitless/tournaments/japan", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"enum": ["25", "50", "100"], "in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "limitless-tournaments-upcoming": {"bodyParam": null, "bodyRequired": false, "id": "limitless-tournaments-upcoming", "method": "GET", "params": [{"description": "Comma-separated time windows or season codes such as 2627 (2026-2027); legacy and past seasons return no rows", "in": "query", "name": "time", "type": "string", "x-example": "2627"}, {"collectionFormat": "csv", "description": "Comma-separated event types", "in": "query", "items": {"enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "type": "string"}, "name": "type", "type": "array"}, {"description": "Comma-separated formats: standard, expanded, standard-jp, expanded-jp or a rotation code", "in": "query", "name": "format", "type": "string", "x-example": "standard"}, {"collectionFormat": "csv", "description": "Comma-separated regions", "in": "query", "items": {"enum": ["eu", "na", "la", "oc", "asia", "other"], "type": "string"}, "name": "region", "type": "array"}], "path": "/limitless/tournaments/upcoming", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "time", "type": "string"}, {"collectionFormat": "csv", "enum": ["regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"], "in": "query", "name": "type", "type": "array"}, {"in": "query", "name": "format", "type": "string"}, {"collectionFormat": "csv", "enum": ["eu", "na", "la", "oc", "asia", "other"], "in": "query", "name": "region", "type": "array"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["limitless-card", "limitless-card-page", "limitless-cards", "limitless-deck", "limitless-deck-cards", "limitless-decklist", "limitless-decklists", "limitless-decks", "limitless-filters", "limitless-games", "limitless-onepiece-card", "limitless-onepiece-cards", "limitless-online-metagame", "limitless-online-metagame-filters", "limitless-online-organizer", "limitless-online-pairings", "limitless-online-schedule", "limitless-online-standings", "limitless-online-tournament", "limitless-online-tournaments", "limitless-player", "limitless-players", "limitless-pocket-card", "limitless-pocket-cards", "limitless-tournament", "limitless-tournament-cards", "limitless-tournament-statistics", "limitless-tournaments", "limitless-tournaments-japan", "limitless-tournaments-upcoming"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-limitless-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('card') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-card', params, response_type: response_type)
      end
      define_method('card_page') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-card-page', params, response_type: response_type)
      end
      define_method('cards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-cards', params, response_type: response_type)
      end
      define_method('deck') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-deck', params, response_type: response_type)
      end
      define_method('deck_cards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-deck-cards', params, response_type: response_type)
      end
      define_method('decklist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-decklist', params, response_type: response_type)
      end
      define_method('decklists') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-decklists', params, response_type: response_type)
      end
      define_method('decks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-decks', params, response_type: response_type)
      end
      define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-filters', params, response_type: response_type)
      end
      define_method('games') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-games', params, response_type: response_type)
      end
      define_method('onepiece_card') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-onepiece-card', params, response_type: response_type)
      end
      define_method('onepiece_cards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-onepiece-cards', params, response_type: response_type)
      end
      define_method('online_metagame') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-online-metagame', params, response_type: response_type)
      end
      define_method('online_metagame_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-online-metagame-filters', params, response_type: response_type)
      end
      define_method('online_organizer') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-online-organizer', params, response_type: response_type)
      end
      define_method('online_pairings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-online-pairings', params, response_type: response_type)
      end
      define_method('online_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-online-schedule', params, response_type: response_type)
      end
      define_method('online_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-online-standings', params, response_type: response_type)
      end
      define_method('online_tournament') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-online-tournament', params, response_type: response_type)
      end
      define_method('online_tournaments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-online-tournaments', params, response_type: response_type)
      end
      define_method('player') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-player', params, response_type: response_type)
      end
      define_method('players') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-players', params, response_type: response_type)
      end
      define_method('pocket_card') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-pocket-card', params, response_type: response_type)
      end
      define_method('pocket_cards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-pocket-cards', params, response_type: response_type)
      end
      define_method('tournament') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-tournament', params, response_type: response_type)
      end
      define_method('tournament_cards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-tournament-cards', params, response_type: response_type)
      end
      define_method('tournament_statistics') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-tournament-statistics', params, response_type: response_type)
      end
      define_method('tournaments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-tournaments', params, response_type: response_type)
      end
      define_method('tournaments_japan') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-tournaments-japan', params, response_type: response_type)
      end
      define_method('tournaments_upcoming') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('limitless-tournaments-upcoming', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end

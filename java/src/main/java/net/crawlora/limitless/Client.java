package net.crawlora.limitless;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Limitless TCG endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 30;
    public static final List<String> OPERATION_IDS = List.of(
            "limitless-card",
            "limitless-card-page",
            "limitless-cards",
            "limitless-deck",
            "limitless-deck-cards",
            "limitless-decklist",
            "limitless-decklists",
            "limitless-decks",
            "limitless-filters",
            "limitless-games",
            "limitless-onepiece-card",
            "limitless-onepiece-cards",
            "limitless-online-metagame",
            "limitless-online-metagame-filters",
            "limitless-online-organizer",
            "limitless-online-pairings",
            "limitless-online-schedule",
            "limitless-online-standings",
            "limitless-online-tournament",
            "limitless-online-tournaments",
            "limitless-player",
            "limitless-players",
            "limitless-pocket-card",
            "limitless-pocket-cards",
            "limitless-tournament",
            "limitless-tournament-cards",
            "limitless-tournament-statistics",
            "limitless-tournaments",
            "limitless-tournaments-japan",
            "limitless-tournaments-upcoming"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("limitless-card", new Operation("limitless-card", "GET", "/limitless/card", Map.ofEntries(Map.entry("set", new Param("set", "query", true, "string", List.of(), "csv")), Map.entry("number", new Param("number", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en"), "csv"))), List.of("application/json")));
        operations.put("limitless-card-page", new Operation("limitless-card-page", "GET", "/limitless/card/page", Map.ofEntries(Map.entry("set", new Param("set", "query", true, "string", List.of(), "csv")), Map.entry("number", new Param("number", "query", true, "string", List.of(), "csv")), Map.entry("source", new Param("source", "query", false, "string", List.of("global", "japan"), "csv")), Map.entry("all_formats", new Param("all_formats", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-cards", new Operation("limitless-cards", "GET", "/limitless/cards", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("en", "de", "fr", "it", "es", "la", "pt", "jp", "jp-en", "all"), "csv")), Map.entry("unique", new Param("unique", "query", false, "string", List.of("prints", "cards", "text"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("set", "name", "type", "usd", "eur", "pokedex", "rarity"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("25", "50", "100"), "csv"))), List.of("application/json")));
        operations.put("limitless-deck", new Operation("limitless-deck", "GET", "/limitless/deck", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("variant", new Param("variant", "query", false, "string", List.of(), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-deck-cards", new Operation("limitless-deck-cards", "GET", "/limitless/deck/cards", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("variant", new Param("variant", "query", false, "string", List.of(), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("en", "jp", "de", "fr", "it", "es", "la", "pt"), "csv")), Map.entry("mode", new Param("mode", "query", false, "string", List.of("regular", "bling", "cheapest", "chaos"), "csv"))), List.of("application/json")));
        operations.put("limitless-decklist", new Operation("limitless-decklist", "GET", "/limitless/decklist", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("source", new Param("source", "query", false, "string", List.of("global", "japan"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("en", "jp", "de", "fr", "it", "es", "la", "pt"), "csv")), Map.entry("mode", new Param("mode", "query", false, "string", List.of("regular", "bling", "cheapest", "chaos"), "csv"))), List.of("application/json")));
        operations.put("limitless-decklists", new Operation("limitless-decklists", "GET", "/limitless/decklists", Map.ofEntries(Map.entry("sort", new Param("sort", "query", false, "string", List.of("last", "rank"), "csv")), Map.entry("time", new Param("time", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "array", List.of("regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "array", List.of("eu", "na", "la", "oc", "asia", "other"), "csv")), Map.entry("division", new Param("division", "query", false, "array", List.of("ma", "sr", "jr"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("25", "50", "100"), "csv"))), List.of("application/json")));
        operations.put("limitless-decks", new Operation("limitless-decks", "GET", "/limitless/decks", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("rank", new Param("rank", "query", false, "string", List.of("points", "money", "day2s", "cuts", "wins"), "csv")), Map.entry("time", new Param("time", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "array", List.of("regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "array", List.of("eu", "na", "la", "oc", "asia", "other"), "csv")), Map.entry("division", new Param("division", "query", false, "array", List.of("ma", "sr", "jr"), "csv")), Map.entry("variants", new Param("variants", "query", false, "boolean", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("25", "50", "100"), "csv"))), List.of("application/json")));
        operations.put("limitless-filters", new Operation("limitless-filters", "GET", "/limitless/filters", Map.of(), List.of("application/json")));
        operations.put("limitless-games", new Operation("limitless-games", "GET", "/limitless/games", Map.of(), List.of("application/json")));
        operations.put("limitless-onepiece-card", new Operation("limitless-onepiece-card", "GET", "/limitless/onepiece/card", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("variant", new Param("variant", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("en", "jp"), "csv"))), List.of("application/json")));
        operations.put("limitless-onepiece-cards", new Operation("limitless-onepiece-cards", "GET", "/limitless/onepiece/cards", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("en", "jp", "all"), "csv")), Map.entry("unique", new Param("unique", "query", false, "string", List.of("prints", "cards", "text"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("set", "id", "name", "category", "color", "cost", "power", "rarity", "usd", "eur"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("25", "50", "100"), "csv"))), List.of("application/json")));
        operations.put("limitless-online-metagame", new Operation("limitless-online-metagame", "GET", "/limitless/online/metagame", Map.ofEntries(Map.entry("game", new Param("game", "query", false, "string", List.of("PTCG", "OP", "DCG", "POCKET"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("set", new Param("set", "query", false, "string", List.of(), "csv")), Map.entry("rotation", new Param("rotation", "query", false, "string", List.of(), "csv")), Map.entry("combine", new Param("combine", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-online-metagame-filters", new Operation("limitless-online-metagame-filters", "GET", "/limitless/online/metagame/filters", Map.ofEntries(Map.entry("game", new Param("game", "query", false, "string", List.of("PTCG", "OP", "DCG", "POCKET"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-online-organizer", new Operation("limitless-online-organizer", "GET", "/limitless/online/organizer", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-online-pairings", new Operation("limitless-online-pairings", "GET", "/limitless/online/pairings", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-online-schedule", new Operation("limitless-online-schedule", "GET", "/limitless/online/schedule", Map.ofEntries(Map.entry("status", new Param("status", "query", false, "string", List.of("upcoming", "ongoing", "completed"), "csv")), Map.entry("game", new Param("game", "query", false, "array", List.of("PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("platform", new Param("platform", "query", false, "array", List.of("PTCGL", "PTCGO", "SIM", "CAM", "SWITCH", "PB", "TTS"), "csv")), Map.entry("type", new Param("type", "query", false, "array", List.of("online", "irl", "3v3", "featured", "special", "multideck"), "csv")), Map.entry("time", new Param("time", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("25", "50", "100"), "csv"))), List.of("application/json")));
        operations.put("limitless-online-standings", new Operation("limitless-online-standings", "GET", "/limitless/online/standings", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-online-tournament", new Operation("limitless-online-tournament", "GET", "/limitless/online/tournament", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-online-tournaments", new Operation("limitless-online-tournaments", "GET", "/limitless/online/tournaments", Map.ofEntries(Map.entry("game", new Param("game", "query", false, "string", List.of("PTCG", "VGC", "OP", "DCG", "FW", "DBS", "BSS", "GUNDAM", "LORCANA", "SWU", "RB", "POCKET", "PGO", "other"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("organizer_id", new Param("organizer_id", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-player", new Operation("limitless-player", "GET", "/limitless/player", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("source", new Param("source", "query", false, "string", List.of("global", "japan"), "csv")), Map.entry("all_results", new Param("all_results", "query", false, "boolean", List.of(), "csv")), Map.entry("time", new Param("time", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "array", List.of("regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "array", List.of("eu", "na", "la", "oc", "asia", "other"), "csv")), Map.entry("division", new Param("division", "query", false, "array", List.of("ma", "sr", "jr"), "csv"))), List.of("application/json")));
        operations.put("limitless-players", new Operation("limitless-players", "GET", "/limitless/players", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("rank", new Param("rank", "query", false, "string", List.of("points", "money", "day2s", "cuts", "wins", "awards"), "csv")), Map.entry("zone", new Param("zone", "query", false, "string", List.of(), "csv")), Map.entry("time", new Param("time", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "array", List.of("regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "array", List.of("eu", "na", "la", "oc", "asia", "other"), "csv")), Map.entry("division", new Param("division", "query", false, "array", List.of("ma", "sr", "jr"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("25", "50", "100"), "csv"))), List.of("application/json")));
        operations.put("limitless-pocket-card", new Operation("limitless-pocket-card", "GET", "/limitless/pocket/card", Map.ofEntries(Map.entry("set", new Param("set", "query", true, "string", List.of(), "csv")), Map.entry("number", new Param("number", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("limitless-pocket-cards", new Operation("limitless-pocket-cards", "GET", "/limitless/pocket/cards", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("unique", new Param("unique", "query", false, "string", List.of("prints", "cards"), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("set", "name", "type", "rarity", "pokedex"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("25", "50", "100"), "csv"))), List.of("application/json")));
        operations.put("limitless-tournament", new Operation("limitless-tournament", "GET", "/limitless/tournament", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("source", new Param("source", "query", false, "string", List.of("global", "japan"), "csv")), Map.entry("division", new Param("division", "query", false, "string", List.of("masters", "seniors", "juniors"), "csv"))), List.of("application/json")));
        operations.put("limitless-tournament-cards", new Operation("limitless-tournament-cards", "GET", "/limitless/tournament/cards", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("division", new Param("division", "query", false, "string", List.of("masters", "seniors", "juniors"), "csv")), Map.entry("deck", new Param("deck", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("en", "jp", "de", "fr", "it", "es", "la", "pt"), "csv")), Map.entry("mode", new Param("mode", "query", false, "string", List.of("regular", "bling", "cheapest", "chaos"), "csv"))), List.of("application/json")));
        operations.put("limitless-tournament-statistics", new Operation("limitless-tournament-statistics", "GET", "/limitless/tournament/statistics", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("division", new Param("division", "query", false, "string", List.of("masters", "seniors", "juniors"), "csv"))), List.of("application/json")));
        operations.put("limitless-tournaments", new Operation("limitless-tournaments", "GET", "/limitless/tournaments", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("time", new Param("time", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "array", List.of("regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "array", List.of("eu", "na", "la", "oc", "asia", "other"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("25", "50", "100"), "csv"))), List.of("application/json")));
        operations.put("limitless-tournaments-japan", new Operation("limitless-tournaments-japan", "GET", "/limitless/tournaments/japan", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of("25", "50", "100"), "csv"))), List.of("application/json")));
        operations.put("limitless-tournaments-upcoming", new Operation("limitless-tournaments-upcoming", "GET", "/limitless/tournaments/upcoming", Map.ofEntries(Map.entry("time", new Param("time", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "array", List.of("regional", "international", "worlds", "special", "national", "cl", "rl", "pbl", "mbl", "online", "players_cup", "invitational"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of(), "csv")), Map.entry("region", new Param("region", "query", false, "array", List.of("eu", "na", "la", "oc", "asia", "other"), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Limitless TCG operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object card(Map<String, ?> params) { return request("limitless-card", params); }
    public Object cardPage(Map<String, ?> params) { return request("limitless-card-page", params); }
    public Object cards(Map<String, ?> params) { return request("limitless-cards", params); }
    public Object deck(Map<String, ?> params) { return request("limitless-deck", params); }
    public Object deckCards(Map<String, ?> params) { return request("limitless-deck-cards", params); }
    public Object decklist(Map<String, ?> params) { return request("limitless-decklist", params); }
    public Object decklists(Map<String, ?> params) { return request("limitless-decklists", params); }
    public Object decks(Map<String, ?> params) { return request("limitless-decks", params); }
    public Object filters(Map<String, ?> params) { return request("limitless-filters", params); }
    public Object games(Map<String, ?> params) { return request("limitless-games", params); }
    public Object onepieceCard(Map<String, ?> params) { return request("limitless-onepiece-card", params); }
    public Object onepieceCards(Map<String, ?> params) { return request("limitless-onepiece-cards", params); }
    public Object onlineMetagame(Map<String, ?> params) { return request("limitless-online-metagame", params); }
    public Object onlineMetagameFilters(Map<String, ?> params) { return request("limitless-online-metagame-filters", params); }
    public Object onlineOrganizer(Map<String, ?> params) { return request("limitless-online-organizer", params); }
    public Object onlinePairings(Map<String, ?> params) { return request("limitless-online-pairings", params); }
    public Object onlineSchedule(Map<String, ?> params) { return request("limitless-online-schedule", params); }
    public Object onlineStandings(Map<String, ?> params) { return request("limitless-online-standings", params); }
    public Object onlineTournament(Map<String, ?> params) { return request("limitless-online-tournament", params); }
    public Object onlineTournaments(Map<String, ?> params) { return request("limitless-online-tournaments", params); }
    public Object player(Map<String, ?> params) { return request("limitless-player", params); }
    public Object players(Map<String, ?> params) { return request("limitless-players", params); }
    public Object pocketCard(Map<String, ?> params) { return request("limitless-pocket-card", params); }
    public Object pocketCards(Map<String, ?> params) { return request("limitless-pocket-cards", params); }
    public Object tournament(Map<String, ?> params) { return request("limitless-tournament", params); }
    public Object tournamentCards(Map<String, ?> params) { return request("limitless-tournament-cards", params); }
    public Object tournamentStatistics(Map<String, ?> params) { return request("limitless-tournament-statistics", params); }
    public Object tournaments(Map<String, ?> params) { return request("limitless-tournaments", params); }
    public Object tournamentsJapan(Map<String, ?> params) { return request("limitless-tournaments-japan", params); }
    public Object tournamentsUpcoming(Map<String, ?> params) { return request("limitless-tournaments-upcoming", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}

# Crawlora Limitless TCG API client for Java

The official Java client for Crawlora's hosted Limitless TCG API. It exposes 30 endpoints covering trading-card catalogues, decklists, metagame data, tournament schedules, standings, and statistics. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-limitless</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-java-console) to get an API key.

```java
import net.crawlora.limitless.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.tournaments(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Limitless TCG API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-limitless/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/limitless/card` | `limitless-card` | Get a Pokémon TCG card print |
| `GET` | `/limitless/card/page` | `limitless-card-page` | Get a Pokémon TCG card's legality, prints and decklists |
| `GET` | `/limitless/cards` | `limitless-cards` | Search the Limitless Pokémon TCG card database |
| `GET` | `/limitless/deck` | `limitless-deck` | Get a Pokémon TCG deck archetype |
| `GET` | `/limitless/deck/cards` | `limitless-deck-cards` | Get a Pokémon TCG archetype's average card counts |
| `GET` | `/limitless/decklist` | `limitless-decklist` | Get a Pokémon TCG decklist |
| `GET` | `/limitless/decklists` | `limitless-decklists` | List Pokémon TCG tournament decklists |
| `GET` | `/limitless/decks` | `limitless-decks` | Get the Pokémon TCG metagame by archetype |
| `GET` | `/limitless/filters` | `limitless-filters` | List Limitless TCG filter values |
| `GET` | `/limitless/games` | `limitless-games` | List Limitless online-platform games |
| `GET` | `/limitless/onepiece/card` | `limitless-onepiece-card` | Get a One Piece Card Game card |
| `GET` | `/limitless/onepiece/cards` | `limitless-onepiece-cards` | Search the One Piece Card Game database |
| `GET` | `/limitless/online/metagame` | `limitless-online-metagame` | Get the Limitless online metagame |
| `GET` | `/limitless/online/metagame/filters` | `limitless-online-metagame-filters` | List Limitless online metagame filter values |
| `GET` | `/limitless/online/organizer` | `limitless-online-organizer` | Get a Limitless online tournament organizer |
| `GET` | `/limitless/online/pairings` | `limitless-online-pairings` | Get a Limitless online tournament's pairings |
| `GET` | `/limitless/online/schedule` | `limitless-online-schedule` | List upcoming, ongoing or completed Limitless online tournaments |
| `GET` | `/limitless/online/standings` | `limitless-online-standings` | Get a Limitless online tournament's standings |
| `GET` | `/limitless/online/tournament` | `limitless-online-tournament` | Get a Limitless online tournament |
| `GET` | `/limitless/online/tournaments` | `limitless-online-tournaments` | List Limitless online-platform tournaments |
| `GET` | `/limitless/player` | `limitless-player` | Get a Pokémon TCG player profile |
| `GET` | `/limitless/players` | `limitless-players` | Get the Pokémon TCG player leaderboard |
| `GET` | `/limitless/pocket/card` | `limitless-pocket-card` | Get a Pokémon TCG Pocket card |
| `GET` | `/limitless/pocket/cards` | `limitless-pocket-cards` | Search the Pokémon TCG Pocket card database |
| `GET` | `/limitless/tournament` | `limitless-tournament` | Get a Pokémon TCG tournament's standings |
| `GET` | `/limitless/tournament/cards` | `limitless-tournament-cards` | Get a Pokémon TCG tournament's average card counts |
| `GET` | `/limitless/tournament/statistics` | `limitless-tournament-statistics` | Get a Pokémon TCG tournament's archetype statistics |
| `GET` | `/limitless/tournaments` | `limitless-tournaments` | List completed Pokémon TCG tournaments |
| `GET` | `/limitless/tournaments/japan` | `limitless-tournaments-japan` | List Japanese City League results |
| `GET` | `/limitless/tournaments/upcoming` | `limitless-tournaments-upcoming` | List upcoming Pokémon TCG tournaments |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-limitless)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-java-api-docs)

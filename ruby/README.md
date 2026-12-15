# Crawlora Limitless TCG API client for Ruby (`crawlora-limitless`)

This Ruby gem calls Crawlora's hosted Limitless TCG API at `https://api.crawlora.net/api/v1`. It exposes 30 endpoints covering trading-card catalogues, decklists, metagame data, tournament schedules, standings, and statistics; it does not call or scrape Limitless TCG directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-ruby-pricing)

## Install

```ruby
gem "crawlora-limitless"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/limitless"

client = Crawlora::Limitless::Client.new
result = client.request("limitless-tournaments", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 30 API operations.

```ruby
client = Crawlora::Limitless::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Limitless TCG API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-limitless/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-limitless) for account setup, the API operation reference, and release history.

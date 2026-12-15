# Limitless TCG clients for Crawlora

Official Crawlora client packages for the hosted Limitless TCG API. Access 30 API endpoints covering trading-card catalogues, decklists, metagame data, tournament schedules, standings, and statistics from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Limitless TCG locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Limitless TCG or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/limitless`](javascript/README.md)
- Python: [`crawlora-limitless`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-limitless`](go.mod)
- Ruby: [`crawlora-limitless`](ruby/README.md)
- Java: [`net.crawlora:crawlora-limitless:0.1.0`](java/README.md)
- PHP: [`crawlora/limitless`](php/README.md)
- Rust: [`crawlora-limitless`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 30 selected public Limitless TCG API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).

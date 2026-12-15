# @crawlora-org/limitless — Limitless TCG API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Limitless TCG API.
It exposes 30 API endpoints for trading-card catalogues, decklists, metagame data, tournament schedules, standings, and statistics through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-javascript-homepage). It does not run a browser or scrape Limitless TCG locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Limitless TCG or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-javascript-pricing)

## Install

```sh
npm install @crawlora-org/limitless
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { LimitlessClient } from "@crawlora-org/limitless";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LimitlessClient({ apiKey });
const result1 = await client.tournaments({});
console.log(result1);
const result2 = await client.cards({ q: "Pikachu" });
console.log(result2);
```

The client also exports `Client` as an alias for `LimitlessClient`. Operation
methods are available directly in camelCase and through the `limitless`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-limitless/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-limitless/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Limitless TCG API endpoints

This package exposes each route below as a direct method and through the `limitless` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-limitless/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.

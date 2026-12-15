# crawlora-limitless — Limitless TCG API client for Python

Python client for Crawlora's hosted Limitless TCG API. It exposes 30 API endpoints covering trading-card catalogues, decklists, metagame data, tournament schedules, standings, and statistics. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-python-homepage); the package does not run a browser or scrape
Limitless TCG locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Limitless TCG or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-python-pricing)

## Install

```sh
python -m pip install crawlora-limitless
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_limitless import LimitlessClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LimitlessClient(api_key=api_key) as client:
    result_1 = client.tournaments()
    print(result_1)
    result_2 = client.cards(q='Pikachu')
    print(result_2)
```

The package also exports `Client` as an alias for `LimitlessClient`. Operation
methods are available directly in snake_case and through the `limitless`
group. The async package client is `AsyncLimitlessClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-limitless/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-limitless/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_limitless import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.tournaments()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-limitless/blob/main/examples/python.py) for a complete usage example.

## Supported Limitless TCG API endpoints

This package exposes every route below through direct snake_case methods and the `limitless` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-limitless/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.

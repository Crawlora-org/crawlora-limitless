import os

from crawlora_limitless import LimitlessClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LimitlessClient(api_key=api_key) as client:
    tournaments = client.tournaments()
    print('tournaments', tournaments)
    cards = client.cards(q='Pikachu')
    print('cards', cards)

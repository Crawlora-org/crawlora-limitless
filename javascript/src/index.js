import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class LimitlessClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-limitless-js/0.1.0" });
    this["card"] = (...args) => this.request("limitless-card", ...args);
    this["cardPage"] = (...args) => this.request("limitless-card-page", ...args);
    this["cards"] = (...args) => this.request("limitless-cards", ...args);
    this["deck"] = (...args) => this.request("limitless-deck", ...args);
    this["deckCards"] = (...args) => this.request("limitless-deck-cards", ...args);
    this["decklist"] = (...args) => this.request("limitless-decklist", ...args);
    this["decklists"] = (...args) => this.request("limitless-decklists", ...args);
    this["decks"] = (...args) => this.request("limitless-decks", ...args);
    this["filters"] = (...args) => this.request("limitless-filters", ...args);
    this["games"] = (...args) => this.request("limitless-games", ...args);
    this["onepieceCard"] = (...args) => this.request("limitless-onepiece-card", ...args);
    this["onepieceCards"] = (...args) => this.request("limitless-onepiece-cards", ...args);
    this["onlineMetagame"] = (...args) => this.request("limitless-online-metagame", ...args);
    this["onlineMetagameFilters"] = (...args) => this.request("limitless-online-metagame-filters", ...args);
    this["onlineOrganizer"] = (...args) => this.request("limitless-online-organizer", ...args);
    this["onlinePairings"] = (...args) => this.request("limitless-online-pairings", ...args);
    this["onlineSchedule"] = (...args) => this.request("limitless-online-schedule", ...args);
    this["onlineStandings"] = (...args) => this.request("limitless-online-standings", ...args);
    this["onlineTournament"] = (...args) => this.request("limitless-online-tournament", ...args);
    this["onlineTournaments"] = (...args) => this.request("limitless-online-tournaments", ...args);
    this["player"] = (...args) => this.request("limitless-player", ...args);
    this["players"] = (...args) => this.request("limitless-players", ...args);
    this["pocketCard"] = (...args) => this.request("limitless-pocket-card", ...args);
    this["pocketCards"] = (...args) => this.request("limitless-pocket-cards", ...args);
    this["tournament"] = (...args) => this.request("limitless-tournament", ...args);
    this["tournamentCards"] = (...args) => this.request("limitless-tournament-cards", ...args);
    this["tournamentStatistics"] = (...args) => this.request("limitless-tournament-statistics", ...args);
    this["tournaments"] = (...args) => this.request("limitless-tournaments", ...args);
    this["tournamentsJapan"] = (...args) => this.request("limitless-tournaments-japan", ...args);
    this["tournamentsUpcoming"] = (...args) => this.request("limitless-tournaments-upcoming", ...args);
  }
}

export { LimitlessClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default LimitlessClient;

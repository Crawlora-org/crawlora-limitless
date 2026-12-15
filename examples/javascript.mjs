import { LimitlessClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LimitlessClient({ apiKey });

  const tournaments = await client.tournaments({  });
  console.log("tournaments", tournaments);
  const cards = await client.cards({ q: "Pikachu" });
  console.log("cards", cards);

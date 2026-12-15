import { LimitlessClient } from "../src/index.js";

const client = new LimitlessClient({ apiKey: "test-key" });
void client.card({"set": "sample", "number": "sample"});
void client.request("limitless-card", {"set": "sample", "number": "sample"});
const streamResponse: Promise<Response> = client.request("limitless-card", {"set": "sample", "number": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("limitless-card", {"set": "sample", "number": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.card({"set": "sample", "number": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("limitless-card", {"set": "sample", "number": "sample", "lang": "en"}, { responseType: "text" });
const rawText: Promise<string> = client.request("limitless-card", {"set": "sample", "number": "sample"}, { responseType: "text" });
void rawText;


void client.decklists();
void client.request("limitless-decklists");
// @ts-expect-error The selected operation requires its documented params.
void client.card();

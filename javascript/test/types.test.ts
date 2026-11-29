import { LichessClient } from "../src/index.js";

const client = new LichessClient({ apiKey: "test-key" });
void client.broadcast({"id": "sample"});
void client.request("lichess-broadcast", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("lichess-broadcast", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("lichess-broadcast", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.broadcast({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("lichess-broadcast", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("lichess-broadcast", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.broadcasts();
void client.request("lichess-broadcasts");
// @ts-expect-error The selected operation requires its documented params.
void client.broadcast();

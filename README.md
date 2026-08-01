# GA5 MCP Server

Minimal MCP server exposing one tool, `solve_challenge`, over Streamable HTTP.

Reads `X-Exam-Challenge` from the request headers (not the JSON body) on each
`tools/call` and returns the first 16 lowercase hex chars of
`SHA-256("{challenge}:{normalizedEmail}")` as a text content block.

## Local dev

```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload --port 8199
```

Test with `test_client.py` — runs the full initialize -> notifications/initialized
-> tools/list -> tools/call flow with fresh headers per call.

## Deploy (Cloud Run)

```
gcloud run deploy ga5-mcp-server --source . --region asia-south1 --allow-unauthenticated
```

Public endpoint: `https://<service-url>/mcp`

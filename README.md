# Minimal MCP Server

This repository contains a minimal MCP server implementing JSON-RPC 2.0 with a small set of primitives: `tools/list`, `tools/call`, `resources/list`, `resources/get`, and `prompts/list`.

Quick start

1. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Start the server:

```bash
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

3. In another shell, run the example client to exercise the server:

```bash
python example_client.py
```

Endpoints

 - `POST /mcp` — JSON-RPC 2.0 endpoint. Use `method` values like `tools/list` or `tools/call`.
 - `GET /capabilities` — Returns the MCP catalog (tools, resources, prompts). This endpoint is visible in the OpenAPI docs.
 - `GET /.well-known/mcp.json` — Machine-readable MCP capabilities document for runtime discovery.

Tests

- Unit tests are in the `tests/` folder. Run them with:

```bash
python -m pip install -r requirements.txt
pytest -q
```

Example JSON-RPC call (curl):

```bash
curl -X POST http://127.0.0.1:8000/mcp -H 'Content-Type: application/json' -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

Files

- app.py — FastAPI entrypoint
- src/adapters/jsonrpc.py — JSON-RPC adapter
- src/usecases.py — usecase layer
- src/core.py — domain core
- example_client.py — example client to smoke-test the server

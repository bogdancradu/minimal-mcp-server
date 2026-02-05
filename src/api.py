from fastapi import FastAPI, Request
from src.adapters.jsonrpc import handle_jsonrpc_request
from src.usecases import dispatch_method
from src.core import get_catalog

app = FastAPI(title="MCP Server", version="1.0")


@app.post("/mcp")
async def mcp_endpoint(request: Request):
    """JSON-RPC 2.0 endpoint that accepts MCP method calls."""
    payload = await request.json()
    return await handle_jsonrpc_request(payload, dispatch_method)


@app.get("/capabilities")
async def capabilities():
    """Return the human-readable capabilities/catalog of tools, resources, and prompts."""
    return get_catalog()


@app.get("/.well-known/mcp.json")
async def well_known_mcp():
    """Return the machine-readable MCP discovery document for runtime discovery."""
    catalog = get_catalog()
    return {
        "mcp": {
            "title": app.title,
            "version": app.version,
            "server_id": "mcp-server",
            "contact": {
                "name": "MCP Server",
                "email": "admin@localhost.localdomain"
            },
            "capabilities_url": "/capabilities",
            "tools_url": "/mcp",
            "catalog": catalog,
        }
    }

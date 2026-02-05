from typing import Any, Callable, Dict


async def handle_jsonrpc_request(payload: Any, dispatcher: Callable):
    if isinstance(payload, list):
        results = [await _handle_one(p, dispatcher) for p in payload]
        return results
    return await _handle_one(payload, dispatcher)


async def _handle_one(req: Dict[str, Any], dispatcher: Callable):
    jsonrpc = req.get("jsonrpc")
    identifier = req.get("id")
    method = req.get("method")
    params = req.get("params", {})
    if jsonrpc != "2.0" or not method:
        return {
            "jsonrpc": "2.0",
            "id": identifier,
            "error": {
                "code": -32600,
                "message": "Invalid Request"
            }
        }
    try:
        result = await dispatcher(method, params)
        return {
            "jsonrpc": "2.0",
            "id": identifier,
            "result": result
        }
    except Exception as e:
        return {
            "jsonrpc": "2.0",
            "id": identifier,
            "error": {
                "code": -32000,
                "message": str(e)
            }
        }

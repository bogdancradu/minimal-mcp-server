from typing import Any, Dict
from jsonschema import validate, ValidationError
from src import core


async def dispatch_method(method: str, params: Dict[str, Any]):
    if method == "tools/list":
        return {"tools": list(core.TOOL_CATALOG.values())}

    if method == "tools/call":
        tool = params.get("tool")
        input_ = params.get("input", {})
        if tool not in core.TOOL_CATALOG:
            raise Exception("Tool not found")
        schema = core.TOOL_CATALOG[tool]["input_schema"]
        try:
            validate(instance=input_, schema=schema)
        except ValidationError as e:
            raise Exception(f"Input validation error: {e.message}")

        if tool == "echo":
            return core.tool_echo(input_)
        if tool == "add":
            return core.tool_add(input_)

        return {"output": {}}

    if method == "resources/list":
        return {
            "resources": [{"name": r["name"], "description": r["description"]} for r in core.RESOURCES]}

    if method == "resources/get":
        name = params.get("name")
        for r in core.RESOURCES:
            if r["name"] == name:
                return {
                    "resource": {
                        "name": r["name"],
                        "content": r["content"]
                    }
                }
        raise Exception("Resource not found")

    if method == "prompts/list":
        return {"prompts": core.PROMPTS}

    raise Exception("Method not supported")

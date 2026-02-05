from typing import Any, Dict, List


TOOL_CATALOG: Dict[str, Dict[str, Any]] = {
    "echo": {
        "name": "echo",
        "description": "Returns the provided text",
        "input_schema": {
            "type": "object",
            "properties": {"text": {"type": "string"}},
            "required": ["text"]
        },
        "output_schema": {
            "type": "object",
            "properties": {"text": {"type": "string"}}
        },
    },
    "add": {
        "name": "add",
        "description": "Adds two numbers",
        "input_schema": {
            "type": "object",
            "properties": {
                "a": {"type": "number"},
                "b": {"type": "number"}
            },
            "required": ["a", "b"]
        },
        "output_schema": {
            "type": "object",
            "properties": {"sum": {"type": "number"}}
        },
    },
}

RESOURCES: List[Dict[str, Any]] = [
    {
        "name": "example_readme",
        "description": "A small README resource.",
        "content": "This is an example resource content."
    },
]

PROMPTS: List[Dict[str, Any]] = [
    {
        "name": "greet",
        "description": "A simple greeting prompt",
        "template": "Hello, please summarize: {{input}}"
    }
]


def get_catalog() -> Dict[str, Any]:
    return {
        "tools": list(TOOL_CATALOG.values()),
        "resources": [{"name": r["name"], "description": r["description"]} for r in RESOURCES],
        "prompts": PROMPTS,
    }


def tool_echo(input_data: Dict[str, Any]) -> Dict[str, Any]:
    return {"output": {"text": input_data.get("text", "")}}


def tool_add(input_data: Dict[str, Any]) -> Dict[str, Any]:
    a = input_data.get("a", 0)
    b = input_data.get("b", 0)
    return {"output": {"sum": a + b}}

from src import core


def test_get_catalog_contains_tools_and_prompts():
    catalog = core.get_catalog()
    assert "tools" in catalog
    assert "resources" in catalog
    assert "prompts" in catalog
    assert any(t["name"] == "echo" for t in catalog["tools"])


def test_tool_echo_implementation():
    out = core.tool_echo({"text": "hi"})
    assert out == {"output": {"text": "hi"}}


def test_tool_add_implementation():
    out = core.tool_add({"a": 2, "b": 5})
    assert out == {"output": {"sum": 7}}

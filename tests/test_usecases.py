from src import usecases


import pytest


@pytest.mark.asyncio
async def test_tools_list():
    res = await usecases.dispatch_method("tools/list", {})
    assert "tools" in res


@pytest.mark.asyncio
async def test_tools_call_add_valid():
    res = await usecases.dispatch_method("tools/call", {"tool": "add", "input": {"a": 1, "b": 2}})
    assert res["output"]["sum"] == 3


@pytest.mark.asyncio
async def test_tools_call_invalid_tool():
    with pytest.raises(Exception):
        await usecases.dispatch_method("tools/call", {"tool": "not-a-tool", "input": {}})

import pytest
from fastapi.testclient import TestClient
from src.api import app


client = TestClient(app)


def test_capabilities_endpoint():
    r = client.get("/capabilities")
    assert r.status_code == 200
    data = r.json()
    assert "tools" in data and "prompts" in data


def test_well_known_mcp():
    r = client.get("/.well-known/mcp.json")
    assert r.status_code == 200
    data = r.json()
    assert "mcp" in data
    assert "catalog" in data["mcp"]
    assert "title" in data["mcp"]
    assert "server_id" in data["mcp"]
    assert "contact" in data["mcp"]
    assert "capabilities_url" in data["mcp"]
    assert "tools_url" in data["mcp"]

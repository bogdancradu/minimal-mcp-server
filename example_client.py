import os
import time
import requests

BASE_URL = os.environ.get("MCP_BASE_URL", "http://127.0.0.1:8000")
RPC_URL = f"{BASE_URL}/mcp"
CAPABILITIES_URL = f"{BASE_URL}/capabilities"


def call_mcp(method, params=None, id=1):
    payload = {"jsonrpc": "2.0", "id": id, "method": method}
    if params is not None:
        payload["params"] = params
    r = requests.post(RPC_URL, json=payload, timeout=5)
    return r.json()


def wait_for_server(timeout=5):
    start = time.time()
    while time.time() - start < timeout:
        try:
            r = requests.post(
                RPC_URL, json={"jsonrpc": "2.0", "id": 0, "method": "tools/list"}, timeout=1)
            if r.status_code == 200:
                return True
        except Exception:
            time.sleep(0.3)
    return False


if __name__ == "__main__":
    print("Waiting for server...")
    if not wait_for_server(10):
        print("Server not reachable")
        raise SystemExit(1)

    print("Listing tools:")
    print(call_mcp("tools/list"))

    print("Fetching /capabilities:")
    try:
        r = requests.get(CAPABILITIES_URL, timeout=5)
        print(r.json())
    except Exception as e:
        print("Capabilities request failed:", e)

    print("Calling echo tool:")
    print(call_mcp("tools/call", {"tool": "echo",
          "input": {"text": "hello world"}}, id=2))

    print("Calling add tool:")
    print(call_mcp("tools/call", {"tool": "add",
          "input": {"a": 3, "b": 4}}, id=3))

    print("Listing resources:")
    print(call_mcp("resources/list", id=4))

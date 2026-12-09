"""SIPmind REST API from Python (standard library only).

Usage:  SIPMIND_API_KEY=sk-tenant-... python3 python_example.py
"""

import json
import os
import urllib.request

BASE = "https://sipmind.net/api/v1"
KEY = os.environ["SIPMIND_API_KEY"]


def call(method: str, path: str, body: dict | None = None) -> dict:
    req = urllib.request.Request(
        BASE + path,
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


if __name__ == "__main__":
    calls = call("GET", "/calls?limit=5")
    print("Latest calls:", json.dumps(calls, indent=2)[:1500])

    reply = call("POST", "/agent/test", {"message": "Can I book for tomorrow morning?"})
    print("Agent answers:", json.dumps(reply, indent=2)[:1500])

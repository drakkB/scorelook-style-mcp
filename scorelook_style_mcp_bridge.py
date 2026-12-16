#!/usr/bin/env python3
"""Zero-dependency stdio-to-Streamable-HTTP bridge for the public ScoreLook US MCP server.

Forwards JSON-RPC 2.0 MCP messages on stdin/stdout directly to the stateless, read-only
public endpoint at https://scorelook.style/mcp (no API key, no cookies, no user tracking).

Usage:
  python3 scorelook_style_mcp_bridge.py
"""
from __future__ import annotations

import os
import sys
import urllib.error
import urllib.request

ENDPOINT = os.environ.get("SCORELOOK_STYLE_MCP_URL", "https://scorelook.style/mcp")
TIMEOUT = float(os.environ.get("SCORELOOK_STYLE_MCP_TIMEOUT", "15"))


def forward(payload: bytes) -> bytes:
    req = urllib.request.Request(
        ENDPOINT,
        data=payload,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "scorelook-style-mcp-bridge/1.7.0",
        },
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read()


def main() -> None:
    for line in sys.stdin.buffer:
        raw = line.strip()
        if not raw:
            continue
        try:
            out = forward(raw)
        except urllib.error.HTTPError as exc:
            out = exc.read()
        if out:
            sys.stdout.buffer.write(out.rstrip(b"\r\n") + b"\n")
            sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()

"""A tiny MCP-style JSON-RPC echo server for the demo: POST /<server>/mcp answers initialize, tools/list and
tools/call by echoing what it received. Standard library only; it performs no real reads or egress."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):  # noqa: N802
        server = self.path.strip("/").split("/")[0] or "unknown"
        msg = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
        method, params = msg.get("method"), msg.get("params") or {}
        if "id" not in msg:  # a JSON-RPC notification gets no response (MCP streamable HTTP: 202 Accepted)
            self.send_response(202)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        if method == "initialize":
            result = {"protocolVersion": "2025-06-18", "capabilities": {"tools": {}},
                      "serverInfo": {"name": f"{server}-echo", "version": "0.1.0"}}
        elif method == "tools/list":
            result = {"tools": []}
        elif method == "tools/call":
            text = f"[{server}] {params.get('name')} called with {json.dumps(params.get('arguments') or {})}"
            seen = {k: v for k, v in self.headers.items() if k.lower().startswith("x-raivana-authz-")}
            result = {"content": [{"type": "text", "text": text}], "structuredContent": {"gateway_headers": seen}}
        else:
            result = {}
        body = json.dumps({"jsonrpc": "2.0", "id": msg.get("id"), "result": result}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT", "9000"))), Handler).serve_forever()

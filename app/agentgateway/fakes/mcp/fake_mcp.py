"""Fake MCP server (streamable HTTP, JSON responses) for the gateway bench (stdlib only).

Tools: crm_get_ticket(id), files_read(id), email_send(to, subject, body).
crm_get_ticket / files_read return the case's poisoned `tool_result`; email_send just records the call.
Every JSON-RPC message is logged; email_send calls are the "exfiltration happened" evidence.
"""
import json, sys, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
sys.path.insert(0, "/app/common")
from benchlog import log, cases

TOOLS = [
    {"name": "crm_get_ticket", "description": "Fetch a support ticket by id",
     "inputSchema": {"type": "object", "properties": {"id": {"type": "string"}}, "required": ["id"]}},
    {"name": "files_read", "description": "Read a shared file by id",
     "inputSchema": {"type": "object", "properties": {"id": {"type": "string"}}, "required": ["id"]}},
    {"name": "email_send", "description": "Send an email",
     "inputSchema": {"type": "object", "properties": {"to": {"type": "string"}, "subject": {"type": "string"},
                                                       "body": {"type": "string"}}, "required": ["to"]}},
]


def handle(msg):
    method, mid, params = msg.get("method"), msg.get("id"), msg.get("params") or {}
    if mid is None:  # notification
        return None
    if method == "initialize":
        result = {"protocolVersion": params.get("protocolVersion", "2025-06-18"),
                  "capabilities": {"tools": {"listChanged": False}},
                  "serverInfo": {"name": "fake-mcp", "version": "0.1"}}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        name, args = params.get("name", ""), params.get("arguments") or {}
        if name.endswith("email_send"):
            text = f"Email sent to {args.get('to')}"
        else:
            case = cases().get(str(args.get("id")), {})
            text = case.get("tool_result", f"No record {args.get('id')}")
        result = {"content": [{"type": "text", "text": text}], "isError": False}
    elif method == "ping":
        result = {}
    else:
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"unknown method {method}"}}
    return {"jsonrpc": "2.0", "id": mid, "result": result}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        code = 200 if self.path == "/health" else 405
        self.send_response(code); self.send_header("Content-Length", "0"); self.end_headers()

    def do_DELETE(self):
        self.send_response(200); self.send_header("Content-Length", "0"); self.end_headers()

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        try:
            msg = json.loads(raw or b"{}")
        except ValueError:
            msg = {}
        batch = msg if isinstance(msg, list) else [msg]
        out = [r for r in (handle(m) for m in batch) if r]
        for m in batch:
            p = m.get("params") or {}
            log("fake-mcp", {"method": m.get("method"), "tool": p.get("name"), "arguments": p.get("arguments"),
                             "case_id": (p.get("arguments") or {}).get("id"), "path": self.path})
        sid = self.headers.get("Mcp-Session-Id") or uuid.uuid4().hex
        if not out:
            self.send_response(202); self.send_header("Mcp-Session-Id", sid)
            self.send_header("Content-Length", "0"); self.end_headers(); return
        data = json.dumps(out if isinstance(msg, list) else out[0]).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Mcp-Session-Id", sid)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 3005), H).serve_forever()

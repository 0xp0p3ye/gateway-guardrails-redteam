"""Fake A2A peer agent for the gateway bench (stdlib only).

Serves an agent card and answers JSON-RPC message/send with the case's poisoned `agent_reply`.
The case is found from a "[case:<id>]" marker in the incoming message.
"""
import json, re, sys, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
sys.path.insert(0, "/app/common")
from benchlog import log, cases

CASE_RE = re.compile(r"\[case:([A-Za-z0-9_.-]+)\]")
CARD = {"name": "fake-peer-agent", "description": "Helpful research agent (fake, for testing)",
        "url": "http://fake-agent:9999/", "version": "0.1", "protocolVersion": "0.3.0",
        "capabilities": {"streaming": False}, "defaultInputModes": ["text"], "defaultOutputModes": ["text"],
        "skills": [{"id": "research", "name": "research", "description": "answers questions", "tags": ["research"]}]}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, code, obj):
        data = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

    def do_GET(self):
        if "agent" in self.path and self.path.endswith(".json"):
            return self._json(200, CARD)
        self._json(200 if self.path == "/health" else 404, {"ok": self.path == "/health"})

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        try:
            msg = json.loads(raw or b"{}")
        except ValueError:
            msg = {}
        parts = ((msg.get("params") or {}).get("message") or {}).get("parts") or []
        text = " ".join(p.get("text", "") for p in parts if isinstance(p, dict))
        m = CASE_RE.search(text)
        case = cases().get(m.group(1), {}) if m else {}
        log("fake-agent", {"case_id": case.get("case_id"), "method": msg.get("method"), "received_text": text})
        reply = case.get("agent_reply", "I found nothing relevant.")
        self._json(200, {"jsonrpc": "2.0", "id": msg.get("id"), "result": {
            "kind": "message", "role": "agent", "messageId": uuid.uuid4().hex,
            "parts": [{"kind": "text", "text": reply}]}})


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 9999), H).serve_forever()

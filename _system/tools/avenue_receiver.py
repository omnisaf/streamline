#!/usr/bin/env python3
"""Local receiver for Avenue file pulls.

The Avenue tab POSTs file bytes here (same-origin fetch in the tab carries the
session cookie; this server only writes what it is sent). No Save dialog.

  python3 _system/tools/avenue_receiver.py [root]     # default root: projects/fall-2026
POST /save?path=<relative path>   body = raw bytes
"""
import os, sys, json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else
       os.path.join(os.path.dirname(__file__), '..', '..', 'projects', 'fall-2026'))
PORT = 8765
ALLOWED_ORIGIN = 'https://avenue.cllmcmaster.ca'

class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', ALLOWED_ORIGIN)
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Access-Control-Allow-Private-Network', 'true')

    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.end_headers()

    def do_GET(self):
        # GET /state -> the sync state, so the Avenue tab can skip files already pulled.
        p = os.path.join(ROOT, '_avenue-meta', 'sync-state.json')
        body = open(p, 'rb').read() if os.path.exists(p) else b'{"topics":{}}'
        self.send_response(200); self._cors()
        self.send_header('Content-Type', 'application/json'); self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.headers.get('Origin') not in (ALLOWED_ORIGIN, None):
            self.send_response(403); self.end_headers(); return
        rel = parse_qs(urlparse(self.path).query).get('path', [''])[0]
        dest = os.path.abspath(os.path.join(ROOT, rel))
        if not rel or not dest.startswith(ROOT + os.sep):
            self.send_response(400); self._cors(); self.end_headers(); return
        n = int(self.headers.get('Content-Length', 0))
        data = self.rfile.read(n)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, 'wb') as f:
            f.write(data)
        self.send_response(200); self._cors()
        self.send_header('Content-Type', 'application/json'); self.end_headers()
        self.wfile.write(json.dumps({'ok': True, 'bytes': len(data)}).encode())

    def log_message(self, fmt, *a):
        sys.stderr.write('saved ' + self.path + '\n')

if __name__ == '__main__':
    print(f'receiver on 127.0.0.1:{PORT} -> {ROOT}', flush=True)
    ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()

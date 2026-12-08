#!/usr/bin/env python3
"""Serves the picture + content.json to the Samsung e-paper screen, and acknowledges the
screen's POST /content-transfer-progress callback. The screen only switches to the new
picture when that callback gets a 200 that echoes its own body back (per fayep/Joyous,
joyous-hub/samsung_content_transfer.go)."""
import http.server, os, sys
from functools import partial

WWW = '/opt/windy-sign/www'
PORT = int(os.environ.get('PORT') or (sys.argv[1] if len(sys.argv) > 1 else 8088))


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        n = int(self.headers.get('Content-Length') or 0)
        body = self.rfile.read(n) if n else b'{}'
        self.log_message('screen report on %s: %s', self.path, body.decode('utf-8', 'replace')[:300])
        if self.path.startswith('/content-transfer-progress'):
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_error(404)


http.server.ThreadingHTTPServer(('', PORT), partial(Handler, directory=WWW)).serve_forever()

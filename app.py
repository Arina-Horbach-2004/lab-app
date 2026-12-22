from http.server import BaseHTTPRequestHandler, HTTPServer
import json

VERSION_TEXT = "Hello from Argo CD, v2"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"message": VERSION_TEXT}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("0.0.0.0", 3000), Handler).serve_forever()

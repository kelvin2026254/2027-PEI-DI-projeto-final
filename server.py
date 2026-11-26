import http.server
import os

class MeuServidor(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.path = "/HTML/index.html"
        return super().do_GET()

os.chdir(os.path.dirname(os.path.abspath(__file__)))
http.server.HTTPServer(("0.0.0.0", 8000), MeuServidor).serve_forever()

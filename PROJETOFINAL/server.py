from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class MeuServidor(SimpleHTTPRequestHandler):
    def do_GET(self):
        caminhos = {
            "/": "/HTML/index.html",
            "/index.html": "/HTML/index.html",
            "/animais.html": "/HTML/animais.html",
            "/adocao.html": "/HTML/adocao.html"
        }

        caminho, separador, consulta = self.path.partition("?")
        if caminho in caminhos:
            self.path = caminhos[caminho]
            if separador:
                self.path += separador + consulta

        return super().do_GET()

handler = partial(MeuServidor, directory=str(ROOT))
server = ThreadingHTTPServer(("0.0.0.0", 8000), handler)
server.serve_forever()

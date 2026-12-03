# servidor.py
# Servidor local que liga o front (index.html) ao editor em Python.
# O navegador não executa Python, então ele conversa com este servidor.

import json
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

from editor import Editor

PORTA = 8000
editor = Editor()  # o mesmo editor do terminal, agora usado pelo navegador


def estado(resumo=None):
    """Monta a resposta que o navegador recebe depois de cada ação."""
    return {
        "texto": editor.texto,
        "versoes": editor.historico.percorrer(),  # da mais recente para a mais antiga
        "resumo": resumo,
    }


class Servidor(BaseHTTPRequestHandler):

    def responder(self, dados, codigo=200):
        corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        if self.path == "/estado":
            self.responder(estado())
        elif self.path in ("/", "/index.html"):
            with open("index.html", "rb") as arquivo:
                pagina = arquivo.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(pagina)))
            self.end_headers()
            self.wfile.write(pagina)
        else:
            self.responder({"erro": "não encontrado"}, 404)

    def do_POST(self):
        tamanho = int(self.headers.get("Content-Length", 0))
        dados = json.loads(self.rfile.read(tamanho) or "{}")

        if self.path == "/escrever":
            editor.escrever(dados.get("texto", ""))
            self.responder(estado())
        elif self.path == "/acrescentar":
            editor.acrescentar(dados.get("texto", ""))
            self.responder(estado())
        elif self.path == "/desfazer":
            resumo = editor.desfazer()  # None se a pilha estava vazia
            self.responder(estado(resumo))
        else:
            self.responder({"erro": "não encontrado"}, 404)

    def log_message(self, formato, *args):
        pass  # deixa o terminal limpo


if __name__ == "__main__":
    print(f"Abrindo http://localhost:{PORTA}  (Ctrl+C para encerrar)")
    webbrowser.open(f"http://localhost:{PORTA}")
    HTTPServer(("localhost", PORTA), Servidor).serve_forever()

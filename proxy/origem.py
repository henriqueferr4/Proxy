'''
Recebe a URL válidada em app.py e reliza a requisição com requests e GET
'''
from urllib.parse import urlparse

import requests

TEMPO_LIMITE_SEGUNDOS = 10


def url_valida(url):
    partes = urlparse(url)
    return partes.scheme in ["http", "https"] and partes.hostname is not None


def buscar(url):
    try:
        resposta_origem = requests.get(url, timeout=TEMPO_LIMITE_SEGUNDOS)
    except requests.exceptions.RequestException:
        # Se ocorrer alguma falha
        return None
    return {
        "status": resposta_origem.status_code,
        "headers": dict(resposta_origem.headers),
        "content_type": resposta_origem.headers.get("Content-Type", ""),
        "conteudo": resposta_origem.content,
    }

import json

CAMINHO_BLOQUEADOS = "config/blocked.json"
CAMINHO_PALAVRAS = "config/words.json"


def ler_json(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


def carregar_bloqueados():
    dados = ler_json(CAMINHO_BLOQUEADOS)
    return dados["bloqueados"]


def carregar_palavras():
    return ler_json(CAMINHO_PALAVRAS)

import json
from datetime import datetime

CAMINHO_LOG = "logs/log.json"


def registrar(url, acao):
    registro = {
        "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
        "url": url,
        "acao": acao,
    }
    # JSON de forma que cada acesso vira uma linha no arquivo de log
    with open(CAMINHO_LOG, "a", encoding="utf-8") as arquivo:
        arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")

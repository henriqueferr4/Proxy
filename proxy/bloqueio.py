'''
Extrai o hostname do link -> normaliza -> verifica se está na lista de bloqueados
'''
from urllib.parse import urlparse


def extrair_host(url):
    host = urlparse(url).hostname
    if host is None:
        return ""
    return host


def normalizar_dominio(dominio):
    dominio = dominio.strip().lower()
    if dominio.startswith("www."):
        dominio = dominio[4:]
    return dominio


def esta_bloqueado(host, lista_bloqueados):
    host = normalizar_dominio(host)
    for item in lista_bloqueados:
        dominio_bloqueado = normalizar_dominio(item)
        # Bloqueia o próprio domínio e qualquer subdomínio posterior ao principal
        if host == dominio_bloqueado or host.endswith("." + dominio_bloqueado):
            return True
    return False

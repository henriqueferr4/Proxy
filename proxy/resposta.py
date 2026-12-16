from flask import Response, render_template

# Headers que deixam de valer quando o proxy reenvia o conteúdo
HEADERS_REMOVIDOS = [
    "content-encoding",
    "content-length",
    "transfer-encoding",
    "connection",
    "date",
    "server",
]

MENSAGEM_URL_INVALIDA = "O endereço solicitado não é uma URL válida."
MENSAGEM_ORIGEM_FALHOU = (
    "Não foi possível acessar o site. "
)


def limpar_headers(headers):
    headers_limpos = {}
    for nome, valor in headers.items():
        if nome.lower() not in HEADERS_REMOVIDOS:
            headers_limpos[nome] = valor
    return headers_limpos


def pagina_bloqueio(url, host):
    html = render_template("bloqueado.html", url=url, host=host)
    return Response(html, status=403, mimetype="text/html")


def pagina_erro(url, mensagem, status):
    html = render_template("erro.html", url=url, mensagem=mensagem, status=status)
    return Response(html, status=status, mimetype="text/html")

from flask import Flask, request, Response

from proxy import bloqueio
from proxy import config
from proxy import filtro
from proxy import log
from proxy import origem
from proxy import resposta

app = Flask(__name__)


def montar_url_destino(caminho, query_string):
    url = caminho
    # Ajuste no número de barras para filtrar erros 
    if url.startswith("http:/") and not url.startswith("http://"):
        url = url.replace("http:/", "http://", 1)
    if url.startswith("https:/") and not url.startswith("https://"):
        url = url.replace("https:/", "https://", 1)
    # A query string (?q=...) não vem no parâmetro da rota
    if query_string != "":
        url = url + "?" + query_string
    return url


# A primeira rota cobre a raiz "/", que não casa com "/<path:caminho>"
@app.route("/", defaults={"caminho": ""})
@app.route("/<path:caminho>")
def tratar_requisicao(caminho):
    query_string = request.query_string.decode("utf-8")
    url_destino = montar_url_destino(caminho, query_string)

    if not origem.url_valida(url_destino):
        log.registrar(url_destino, "erro")
        return resposta.pagina_erro(url_destino, resposta.MENSAGEM_URL_INVALIDA, 400)

    host = bloqueio.extrair_host(url_destino)
    lista_bloqueados = config.carregar_bloqueados()
    if bloqueio.esta_bloqueado(host, lista_bloqueados):
        log.registrar(url_destino, "bloqueado")
        return resposta.pagina_bloqueio(url_destino, host)

    dados_origem = origem.buscar(url_destino)
    if dados_origem is None:
        log.registrar(url_destino, "erro")
        return resposta.pagina_erro(url_destino, resposta.MENSAGEM_ORIGEM_FALHOU, 502)

    conteudo = dados_origem["conteudo"]
    acao = "permitido"

    if filtro.eh_html(dados_origem["content_type"]):
        palavras = config.carregar_palavras()
        conteudo, total_trocas = filtro.filtrar_conteudo_html(conteudo, dados_origem["content_type"], palavras)
        if total_trocas > 0:
            acao = "filtrado"

    headers_limpos = resposta.limpar_headers(dados_origem["headers"])
    log.registrar(url_destino, acao)
    return Response(conteudo, status=dados_origem["status"], headers=headers_limpos)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

'''
Verifica se é html -> Decodifica em bytes -> Filtra as palavras e realiza a troca necessária pelas equivalentes
'''
import re


def eh_html(content_type):
    return content_type.strip().lower().startswith("text/html")


def extrair_charset(content_type):
    for parte in content_type.split(";"):
        parte = parte.strip().lower()
        if parte.startswith("charset="):
            return parte[len("charset="):].strip('"')
    return ""


def decodificar(conteudo, charset):
    if charset != "":
        try:
            return conteudo.decode(charset), charset
        except (LookupError, UnicodeDecodeError):
            pass
    try:
        return conteudo.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        # latin-1 aceita qualquer byte, então nunca falha
        return conteudo.decode("latin-1"), "latin-1"


def filtrar(html, palavras):
    total_trocas = 0
    for palavra, substituta in palavras.items():
        # \b = limite de palavra: troca "merda", mas não o "merda" dentro de "merdinha"
        padrao = r"\b" + re.escape(palavra) + r"\b"
        # No texto de substituição "\" tem significado especial para o re - duplicar anula isso
        substituta_segura = substituta.replace("\\", "\\\\")
        html, trocas = re.subn(padrao, substituta_segura, html, flags=re.IGNORECASE)
        total_trocas = total_trocas + trocas
    return html, total_trocas


def filtrar_conteudo_html(conteudo, content_type, palavras):
    charset = extrair_charset(content_type)
    html, encoding_usado = decodificar(conteudo, charset)
    html_filtrado, total_trocas = filtrar(html, palavras)
    # Caractere que não existe no encoding vira entidade HTML
    conteudo_filtrado = html_filtrado.encode(encoding_usado, errors="xmlcharrefreplace")
    return conteudo_filtrado, total_trocas

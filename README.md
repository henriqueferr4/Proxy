<<<<<<< HEAD
# Web Proxy com Controle de Conteúdo

Trabalho da disciplina Sistemas para Internet 2 (FURG).

Proxy HTTP feito em Python que fica entre o navegador e o site. Para cada requisição ele pode operar três funções:

- **Transparente:** busca a página e devolve sem alterar.
- **Bloqueio:** se o domínio estiver em `config/blocked.json`, mostra uma página de acesso bloqueado.
- **Filtro de palavrões:** se a página for HTML, troca as palavras de `config/words.json`, sem diferenciar maiúsculas e minúsculas.

Toda requisição é registrada em `logs/log.json` com data e hora, URL e ação.

## Arquitetura

![Arquitetura do proxy](arquitetura.png)

## Tecnologias

- **Python**
- **Flask:** recebe as requisições e monta as respostas.
- **requests:** busca as páginas nos sites de origem.


## Instalação

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Configuração

- `config/blocked.json`: lista de domínios bloqueados. Os subdomínios também são bloqueados.
- `config/words.json`: cada palavrão e a palavra que entra no lugar dele.

Os arquivos são lidos a cada requisição, então não precisa reiniciar o proxy depois de alterar.

## Como rodar

```bash
python app.py
```

O proxy sobe em `http://localhost:5000`. Para acessar um site, coloque o endereço completo depois da barra:

```
http://localhost:5000/http://example.com
```

## Testando

Em outro terminal, suba o site de teste:

```bash
python -m http.server 8765 --directory tests/site_teste
```

E acesse pelo proxy:

- `http://localhost:5000/http://localhost:8765/pagina_palavroes.html`: página com palavrões filtrados
- `http://localhost:5000/http://localhost:8765/pagina_limpa.html`: página que passa sem alteração
- `http://localhost:5000/http://bet365.com`: página de bloqueio

Depois confira os registros em `logs/log.json`.
=======
# Proxy
Trabalho realizado no âmbito da disciplina de Sistemas para Internet II - Desenvolvimento de um proxy para controle fre requisições e resposta entre cliente e sevidor. 
>>>>>>> 71f55069345ef23c1b2e5a54159becdd9beed26d

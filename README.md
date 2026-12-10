# incident-copilot-sandbox

Projeto cobaia do [incident-copilot](https://github.com/zanwalker-dev/incident-copilot). É uma
pequena biblioteca de cálculo de frete (`src/freight/`) com uma API FastAPI (`POST /quote`),
usada apenas para gerar falhas de CI sintéticas e reais no GitHub Actions, que o copiloto
tenta diagnosticar. Todo código e dado aqui é sintético.

## Aviso

A branch `main` mantém o CI verde. As branches `fail/*` quebram o CI **de propósito**
(lint, tipos, testes, dependências etc.). Não as corrija nem faça merge delas.

## Uso local

    uv venv --python 3.12 .venv && uv pip install -r requirements.txt
    ruff check . && mypy && FRETE_CURRENCY=BRL pytest -q

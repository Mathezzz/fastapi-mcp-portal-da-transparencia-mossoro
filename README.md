# Backend FastAPI - Conector Portal da Transparência de Mossoró/RN para Agentes de IA

Este backend atua como uma camada intermediária (conector no formato MCP manual / OpenAPI Tools) entre os dados de transparência pública da Prefeitura Municipal de Mossoró/RN e Harnesses de IA (LangChain, DP Agent, CrewAI, AutoGen, etc.).

A aplicação expõe seus endpoints com especificações estritas no `/openapi.json`, permitindo que agentes de Inteligência Artificial descubram, interpretem e executem ferramentas (tools) dinamicamente.

---

## 🚀 Funcionalidades Principais

- **AI-Friendly Native Tools**: Endpoints expostos com `operation_id` explícitos em snake_case (ex: `consultar_receitas_municipais`, `consultar_empenhos_despesas`).
- **Docstrings Orientadas a IA**: Instruções claras nas docstrings de cada rota indicando para o LLM exatamente quando e como chamar cada ferramenta.
- **Tipagem Forte com Pydantic**: Uso de `Field(description=...)` nos schemas de entrada e saída.
- **Módulo de Contexto Embutido**: Endpoints sob a tag `Contexto` retornando `text/markdown` com explicações de nomenclaturas orçamentárias (Empenho, Liquidação, Pagamento, Licitações) para injeção na janela de contexto da IA.
- **Cliente Integrado e Resiliente (`PortalClient`)**: Integração assíncrona com fallback estruturado para garantir pleno funcionamento mesmo durante indisponibilidades externas.

---

## 📁 Estrutura do Projeto

```text
transparencia-mossoro-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py                  # Inicialização, middlewares e registro de rotas
│   │
│   ├── routers/                 # Domínios de endpoints (expostos ao LLM e Front-end)
│   │   ├── __init__.py
│   │   ├── receitas.py          # Consultas de Arrecadação e Receitas
│   │   ├── despesas.py          # Consultas de Empenhos, Liquidações e Pagamentos
│   │   ├── licitacoes.py        # Processos Licitatórios e Editais
│   │   └── contexto.py          # Endpoints de explicação em texto/markdown para o LLM
│   │
│   ├── schemas/                 # Modelos Pydantic (Input/Output estritamente tipados)
│   │   ├── __init__.py
│   │   ├── receitas_schema.py
│   │   ├── despesas_schema.py
│   │   └── licitacoes_schema.py
│   │
│   └── services/                # Camada de integração HTTP com o Portal de Mossoró
│       ├── __init__.py
│       └── portal_client.py     # Cliente HTTP (httpx) com fallback resiliente
│
├── tests/
│   ├── __init__.py
│   └── test_api.py              # Suíte de testes unitários e de integração
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Como Executar

### 1. Instalar as Dependências

```bash
pip install -r requirements.txt
```

### 2. Rodar o Servidor FastAPI

```bash
uvicorn app.main:app --reload --port 8000
```

Acesse no navegador:
- **Documentação Interativa (Swagger UI)**: `http://localhost:8000/docs`
- **Especificação OpenAPI para o Agente de IA**: `http://localhost:8000/openapi.json`

---

## 🤖 Integração com Agentes de IA (Harness / DP Agent / LangChain)

Para integrar este backend a um agente de IA:

1. **Configuração de Tools via OpenAPI**:
   Passe a URL da especificação OpenAPI para o seu Agent Harness:
   ```text
   http://localhost:8000/openapi.json
   ```

2. **Mapeamento de Tools**:
   O Harness interpretará automaticamente os seguintes `operation_id` como ferramentas executáveis:
   - `consultar_receitas_municipais`: Consulta receitas e arrecadações por ano, mês e categoria.
   - `consultar_empenhos_despesas`: Consulta despesas, empenhos, órgãos e credores/fornecedores.
   - `listar_processos_licitatorios`: Lista processos licitatórios, editais e modalidades.
   - `obter_contexto_termos_orcamentarios`: Retorna o glossário e contexto orçamentário em Markdown.

---

## 🧪 Executando os Testes

Para rodar a suíte de testes automatizada:

```bash
pytest -v
```

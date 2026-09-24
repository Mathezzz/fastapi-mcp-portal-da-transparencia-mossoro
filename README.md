# Portal da Transparência de Mossoró/RN - Conectores de IA (FastAPI OpenAPI vs Servidor Nativo MCP)

Este repositório contém duas implementações independentes em Python que permitem integrar dados públicos da Prefeitura Municipal de Mossoró/RN e da Câmara Municipal a Agentes de Inteligência Artificial:

---

## 📂 Estrutura do Repositório

```text
fastapi-mcp-portal-da-transparencia-mossoro/
│
├── fastapi_connector/        # Abordagem 1: Backend FastAPI REST com ferramentas via OpenAPI (/openapi.json)
│   ├── app/
│   ├── tests/
│   ├── requirements.txt
│   └── README.md
│
├── mcp_server/               # Abordagem 2: Servidor MCP Nativo usando o SDK oficial FastMCP Python
│   ├── server.py
│   ├── services/
│   ├── tests/
│   ├── requirements.txt
│   └── README.md
│
└── README.md                 # Guia comparativo e instrução de uso
```

---

## 🥊 Comparativo entre as Abordagens

| Característica | 1. FastAPI Connector (`fastapi_connector/`) | 2. Servidor MCP Nativo (`mcp_server/`) |
| :--- | :--- | :--- |
| **Tecnologia** | FastAPI + Uvicorn | SDK Oficial Anthropic `mcp.server.fastmcp.FastMCP` |
| **Formato de Descoberta** | Especificação REST `/openapi.json` | Protocolo MCP Nativo (`mcp.list_tools()`, `mcp.list_resources()`) |
| **Recursos de Contexto** | Endpoint `text/markdown` | `@mcp.resource("contexto://termos-orcamentarios")` |
| **Transporte** | HTTP / JSON REST | `stdio` (IDE / Claude Desktop / Cursor) ou `sse` |
| **Uso Indicado** | Agentes HTTP (DP Agent, LangChain HTTP Client) ou Frontends Web | Claude Desktop, Cursor, Agentes nativos com suporte MCP |

---

## 🚀 Como Testar e Executar

### 1. Testar a Abordagem 1 (FastAPI OpenAPI)
```bash
cd fastapi_connector
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
- Especificação OpenAPI: `http://localhost:8000/openapi.json`
- Documentação Swagger: `http://localhost:8000/docs`
- Testes: `python -m pytest -v` (18 testes)

### 2. Testar a Abordagem 2 (Servidor MCP Nativo)
```bash
cd mcp_server
pip install -r requirements.txt
python server.py
```
- Testes: `python -m pytest -v` (6 testes)
- Integração Claude Desktop: Adicione ao `claude_desktop_config.json`:
  ```json
  {
    "mcpServers": {
      "transparencia-mossoro": {
        "command": "python",
        "args": [
          "C:\\Users\\ander\\python\\fastapi-mcp-portal-da-transparencia-mossoro\\mcp_server\\server.py"
        ]
      }
    }
  }
  ```

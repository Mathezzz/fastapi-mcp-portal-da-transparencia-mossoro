# Deep Agent LangChain - Transparência Mossoró/RN

Este subprojeto implementa um **Deep Agent** usando a stack de **LangChain / Deep Agents** (`create_deep_agent`), capaz de descobrir e executar ferramentas de duas maneiras dinâmicas em tempo de execução:

1. **Modo MCP (`mcp_tools.py`)**: Conecta como cliente ao `mcp_server/server.py` via `langchain.mcp.MCPAdapter` (stdio) e descobre dinamicamente as ferramentas do servidor MCP.
2. **Modo FastAPI (`fastapi_tools.py`)**: Requer `http://localhost:8000/openapi.json` e constrói ferramentas LangChain a partir da especificación OpenAPI, sem rotas locais hardcoded.

A camada de raciocínio usa um modelo LLM configurable (`llm_config.py`), com **fallback automático** ao roteador determinístico por keywords caso o LLM não esteja disponível ou falhe.

---

## 🚀 Como Executar

### 1. Configurar o provedor LLM (`.env`)

Copie `.env.example` (na raiz do repositório) para `.env` e ajuste o provedor/modelo:

```bash
LLM_ENABLED=true
LLM_PROVIDER=opencode            # opencode | openrouter | openai | google_genai | ollama
LLM_MODEL=mimo-v2.6-flash-free   # (OpenCode Zen, gratuito)
LLM_API_KEY=sk-...               # ou deixe vazio e use OPENCODE_API_KEY do ambiente
```

| `LLM_PROVIDER` | `LLM_MODEL` (exemplo) | Variável de chave lida |
| :--- | :--- | :--- |
| `opencode` | `mimo-v2.6-flash-free` | `OPENCODE_API_KEY` / `LLM_API_KEY` |
| `openrouter` | `xiaomi/mimo-v2.6-flash` | `OPENROUTER_API_KEY` / `LLM_API_KEY` |
| `openai` | `gpt-4o-mini` | `OPENAI_API_KEY` / `LLM_API_KEY` |
| `google_genai` | `gemini-2.5-flash` | `GEMINI_API_KEY` / `GOOGLE_API_KEY` / `LLM_API_KEY` |
| `ollama` | `llama3.1` (local) | nenhuma (usa `LLM_BASE_URL`) |

**OpenCode Zen** usa o endpoint OpenAI-compatible `https://opencode.ai/zen/v1` e o modelo gratuito **`mimo-v2.6-flash-free`** (não requer cartão).

### 2. Executar o CLI único (`run.py`)

```bash
cd deep_agent

# Uma pergunta em um único modo (útil para testes manuais)
python run.py --mode mcp --question 1
python run.py --mode fastapi --prompt "Qual é a despesa total de 2024?"

# Consolidação MCP vs FastAPI com LLM-as-judge
python run.py --mode both --question 4

# Forçar fallback por keywords (sem LLM)
python run.py --mode mcp --question 1 --no-llm
```

O modo `both` executa a mesma pergunta nos dois modos, consolida ambos os resultados, mede o custo de contexto das tools e executa o **LLM-as-judge** (qualidade 1-5). Os resultados consolidados das execuções anteriores estão em [docs/evals/README.md](../docs/evals/README.md).

### 3. Requisitos

```bash
pip install -r requirements.txt                       # deep_agent
pip install -r ../fastapi_connector/requirements.txt   # server FastAPI (modo fastapi/both)
```

O servidor FastAPI é iniciado automaticamente em segundo plano no modo `fastapi`/`both` e encerrado ao final.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import (
    receitas_router,
    despesas_router,
    licitacoes_router,
    contratos_router,
    obras_router,
    sapl_router,
    contexto_router,
    utils_router,
)

app = FastAPI(
    title="API Conector Portal da Transparência de Mossoró/RN para Agentes de IA",
    description="""
    Esta aplicação atua como um conector inteligente (tipo MCP Manual / OpenAPI Tools) entre a API do 
    Portal da Transparência da Prefeitura Municipal de Mossoró/RN, o SAPL da Câmara Municipal e Harnesses de IA.

    O arquivo `/openapi.json` expõe cada rota como uma ferramenta executável para LLMs, utilizando `operation_id` explícitos.
    """,
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Configuração de CORS para permitir consumo amplo por agentes e frontends
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registro de todos os domínios (Routers)
app.include_router(receitas_router)
app.include_router(despesas_router)
app.include_router(licitacoes_router)
app.include_router(contratos_router)
app.include_router(obras_router)
app.include_router(sapl_router)
app.include_router(contexto_router)
app.include_router(utils_router)

@app.get("/", tags=["Status"])
def root():
    """Endpoint raiz para verificação de funcionamento do conector."""
    return {
        "status": "online",
        "nome": "Backend Conector Portal da Transparência de Mossoró/RN",
        "versao": "2.0.0",
        "documentacao_docs": "/docs",
        "especificacao_openapi_llm": "/openapi.json"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

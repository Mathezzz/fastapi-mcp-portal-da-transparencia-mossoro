# Backend FastAPI - Conector Portal da Transparência de Mossoró/RN para Agentes de IA

Este backend atua como uma camada intermediária completa (conector no formato MCP manual / OpenAPI Tools) entre os dados da Prefeitura Municipal de Mossoró/RN, o SAPL da Câmara Municipal e Harnesses de IA (LangChain, DP Agent, CrewAI, AutoGen, etc.).

A aplicação expõe seus endpoints com especificações estritas no `/openapi.json`, permitindo que agentes de Inteligência Artificial descubram, interpretem e executem ferramentas (tools) dinamicamente.

---

## 🚀 Ferramentas Expostas ao Agente de IA (`operation_id`)

Abaixo está a lista completa de ferramentas auto-descobertas via OpenAPI (`/openapi.json`):

### 💰 Receitas Municipais
- `consultar_receitas_municipais`: Consulta receitas orçamentárias por ano, mês e categoria econômica.
- `consultar_receita_detalhada`: Consulta por código tributário com demonstrativo mensal de arrecadação.
- `obter_analise_receita`: Relatório de Receita Bruta, Deduções Legais (ex: FUNDEB) e Receita Líquida.
- `obter_comparativo_receita_despesa`: Comparativo entre Receita Arrecadada e Despesa Paga (superávit ou déficit).

### 💸 Despesas Municipais
- `consultar_empenhos_despesas`: Consulta de empenhos, fornecedores, notas e histórico de gastos.
- `obter_analise_despesa`: Análise macro de valores empenhados, liquidados, pagos e restos a pagar.
- `obter_auditoria_despesa`: Auditoria analítica com identificação de anomalias (pendências de liquidação/pagamento).
- `obter_maiores_credores`: Ranking dos maiores fornecedores/credores por valor pago.
- `obter_despesa_por_funcao`: Gastos agrupados por função orçamentária (Saúde, Educação, Infraestrutura).
- `obter_despesa_por_secretaria`: Gastos agrupados por secretaria municipal.

### 📜 Licitações e Contratos
- `listar_processos_licitatorios`: Consulta processos licitatórios, editais e modalidades.
- `listar_contratos_municipais`: Consulta contratos administrativos, vigências, valores e aditivos.

### 🏗️ Obras Públicas
- `listar_obras_publicas`: Consulta obras públicas (status: Em execução, Concluída, Paralisada, percentual concluído e motivo de paralisação).

### 🏛️ Câmara Municipal (SAPL)
- `consultar_materias_sapl_vereadores`: Consulta matérias legislativas dos vereadores (indicações, requerimentos, projetos de lei).

### 🧠 Contexto e Utilitários
- `obter_contexto_termos_orcamentarios`: Retorna glossário e normas orçamentárias em Markdown.
- `obter_data_hora_atual`: Data e hora atuais no fuso horário `America/Sao_Paulo` (UTC-3).

---

## 📁 Estrutura do Projeto

```text
transparencia-mossoro-api/
│
├── app/
│   ├── main.py                  # Inicialização, CORS e registro de 8 routers
│   │
│   ├── routers/                 # Domínios expostos ao LLM e Front-end
│   │   ├── receitas.py          # Consultas, detalhes, análise e comparativo
│   │   ├── despesas.py          # Empenhos, análise, auditoria, credores, funções e secretarias
│   │   ├── licitacoes.py        # Processos Licitatórios e Editais
│   │   ├── contratos.py         # Contratos Administrativos
│   │   ├── obras.py             # Raspador e listagem de Obras Públicas
│   │   ├── sapl.py              # Integração com o SAPL da Câmara Municipal
│   │   ├── contexto.py          # Explicações orçamentárias em Markdown
│   │   └── utils.py             # Utilitário de Data/Hora
│   │
│   ├── schemas/                 # Modelos Pydantic (Input/Output estritamente tipados)
│   │   ├── receitas_schema.py
│   │   ├── despesas_schema.py
│   │   ├── licitacoes_schema.py
│   │   ├── contratos_schema.py
│   │   ├── obras_schema.py
│   │   └── sapl_schema.py
│   │
│   └── services/                # Camada de Integração HTTP e Raspagem
│       ├── portal_client.py     # Cliente e-Pública (Receitas, Despesas, Licitações, Contratos)
│       ├── obras_client.py      # Raspador da página de Obras da Prefeitura
│       └── sapl_client.py       # Cliente HTTP para o SAPL da Câmara
│
├── tests/
│   └── test_api.py              # Suíte de 18 testes unitários e de integração
│
├── requirements.txt
├── README.md
└── .gitignore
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

## 🧪 Executando os Testes

Para rodar a suíte de testes automatizada (18 testes):

```bash
pytest -v
```

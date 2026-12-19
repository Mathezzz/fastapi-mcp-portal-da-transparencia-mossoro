# Resultados de Avaliação (Evals): MCP Nativo vs FastAPI OpenAPI

Este documento consolida os resultados registrados das avaliações comparativas entre as duas abordagens de exposição de ferramentas para agentes de IA no Portal da Transparência de Mossoró/RN:

1. **MCP Nativo (`mcp_server/`)**: Descoberta dinâmica via `FastMCP` (`stdio`), com schemas compactos.
2. **FastAPI OpenAPI (`fastapi_connector/`)**: Descoberta dinâmica via `/openapi.json` + HTTP REST.

---

## ⚙️ Configuração da Execução (LLM + LLM-as-Judge)

- **Data das execuções:** 24/09/2026 (`runs/benchmark_q1_*.md` a `runs/benchmark_q15_*.md`)
- **Provedor / Modelo do Agente:** `openrouter` (`deepseek/deepseek-v4-flash`, `temperature=0`, `max_tokens=2048`)
- **LLM-as-Judge:** Habilitado (`deepseek/deepseek-v4-flash`)
- **Conjunto de Testes:** 15 perguntas do *golden set* (`deep_agent/test_questions.py`)

---

## 📊 Custo de Contexto das Ferramentas (Prompt do Modelo)

| Abordagem | # Tools | Caracteres do Schema | Tokens Estimados | Diferença |
| :--- | :---: | :---: | :---: | :--- |
| **MCP Nativo** | 16 | 2.889 | ~726 | **-42,2% tokens** |
| **FastAPI OpenAPI** | 17 | 5.011 | ~1.257 | Baseline REST |

> **Observação:** O protocolo MCP Nativo envia schemas mais enxutos para a janela de contexto do LLM, reduzindo o consumo de tokens de entrada em todas as chamadas.

---

## 📋 Tabela Consolidada por Pergunta (Golden Set)

| ID | Tool Esperada (Golden Set) | Acerto MCP | Acerto FastAPI | Tempo MCP (s) | Tempo FastAPI (s) | Calls (MCP / FastAPI) | Tokens In/Out (MCP) | Tokens In/Out (FastAPI) | Relatório |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Q1** | `consultar_receitas_municipais` | ✅ | ✅ | 26.440 | 21.388 | 3 / 3 | 17.676 / 1.798 | 18.100 / 1.009 | [Q1](runs/benchmark_q1_20260924_205929.md) |
| **Q2** | `obter_analise_receita` | ✅ | ✅ | 6.851 | 8.656 | 2 / 2 | 8.342 / 583 | 11.505 / 598 | [Q2](runs/benchmark_q2_20260924_210000.md) |
| **Q3** | `obter_comparativo_receita_despesa` | ✅ | ✅ | 7.439 | 8.769 | 2 / 2 | 8.352 / 652 | 11.521 / 673 | [Q3](runs/benchmark_q3_20260924_210042.md) |
| **Q4** | `consultar_empenhos_despesas` | ✅ | ✅ | 7.522 | 8.514 | 2 / 2 | 8.346 / 533 | 11.558 / 546 | [Q4](runs/benchmark_q4_20260924_210131.md) |
| **Q5** | `consultar_empenhos_despesas` | ❌ | ❌ | 11.331 | 14.475 | 3 / 3 | 12.990 / 944 | 17.599 / 784 | [Q5](runs/benchmark_q5_20260924_210217.md) |
| **Q6** | `obter_auditoria_despesa` | ✅ | ✅ | 9.412 | 12.034 | 2 / 2 | 8.684 / 824 | 11.911 / 1.023 | [Q6](runs/benchmark_q6_20260924_210259.md) |
| **Q7** | `obter_maiores_credores` | ✅ | ❌ | 7.803 | 10.719 | 2 / 2 | 8.347 / 621 | 11.734 / 654 | [Q7](runs/benchmark_q7_20260924_210339.md) |
| **Q8** | `obter_despesa_por_funcao` | ❌ | ❌ | 9.642 | 12.429 | 3 / 3 | 12.816 / 761 | 17.662 / 749 | [Q8](runs/benchmark_q8_20260924_210429.md) |
| **Q9** | `obter_despesa_por_secretaria` | ❌ | ✅ | 11.160 | 10.095 | 3 / 2 | 13.732 / 992 | 11.485 / 530 | [Q9](runs/benchmark_q9_20260924_210517.md) |
| **Q10** | `listar_processos_licitatorios` | ❌ | ❌ | 48.467 | 58.836 | 5 / 4 | 23.931 / 1.334 | 24.836 / 1.536 | [Q10](runs/benchmark_q10_20260924_210725.md) |
| **Q11** | `listar_obras_publicas` | ❌ | ❌ | 61.194 | 27.244 | 4 / 2 | 19.350 / 1.752 | 11.740 / 851 | [Q11](runs/benchmark_q11_20260924_210929.md) |
| **Q12** | `listar_obras_publicas` | ✅ | ✅ | 25.869 | 47.466 | 2 / 2 | 8.666 / 807 | 28.515 / 1.561 | [Q12](runs/benchmark_q12_20260924_211114.md) |
| **Q13** | `consultar_materias_sapl_vereadores` | ❌ | ❌ | 24.682 | 39.058 | 3 / 3 | 12.951 / 684 | 17.898 / 780 | [Q13](runs/benchmark_q13_20260924_211231.md) |
| **Q14** | `obter_contexto_termos_orcamentarios` | ✅ | ✅ | 17.277 | 20.697 | 2 / 2 | 8.181 / 377 | 12.184 / 639 | [Q14](runs/benchmark_q14_20260924_211323.md) |
| **Q15** | `obter_data_hora_atual` | ✅ | ✅ | 9.964 | 10.025 | 2 / 2 | 8.161 / 223 | 11.382 / 201 | [Q15](runs/benchmark_q15_20260924_211357.md) |

---

## 🔍 Principais Achados

1. **Eficiência de Contexto (Tokens):**
   - O **MCP Nativo** consumiu consistentemente menos tokens de entrada em 13 das 15 perguntas (economia de ~42% no schema das ferramentas: 726 vs 1.257 tokens).
2. **Acurácia de Seleção de Ferramentas (Golden Set):**
   - Ambos os métodos obtiveram **9/15 (60%)** de acerto exato na ferramenta esperada pelo golden set (MCP acertou Q7 onde FastAPI errou; FastAPI acertou Q9 onde MCP errou).
3. **Latência:**
   - O **MCP Nativo** foi mais rápido na maioria das consultas (12 de 15 perguntas), com destaque para consultas diretas (ex.: Q2, Q3, Q4, Q6, Q7, Q12).
4. **Baseline Determinístico (sem LLM):**
   - Os resultados da execução determinística por keywords estão registrados em [baseline_deterministico.md](baseline_deterministico.md).

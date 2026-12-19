# Benchmark Comparativo: Deep Agent via MCP Nativo vs FastAPI OpenAPI

Relatório de avaliação gerado para análise por auditores e IAs.

---

## Tabela Resumo

| Data | ID | Pergunta | Ferramenta MCP | Ferramenta FastAPI | Tempo MCP (s) | Tempo FastAPI (s) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-09-24 17:23:10 | 1 | Qual o valor total arrecadado pela Prefeitura de Mossoró/... | consultar_receitas_municipais | consultar_receitas_municipais | 1.616 | 1.476 |
| 2026-09-24 17:23:12 | 2 | Apresente a análise de receita bruta, deduções do FUNDEB ... | obter_analise_receita | obter_analise_receita | 1.656 | 0.521 |
| 2026-09-24 17:23:15 | 3 | Qual o comparativo entre receitas arrecadadas e despesas ... | obter_comparativo_receita_despesa | obter_comparativo_receita_despesa | 1.625 | 0.531 |
| 2026-09-24 17:23:17 | 4 | Quais os empenhos e gastos com a distribuidora de medicam... | consultar_empenhos_despesas | consultar_empenhos_despesas | 1.596 | 0.526 |
| 2026-09-24 17:23:19 | 5 | Apresente a análise de execução de despesas municipais (e... | consultar_empenhos_despesas | consultar_empenhos_despesas | 1.666 | 0.525 |
| 2026-09-24 17:23:21 | 6 | Quais as principais anomalias ou inconsistências identifi... | obter_auditoria_despesa | obter_auditoria_despesa | 1.648 | 0.533 |
| 2026-09-24 17:23:23 | 7 | Quais são os maiores credores e fornecedores que mais rec... | obter_maiores_credores | obter_maiores_credores | 1.621 | 0.528 |
| 2026-09-24 17:23:25 | 8 | Quanto a Prefeitura de Mossoró/RN gastou em cada função o... | obter_despesa_por_funcao | obter_despesa_por_funcao | 1.626 | 0.519 |
| 2026-09-24 17:23:28 | 9 | Quanto cada secretaria municipal gastou em 2024? | obter_despesa_por_secretaria | obter_despesa_por_secretaria | 1.634 | 0.518 |
| 2026-09-24 17:23:30 | 10 | Quais são as licitações e editais de Pregão Eletrônico em... | listar_processos_licitatorios | listar_processos_licitatorios | 1.588 | 0.553 |
| 2026-09-24 17:23:33 | 11 | Quais contratos administrativos foram celebrados para obr... | listar_obras_publicas | listar_obras_publicas | 1.571 | 1.529 |
| 2026-09-24 17:23:36 | 12 | Qual a situação atual das obras públicas de Mossoró, incl... | listar_obras_publicas | listar_obras_publicas | 1.613 | 1.515 |
| 2026-09-24 17:23:39 | 13 | Quais indicações e matérias legislativas foram apresentad... | consultar_materias_sapl_vereadores | consultar_materias_sapl_vereadores | 1.583 | 1.215 |
| 2026-09-24 17:23:41 | 14 | Explique o que é Empenho, Liquidação e Pagamento segundo ... | obter_contexto_termos_orcamentarios | obter_contexto_termos_orcamentarios | 1.63 | 0.533 |
| 2026-09-24 17:23:43 | 15 | Qual é a data e hora atuais no fuso horário do Brasil par... | obter_data_hora_atual | obter_data_hora_atual | 1.611 | 0.518 |

---

## Detalhamento Completo das Respostas do Agente

### Pergunta 1: Qual o valor total arrecadado pela Prefeitura de Mossoró/RN em receitas municipais em 2024?

**Data da Avaliação:** 2026-09-24 17:23:10

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['consultar_receitas_municipais']` | **Tempo:** `1.616s`

([{'type': 'text', 'text': '{\n  "receitas": [\n    {\n      "exercicio": 2024,\n      "mes": 1,\n      "fonte_receita": "IPTU - Imposto Predial e Territorial Urbano",\n      "categoria_economica": "Receitas Correntes - Impostos, Taxas e Contribuições",\n      "valor_previsto": 15000000.0,\n      "valor_arrecadado": 14250000.5,\n      "unidade_gestora": "Secretaria Municipal de Finanças"\n    },\n    {\n      "exercicio": 2024,\n      "mes": 1,\n      "fonte_receita": "ISS - Imposto Sobre Serviços de Qualquer Natureza",\n      "categoria_economica": "Receitas Correntes - Impostos, Taxas e Contribuições",\n      "valor_previsto": 22000000.0,\n      "valor_arrecadado": 23100000.0,\n      "unidade_gestora": "Secretaria Municipal de Finanças"\n    },\n    {\n      "exercicio": 2024,\n      "mes": 1,\n      "fonte_receita": "FPM - Fundo de Participação dos Municípios",\n      "categoria_economica": "Transferências Correntes",\n      "valor_previsto": 35000000.0,\n      "valor_arrecadado": 36200000.8,\n      "unidade_gestora": "Prefeitura Municipal de Mossoró"\n    }\n  ]\n}', 'id': 'lc_6d257231-5841-4afd-9092-397afe26ce03'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['consultar_receitas_municipais']` | **Tempo:** `1.476s`

Dados oficiais obtidos via ferramenta `consultar_receitas_municipais`:
```json
[
  {
    "exercicio": 2024,
    "mes": 1,
    "fonte_receita": "IPTU - Imposto Predial e Territorial Urbano",
    "categoria_economica": "Receitas Correntes - Impostos, Taxas e Contribuições",
    "valor_previsto": 15000000.0,
    "valor_arrecadado": 14250000.5,
    "unidade_gestora": "Secretaria Municipal de Finanças"
  },
  {
    "exercicio": 2024,
    "mes": 1,
    "fonte_receita": "ISS - Imposto Sobre Serviços de Qualquer Natureza",
    "categoria_economica": "Receitas Correntes - Impostos, Taxas e Contribuições",
    "valor_previsto": 22000000.0,
    "valor_arrecadado": 23100000.0,
    "unidade_gestora": "Secretaria Municipal de Finanças"
  },
  {
    "exercicio": 2024,
    "mes": 1,
    "fonte_receita": "FPM - Fundo de Participação dos Municípios",
    "categoria_economica": "Transferências Correntes",
    "valor_previsto": 35000000.0,
    "valor_arrecadado": 36200000.8,
    "unidade_gestora": "Prefeitura Municipal de Mossoró"
  }
]
```

---

### Pergunta 2: Apresente a análise de receita bruta, deduções do FUNDEB e receita líquida municipal de 2024.

**Data da Avaliação:** 2026-09-24 17:23:12

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['obter_analise_receita']` | **Tempo:** `1.656s`

([{'type': 'text', 'text': '{\n  "periodo": {\n    "inicial": "01/2024",\n    "final": "12/2024"\n  },\n  "receita_bruta_total": 73550000.5,\n  "deducoes_totais": 7240000.16,\n  "receita_liquida_total": 66310000.34,\n  "contagem_registros": 128\n}', 'id': 'lc_aff79122-a9e9-4c2e-9b91-7756526235ec'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['obter_analise_receita']` | **Tempo:** `0.521s`

Dados oficiais obtidos via ferramenta `obter_analise_receita`:
```json
{
  "periodo": {
    "inicial": "01/2024",
    "final": "12/2024"
  },
  "receita_bruta_total": 73550000.5,
  "deducoes_totais": 7240000.16,
  "receita_liquida_total": 66310000.34,
  "contagem_registros": 128
}
```

---

### Pergunta 3: Qual o comparativo entre receitas arrecadadas e despesas pagas em 2024? O município teve superávit ou déficit?

**Data da Avaliação:** 2026-09-24 17:23:15

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['obter_comparativo_receita_despesa']` | **Tempo:** `1.625s`

([{'type': 'text', 'text': '{\n  "periodo": {\n    "inicial": "01/2024",\n    "final": "12/2024"\n  },\n  "receita_bruta": 73550000.5,\n  "receita_liquida": 66310000.34,\n  "despesa_empenhada": 1830000.0,\n  "despesa_paga": 1410000.0,\n  "saldo_do_periodo": 64900000.34,\n  "situacao": "superavit"\n}', 'id': 'lc_7c125065-fb50-4c47-8c9a-6a05f6c58711'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['obter_comparativo_receita_despesa']` | **Tempo:** `0.531s`

Dados oficiais obtidos via ferramenta `obter_comparativo_receita_despesa`:
```json
{
  "periodo": {
    "inicial": "01/2024",
    "final": "12/2024"
  },
  "receita_bruta": 73550000.5,
  "receita_liquida": 66310000.34,
  "despesa_empenhada": 1830000.0,
  "despesa_paga": 1410000.0,
  "saldo_do_periodo": 64900000.34,
  "situacao": "superavit"
}
```

---

### Pergunta 4: Quais os empenhos e gastos com a distribuidora de medicamentos MedHospitalar em 2024?

**Data da Avaliação:** 2026-09-24 17:23:17

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['consultar_empenhos_despesas']` | **Tempo:** `1.596s`

([{'type': 'text', 'text': '{\n  "empenhos": [\n    {\n      "numero_empenho": "2024/001042",\n      "exercicio": 2024,\n      "data_empenho": "2024-03-10",\n      "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",\n      "credor_documento": "12.345.678/0001-90",\n      "orgao": "Secretaria Municipal de Saúde",\n      "historico": "Aquisição de insumos hospitalares e medicamentos para as UBS de Mossoró",\n      "valor_empenhado": 450000.0,\n      "valor_liquidado": 450000.0,\n      "valor_pago": 380000.0\n    },\n    {\n      "numero_empenho": "2024/002155",\n      "exercicio": 2024,\n      "data_empenho": "2024-05-20",\n      "credor_nome": "Construtora Potiguar Eireli",\n      "credor_documento": "98.765.432/0001-10",\n      "orgao": "Secretaria Municipal de Infraestrutura",\n      "historico": "Serviços de pavimentação e recapeamento asfáltico em vias públicas",\n      "valor_empenhado": 1200000.0,\n      "valor_liquidado": 850000.0,\n      "valor_pago": 850000.0\n    }\n  ]\n}', 'id': 'lc_061dae83-c2e3-4c09-8e80-3b025dd4ec87'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['consultar_empenhos_despesas']` | **Tempo:** `0.526s`

Dados oficiais obtidos via ferramenta `consultar_empenhos_despesas`:
```json
[
  {
    "numero_empenho": "2024/001042",
    "exercicio": 2024,
    "data_empenho": "2024-03-10",
    "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",
    "credor_documento": "12.345.678/0001-90",
    "orgao": "Secretaria Municipal de Saúde",
    "historico": "Aquisição de insumos hospitalares e medicamentos para as UBS de Mossoró",
    "valor_empenhado": 450000.0,
    "valor_liquidado": 450000.0,
    "valor_pago": 380000.0
  },
  {
    "numero_empenho": "2024/002155",
    "exercicio": 2024,
    "data_empenho": "2024-05-20",
    "credor_nome": "Construtora Potiguar Eireli",
    "credor_documento": "98.765.432/0001-10",
    "orgao": "Secretaria Municipal de Infraestrutura",
    "historico": "Serviços de pavimentação e recapeamento asfáltico em vias públicas",
    "valor_empenhado": 1200000.0,
    "valor_liquidado": 850000.0,
    "valor_pago": 850000.0
  },
  {
    "numero_empenho": "2024/000512",
    "exercicio": 2024,
    "data_empenho": "2024-02-01",
    "credor_nome": "TechSoluções em Sistemas de Informação Ltda",
    "credor_documento": "45.678.910/0001-22",
    "orgao": "Secretaria Municipal de Gestão e Tecnologia",
    "historico": "Licenciamento de software e suporte técnico de TI",
    "valor_empenhado": 180000.0,
    "valor_liquidado": 180000.0,
    "valor_pago": 180000.0
  }
]
```

---

### Pergunta 5: Apresente a análise de execução de despesas municipais (empenhado vs pago vs restos a pagar).

**Data da Avaliação:** 2026-09-24 17:23:19

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['consultar_empenhos_despesas']` | **Tempo:** `1.666s`

([{'type': 'text', 'text': '{\n  "empenhos": [\n    {\n      "numero_empenho": "2024/001042",\n      "exercicio": 2024,\n      "data_empenho": "2024-03-10",\n      "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",\n      "credor_documento": "12.345.678/0001-90",\n      "orgao": "Secretaria Municipal de Saúde",\n      "historico": "Aquisição de insumos hospitalares e medicamentos para as UBS de Mossoró",\n      "valor_empenhado": 450000.0,\n      "valor_liquidado": 450000.0,\n      "valor_pago": 380000.0\n    },\n    {\n      "numero_empenho": "2024/002155",\n      "exercicio": 2024,\n      "data_empenho": "2024-05-20",\n      "credor_nome": "Construtora Potiguar Eireli",\n      "credor_documento": "98.765.432/0001-10",\n      "orgao": "Secretaria Municipal de Infraestrutura",\n      "historico": "Serviços de pavimentação e recapeamento asfáltico em vias públicas",\n      "valor_empenhado": 1200000.0,\n      "valor_liquidado": 850000.0,\n      "valor_pago": 850000.0\n    }\n  ]\n}', 'id': 'lc_b8783ba7-6466-4390-b4d8-b978477b3190'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['consultar_empenhos_despesas']` | **Tempo:** `0.525s`

Dados oficiais obtidos via ferramenta `consultar_empenhos_despesas`:
```json
[
  {
    "numero_empenho": "2024/001042",
    "exercicio": 2024,
    "data_empenho": "2024-03-10",
    "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",
    "credor_documento": "12.345.678/0001-90",
    "orgao": "Secretaria Municipal de Saúde",
    "historico": "Aquisição de insumos hospitalares e medicamentos para as UBS de Mossoró",
    "valor_empenhado": 450000.0,
    "valor_liquidado": 450000.0,
    "valor_pago": 380000.0
  },
  {
    "numero_empenho": "2024/002155",
    "exercicio": 2024,
    "data_empenho": "2024-05-20",
    "credor_nome": "Construtora Potiguar Eireli",
    "credor_documento": "98.765.432/0001-10",
    "orgao": "Secretaria Municipal de Infraestrutura",
    "historico": "Serviços de pavimentação e recapeamento asfáltico em vias públicas",
    "valor_empenhado": 1200000.0,
    "valor_liquidado": 850000.0,
    "valor_pago": 850000.0
  },
  {
    "numero_empenho": "2024/000512",
    "exercicio": 2024,
    "data_empenho": "2024-02-01",
    "credor_nome": "TechSoluções em Sistemas de Informação Ltda",
    "credor_documento": "45.678.910/0001-22",
    "orgao": "Secretaria Municipal de Gestão e Tecnologia",
    "historico": "Licenciamento de software e suporte técnico de TI",
    "valor_empenhado": 180000.0,
    "valor_liquidado": 180000.0,
    "valor_pago": 180000.0
  }
]
```

---

### Pergunta 6: Quais as principais anomalias ou inconsistências identificadas na auditoria de despesas de 2024?

**Data da Avaliação:** 2026-09-24 17:23:21

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['obter_auditoria_despesa']` | **Tempo:** `1.648s`

([{'type': 'text', 'text': '{\n  "periodo": {\n    "inicial": "01/2024",\n    "final": "12/2024"\n  },\n  "resumo_execucao": {\n    "periodo": {\n      "inicial": "01/2024",\n      "final": "12/2024"\n    },\n    "total_empenhado": 1830000.0,\n    "total_liquidado": 1480000.0,\n    "total_pago": 1410000.0,\n    "restos_a_pagar": 420000.0,\n    "por_secretaria": {\n      "Secretaria Municipal de Saúde": 380000.0,\n      "Secretaria Municipal de Infraestrutura": 850000.0,\n      "Secretaria Municipal de Gestão e Tecnologia": 180000.0\n    },\n    "por_funcao": {\n      "Saúde": 380000.0,\n      "Urbanismo e Infraestrutura": 850000.0,\n      "Administração e Tecnologia": 180000.0\n    }\n  },\n  "anomalias_encontradas": [\n    {\n      "tipo": "Empenho Com Pendência de Liquidação",\n      "descricao": "Empenho com valor empenhado superior ao liquidado.",\n      "numero_empenho": "2024/002155",\n      "credor_nome": "Construtora Potiguar Eireli",\n      "valor": 350000.0\n    }\n  ],\n  "maiores_credores": [\n    {\n      "credor_nome": "Construtora Potiguar Eireli",\n      "credor_documento": "98.765.432/0001-10",\n      "total_empenhado": 1200000.0,\n      "total_pago": 850000.0\n    },\n    {\n      "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",\n      "credor_documento": "12.345.678/0001-90",\n      "total_empenhado": 450000.0,\n      "total_pago": 380000.0\n    }\n  ]\n}', 'id': 'lc_87fe011b-f097-4d1e-8ab1-b7188c474856'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['obter_auditoria_despesa']` | **Tempo:** `0.533s`

Dados oficiais obtidos via ferramenta `obter_auditoria_despesa`:
```json
{
  "periodo": {
    "inicial": "01/2024",
    "final": "12/2024"
  },
  "resumo_execucao": {
    "periodo": {
      "inicial": "01/2024",
      "final": "12/2024"
    },
    "total_empenhado": 1830000.0,
    "total_liquidado": 1480000.0,
    "total_pago": 1410000.0,
    "restos_a_pagar": 420000.0,
    "por_secretaria": {
      "Secretaria Municipal de Saúde": 380000.0,
      "Secretaria Municipal de Infraestrutura": 850000.0,
      "Secretaria Municipal de Gestão e Tecnologia": 180000.0
    },
    "por_funcao": {
      "Saúde": 380000.0,
      "Urbanismo e Infraestrutura": 850000.0,
      "Administração e Tecnologia": 180000.0
    }
  },
  "anomalias_encontradas": [
    {
      "tipo": "Empenho Com Pendência de Liquidação",
      "descricao": "Empenho com valor empenhado superior ao valor liquidado e pago.",
      "numero_empenho": "2024/002155",
      "credor_nome": "Construtora Potiguar Eireli",
      "valor": 350000.0
    }
  ],
  "maiores_credores": [
    {
      "credor_nome": "Construtora Potiguar Eireli",
      "credor_documento": "98.765.432/0001-10",
      "total_empenhado": 1200000.0,
      "total_pago": 850000.0
    },
    {
      "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",
      "credor_documento": "12.345.678/0001-90",
      "total_empenhado": 450000.0,
      "total_pago": 380000.0
    },
    {
      "credor_nome": "TechSoluções em Sistemas de Informação Ltda",
      "credor_documento": "45.678.910/0001-22",
      "total_empenhado": 180000.0,
      "total_pago": 180000.0
    }
  ]
}
```

---

### Pergunta 7: Quais são os maiores credores e fornecedores que mais receberam recursos da Prefeitura em 2024?

**Data da Avaliação:** 2026-09-24 17:23:23

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['obter_maiores_credores']` | **Tempo:** `1.621s`

([{'type': 'text', 'text': '{\n  "maiores_credores": [\n    {\n      "credor_nome": "Construtora Potiguar Eireli",\n      "credor_documento": "98.765.432/0001-10",\n      "total_empenhado": 1200000.0,\n      "total_pago": 850000.0\n    },\n    {\n      "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",\n      "credor_documento": "12.345.678/0001-90",\n      "total_empenhado": 450000.0,\n      "total_pago": 380000.0\n    }\n  ]\n}', 'id': 'lc_59a2bab6-a6e5-4c3b-8bd3-474f8c494fff'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['obter_maiores_credores']` | **Tempo:** `0.528s`

Dados oficiais obtidos via ferramenta `obter_maiores_credores`:
```json
[
  {
    "credor_nome": "Construtora Potiguar Eireli",
    "credor_documento": "98.765.432/0001-10",
    "total_empenhado": 1200000.0,
    "total_pago": 850000.0
  },
  {
    "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",
    "credor_documento": "12.345.678/0001-90",
    "total_empenhado": 450000.0,
    "total_pago": 380000.0
  },
  {
    "credor_nome": "TechSoluções em Sistemas de Informação Ltda",
    "credor_documento": "45.678.910/0001-22",
    "total_empenhado": 180000.0,
    "total_pago": 180000.0
  }
]
```

---

### Pergunta 8: Quanto a Prefeitura de Mossoró/RN gastou em cada função orçamentária (ex: Saúde e Infraestrutura)?

**Data da Avaliação:** 2026-09-24 17:23:25

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['obter_despesa_por_funcao']` | **Tempo:** `1.626s`

([{'type': 'text', 'text': '{\n  "por_funcao": [\n    {\n      "grupo": "Urbanismo e Infraestrutura",\n      "total_empenhado": 1200000.0,\n      "total_pago": 850000.0\n    },\n    {\n      "grupo": "Saúde",\n      "total_empenhado": 450000.0,\n      "total_pago": 380000.0\n    }\n  ]\n}', 'id': 'lc_9bad8822-e149-4457-b017-aeb828f3edca'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['obter_despesa_por_funcao']` | **Tempo:** `0.519s`

Dados oficiais obtidos via ferramenta `obter_despesa_por_funcao`:
```json
[
  {
    "grupo": "Urbanismo e Infraestrutura",
    "total_empenhado": 1200000.0,
    "total_pago": 850000.0
  },
  {
    "grupo": "Saúde",
    "total_empenhado": 450000.0,
    "total_pago": 380000.0
  },
  {
    "grupo": "Administração e Tecnologia",
    "total_empenhado": 180000.0,
    "total_pago": 180000.0
  }
]
```

---

### Pergunta 9: Quanto cada secretaria municipal gastou em 2024?

**Data da Avaliação:** 2026-09-24 17:23:28

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['obter_despesa_por_secretaria']` | **Tempo:** `1.634s`

([{'type': 'text', 'text': '{\n  "por_secretaria": [\n    {\n      "grupo": "Secretaria Municipal de Infraestrutura",\n      "total_empenhado": 1200000.0,\n      "total_pago": 850000.0\n    },\n    {\n      "grupo": "Secretaria Municipal de Saúde",\n      "total_empenhado": 450000.0,\n      "total_pago": 380000.0\n    }\n  ]\n}', 'id': 'lc_7c5ff393-6bd5-41d1-98ab-e6c7ac2a537a'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['obter_despesa_por_secretaria']` | **Tempo:** `0.518s`

Dados oficiais obtidos via ferramenta `obter_despesa_por_secretaria`:
```json
[
  {
    "grupo": "Secretaria Municipal de Infraestrutura",
    "total_empenhado": 1200000.0,
    "total_pago": 850000.0
  },
  {
    "grupo": "Secretaria Municipal de Saúde",
    "total_empenhado": 450000.0,
    "total_pago": 380000.0
  },
  {
    "grupo": "Secretaria Municipal de Gestão e Tecnologia",
    "total_empenhado": 180000.0,
    "total_pago": 180000.0
  }
]
```

---

### Pergunta 10: Quais são as licitações e editais de Pregão Eletrônico em andamento ou homologadas?

**Data da Avaliação:** 2026-09-24 17:23:30

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['listar_processos_licitatorios']` | **Tempo:** `1.588s`

([{'type': 'text', 'text': '{\n  "licitacoes": [\n    {\n      "numero_processo": "PE 012/2024",\n      "exercicio": 2024,\n      "modalidade": "Pregão Eletrônico",\n      "objeto": "Registro de Preços para merenda escolar",\n      "status": "Homologada",\n      "data_abertura": "2024-02-20",\n      "valor_estimado": 3200000.0,\n      "orgao_requisitante": "Secretaria Municipal de Educação",\n      "link_edital": "https://prefeiturademossoro.com.br/transparencia/licitacoes/pe-012-2024"\n    }\n  ]\n}', 'id': 'lc_42a630c1-d5da-4f05-a660-e21204bd41a6'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['listar_processos_licitatorios']` | **Tempo:** `0.553s`

Dados oficiais obtidos via ferramenta `listar_processos_licitatorios`:
```json
[
  {
    "numero_processo": "PE 012/2024",
    "exercicio": 2024,
    "modalidade": "Pregão Eletrônico",
    "objeto": "Registro de Preços para aquisição de gêneros alimentícios da merenda escolar",
    "status": "Homologada",
    "data_abertura": "2024-02-20",
    "valor_estimado": 3200000.0,
    "orgao_requisitante": "Secretaria Municipal de Educação",
    "link_edital": "https://prefeiturademossoro.com.br/transparencia/licitacoes/pe-012-2024"
  },
  {
    "numero_processo": "CC 003/2024",
    "exercicio": 2024,
    "modalidade": "Concorrência",
    "objeto": "Reforma e ampliação da Estação das Artes Elizeu Ventania em Mossoró/RN",
    "status": "Em Andamento",
    "data_abertura": "2024-06-14",
    "valor_estimado": 5800000.0,
    "orgao_requisitante": "Secretaria Municipal de Infraestrutura",
    "link_edital": "https://prefeiturademossoro.com.br/transparencia/licitacoes/cc-003-2024"
  }
]
```

---

### Pergunta 11: Quais contratos administrativos foram celebrados para obras ou medicamentos em 2024?

**Data da Avaliação:** 2026-09-24 17:23:33

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['listar_obras_publicas']` | **Tempo:** `1.571s`

([{'type': 'text', 'text': '{\n  "total_obras": 1,\n  "resumo": {\n    "por_status": {\n      "Em execução": 1,\n      "Concluída": 1\n    },\n    "valor_total_contratado": 5800000.0,\n    "valor_total_pago": 3480000.0\n  },\n  "obras": [\n    {\n      "numero": "OB 014/2024",\n      "objeto": "Reforma, ampliação e modernização da Estação das Artes Elizeu Ventania",\n      "contratada": "Construtora Potiguar Eireli",\n      "numero_contrato": "CT 088/2024",\n      "status": "Em execução",\n      "data_inicio_os": "2024-03-15",\n      "data_fim_vigencia": "2024-12-20",\n      "valor_total_contratado": 5800000.0,\n      "valor_executado_pago": 3480000.0,\n      "percentual_executado": 60.0,\n      "disponibilizacao": "ATIVO",\n      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras/14/documentos"\n    }\n  ]\n}', 'id': 'lc_a0df8f9d-9885-4a2c-a9d4-c1cb6988cb65'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['listar_obras_publicas']` | **Tempo:** `1.529s`

Dados oficiais obtidos via ferramenta `listar_obras_publicas`:
```json
{
  "total_obras": 27,
  "resumo": {
    "por_status": {
      "Em execução": 27
    },
    "valor_total_contratado": 277343242.86,
    "valor_total_pago": 172786708.06
  },
  "obras": [
    {
      "numero": "1",
      "objeto": "Contratação de empresa especializada para Reforma da praça do Alto da Conceição, localizada na Avenida Alberto Maranhão, Bairro Alto da Conceição, município de Mossoró/RN, incluindo adaptações e limpeza final, nas condições estabelecidas no Projeto Básico.",
      "contratada": "R R CONSTRUCOES E SERVICOS LTDA",
      "numero_contrato": "31/2024",
      "status": "Em execução",
      "data_inicio_os": "18/09/2024",
      "data_fim_vigencia": "12/12/2026",
      "valor_total_contratado": 1157000.29,
      "valor_executado_pago": 1045002.47,
      "percentual_executado": 87.89,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "3",
      "objeto": "Construção da Escola Municipal do Liberdade, Rua Antônio Câmara, S/N, Planalto 13 de Maio, Zona Urbana, Mossoró/RN.",
      "contratada": "R R CONSTRUCOES E SERVICOS LTDA",
      "numero_contrato": "08/2024",
      "status": "Em execução",
      "data_inicio_os": "11/04/2024",
      "data_fim_vigencia": "22/10/2026",
      "valor_total_contratado": 2585869.82,
      "valor_executado_pago": 2241441.42,
      "percentual_executado": 86.68,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "5",
      "objeto": "Contratação de empresa especializada para Construção do Centro de Ensino, Tecnologia e Capacitação, localizado na Av. Rio Branco, S/N, Bairro Santo Antônio, Zona urbana, Mossoró/RN.",
      "contratada": "WSC - EMPREENDIMENTOS E CONSTRUCOES LTDA.",
      "numero_contrato": "08/2024",
      "status": "Em execução",
      "data_inicio_os": "16/05/2024",
      "data_fim_vigencia": "05/09/2026",
      "valor_total_contratado": 12912758.77,
      "valor_executado_pago": 10903605.02,
      "percentual_executado": 84.44,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "8",
      "objeto": "Contratação de empresa especializada para execução de obras de Pavimentação em Bloco Intertravado de Concreto (Bloquete), em vias localizadas no limite do Município de Mossoró/RN.",
      "contratada": "CONSTRUTORA LUIZ COSTA LTDA",
      "numero_contrato": "04/2024",
      "status": "Em execução",
      "data_inicio_os": "23/02/2024",
      "data_fim_vigencia": "31/01/2027",
      "valor_total_contratado": 58019284.89,
      "valor_executado_pago": 27555719.39,
      "percentual_executado": 47.49,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "9",
      "objeto": "Construção do Rodoanel Norte interligando a BR-304 e a BR-110 com a implantação de uma ponte classe 45 sobre o Rio Mossoró para melhoria da mobilidade urbana do Município de Mossoró/RN.",
      "contratada": "CONSTRUTORA LUIZ COSTA LTDA",
      "numero_contrato": "02/2024",
      "status": "Em execução",
      "data_inicio_os": "21/02/2024",
      "data_fim_vigencia": "30/07/2026",
      "valor_total_contratado": 81562994.27,
      "valor_executado_pago": 76737112.79,
      "percentual_executado": 94.08,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "11",
      "objeto": "Contratação de empresa especializada para Construção do Centro de Atenção Psicossial (CAPS) tipo II - Mariana Neuman, localizada na Rua Joaquim Nabuco S/N Alto da Conceição , Zona Urbana , Mossoró RN.",
      "contratada": "COPAGEL EMPREENDIMENTOS LTDA",
      "numero_contrato": "16/2023",
      "status": "Em execução",
      "data_inicio_os": "27/05/2024",
      "data_fim_vigencia": "30/06/2027",
      "valor_total_contratado": 2112194.2,
      "valor_executado_pago": 892262.18,
      "percentual_executado": 42.24,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "14",
      "objeto": "Contratação de empresa especializada para execução de obra do Sistema de Esgotamento sanitário bacia 01 - 02ª etapa, localizado em diversas ruas nos bairros Abolição, Santa Delmira, Santo Antônio, Barrocas e Nova Betânia, no perímetro urbano da cidade de Mossoró/RN.",
      "contratada": "VIPETRO CONSTRUCOES E MONTAGENS INDUSTRIAIS LTDA.",
      "numero_contrato": "08/2023",
      "status": "Em execução",
      "data_inicio_os": "11/08/2023",
      "data_fim_vigencia": "28/12/2026",
      "valor_total_contratado": 15548670.51,
      "valor_executado_pago": 7815840.21,
      "percentual_executado": 50.27,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "16",
      "objeto": "Contratação de empresa especializada na pavimentação asfáltica com CBUQ e drenagem pluvial na Rua Manoel Antônio do Bairro do Alto de São Manoel e capeamento asfáltico na Rua Benício Filho do Bairro Ilha de Santa Luzia, todas enquadradas no perímetro urbano do município de Mossoró/RN. (Benício Filho)",
      "contratada": "POLY CONSTRUCOES & EMPREENDIMENTOS LTDA",
      "numero_contrato": "05/2023",
      "status": "Em execução",
      "data_inicio_os": "10/10/2023",
      "data_fim_vigencia": "07/12/2026",
      "valor_total_contratado": 2030815.97,
      "valor_executado_pago": 627923.49,
      "percentual_executado": 30.92,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "20",
      "objeto": "Construção de Pavimentação poliédrica com paralelepípedo calcário e rejuntamento com emulsão asfáltica, em diversas ruas, avenidas e travessias dos bairros: Aeroporto, Barrocas, Belo Horizonte, Lagoa do Mato, Monsenhor Américo, Santa Delmira, Santo Antônio e Alto da Pelonha, todos enquadrados no perímetro urbano do município de Mossoró-RN, todos enquadrados no perímetro urbano do município de Mossoró-RN.",
      "contratada": "A & C CONSTRUÇÕES E SERVIÇOS EIRELI",
      "numero_contrato": "182/2021",
      "status": "Em execução",
      "data_inicio_os": "12/08/2021",
      "data_fim_vigencia": "12/08/2026",
      "valor_total_contratado": 10560345.83,
      "valor_executado_pago": 9893020.45,
      "percentual_executado": 93.68,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "21",
      "objeto": "Pavimentação poliédrica com paralelepípedo calcário e rejuntamento com emulsão asfáltica e construção de sistema de drenagem de água em diversas ruas, avenidas e travessias dos bairros, Rincão e Sumaré, todos enquadrados no perímetro urbano do município de Mossoró/RN.",
      "contratada": "A & C CONSTRUÇÕES E SERVIÇOS EIRELI",
      "numero_contrato": "179/2021",
      "status": "Em execução",
      "data_inicio_os": "06/08/2021",
      "data_fim_vigencia": "06/08/2026",
      "valor_total_contratado": 10374456.07,
      "valor_executado_pago": 8642570.63,
      "percentual_executado": 83.31,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "22",
      "objeto": "Contratação de empresa especializada para Reforma da Praça do Vingt Rosado, localizada na Avenida Inácio Pereira do Vale Neto, S/N, Bairro Rincão, Mossoró, Rio Grande do Norte, CEP: 59626-705, incluindo limpeza, nas condições estabelecidas no Projeto Básico.",
      "contratada": "INOVE EMPREENDIMENTOS E CONSTRUÇÕES LTDA",
      "numero_contrato": "13/2025",
      "status": "Em execução",
      "data_inicio_os": "19/08/2025",
      "data_fim_vigencia": "21/10/2026",
      "valor_total_contratado": 1890000.0,
      "valor_executado_pago": 1888437.36,
      "percentual_executado": 99.92,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "23",
      "objeto": "Contratação de empresa especializada para Pavimentação em diversas ruas do município de Mossoró/RN, bairro Bela Vista, incluindo limpeza.",
      "contratada": "WSC - EMPREENDIMENTOS E CONSTRUCOES LTDA.",
      "numero_contrato": "15/2025",
      "status": "Em execução",
      "data_inicio_os": "10/11/2025",
      "data_fim_vigencia": "23/08/2026",
      "valor_total_contratado": 9402768.93,
      "valor_executado_pago": 2179595.36,
      "percentual_executado": 23.18,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "24",
      "objeto": "Reforma e adequação de acessibilidade da Praça Senador Carlos Alberto de Souza e construção do Terminal de Ônibus, localizada na Av. Cunha da Mota, s/n, Centro, Mossoró/RN, incluindo adaptações e limpeza final.",
      "contratada": "COPAGEL EMPREENDIMENTOS LTDA",
      "numero_contrato": "08/2025",
      "status": "Em execução",
      "data_inicio_os": "10/06/2025",
      "data_fim_vigencia": "10/01/2027",
      "valor_total_contratado": 838504.8,
      "valor_executado_pago": 480335.89,
      "percentual_executado": 57.28,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "25",
      "objeto": "Contratação de empresa especializada para Construção da Cidade da Cultura, localizada na Avenida Rio Branco, s/n, Alto da Conceição, Mossoró/RN, incluindo limpeza final.",
      "contratada": "WSC - EMPREENDIMENTOS E CONSTRUCOES LTDA.",
      "numero_contrato": "12/2025",
      "status": "Em execução",
      "data_inicio_os": "28/05/2025",
      "data_fim_vigencia": "21/05/2027",
      "valor_total_contratado": 13945966.28,
      "valor_executado_pago": 3996176.6,
      "percentual_executado": 28.65,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "26",
      "objeto": "Contratação de Empresa especializada para Reforma e Adequação de acessibilidade da Praça dos Skates, Praça da Criança e a Praça Bento Praxedes, localizadas no bairro Centro do Município de Mossoró/RN, incluindo limpeza final.",
      "contratada": "HERTZ CONSTRUCOES E SERVICOS EIRELI",
      "numero_contrato": "10/2025",
      "status": "Em execução",
      "data_inicio_os": "29/04/2025",
      "data_fim_vigencia": "24/08/2026",
      "valor_total_contratado": 870000.0,
      "valor_executado_pago": 399227.42,
      "percentual_executado": 45.89,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "27",
      "objeto": "Contratação de Empresa especializada para Reforma da Praça Manoel Baêta e do seu Terminal de Ônibus, localizada na Rua Dr. Mário Negócio, Bairro Centro, município de Mossoró/RN, incluindo limpeza final, nas condições estabelecidas no Projeto Básico.",
      "contratada": "V. M. CONSTRUCOES E SERVICOS LTDA",
      "numero_contrato": "43/2024",
      "status": "Em execução",
      "data_inicio_os": "11/11/2024",
      "data_fim_vigencia": "21/10/2026",
      "valor_total_contratado": 230674.13,
      "valor_executado_pago": 168024.1,
      "percentual_executado": 72.84,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "28",
      "objeto": "Contratação de Construção da Unidade Básica De Saúde (UBS) Porte II - Novo PAC, localizada na Rua Marechal Hermes, S/N, bairro Paredões, município de Mossoró/RN, incluindo adaptações e limpeza final.",
      "contratada": "R R CONSTRUCOES E SERVICOS LTDA",
      "numero_contrato": "05/2025",
      "status": "Em execução",
      "data_inicio_os": "25/08/2025",
      "data_fim_vigencia": "09/09/2026",
      "valor_total_contratado": 2954796.88,
      "valor_executado_pago": 574425.75,
      "percentual_executado": 19.44,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "29",
      "objeto": "Construção da Unidade Básica de Saúde (UBS) Porte III - Novo PAC, localizada na Rua Souza Leão, S/N, Lagoa do Mato, em Mossoró, Rio Grande do Norte, CEP: 59604-350, incluindo limpeza.",
      "contratada": "IM ENGENHARIA LTDA",
      "numero_contrato": "07/2025",
      "status": "Em execução",
      "data_inicio_os": "26/08/2025",
      "data_fim_vigencia": "30/09/2026",
      "valor_total_contratado": 3980000.0,
      "valor_executado_pago": 1735104.45,
      "percentual_executado": 43.6,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "30",
      "objeto": "Contratação de Construção de um Centro de Referência de Assistência Social (CRAS) localizada na Rua Estirão do Equador, S/N, Abolição, Mossoró/RN",
      "contratada": "CONCREENG LTDA",
      "numero_contrato": "19/2025",
      "status": "Em execução",
      "data_inicio_os": "12/02/2026",
      "data_fim_vigencia": "29/08/2026",
      "valor_total_contratado": 1118008.83,
      "valor_executado_pago": 412447.32,
      "percentual_executado": 36.89,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "31",
      "objeto": "Contratação de Contratação de empresa especializada para Construção do Espaço Esportivo Comunitário (novo PAC), localizado na Avenida Carlos Jerônimo Xavier, S/N, Alto do Sumaré, município de Mossoró/RN, incluindo adaptações e limpeza final.",
      "contratada": "ROCHA ENGENHARIA LTDA",
      "numero_contrato": "20/2025",
      "status": "Em execução",
      "data_inicio_os": "12/02/2026",
      "data_fim_vigencia": "26/08/2026",
      "valor_total_contratado": 1628000.0,
      "valor_executado_pago": 58303.31,
      "percentual_executado": 3.58,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "63",
      "objeto": "Contratação de empresa especializada para construção, ampliação e recuperação do sistema de drenagem de águas pluviais, em diversas ruas da cidade de Mossoró/RN, incluindo ampliações, adaptações e limpeza final.",
      "contratada": "CONSTRUTORA PROEL LTDA",
      "numero_contrato": "17/2025",
      "status": "Em execução",
      "data_inicio_os": "01/03/2022",
      "data_fim_vigencia": "16/07/2027",
      "valor_total_contratado": 16148000.0,
      "valor_executado_pago": 2761550.94,
      "percentual_executado": 17.1,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "64",
      "objeto": "Contratação de empresa especializada para Ampliação, Conservação e Diagnóstico do Sistema de Drenagem Municipal.",
      "contratada": "GOLDMAN SOLUÇÕES EM SANEAMENTO LTDA",
      "numero_contrato": "09/2025",
      "status": "Em execução",
      "data_inicio_os": "01/03/2022",
      "data_fim_vigencia": "23/04/2027",
      "valor_total_contratado": 6910243.7,
      "valor_executado_pago": 991666.06,
      "percentual_executado": 14.35,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "65",
      "objeto": "Contratação de empresa especializada para execução de reforma e adequação para acessibilidade no Parque Ecológico Professor Maurício de Oliveira, localizado no Município de Mossoró/RN, incluindo adaptações e limpeza final.",
      "contratada": "ALVES E AQUINO SERVICOS ESPECIALIZADOS LTDA",
      "numero_contrato": "01/2025",
      "status": "Em execução",
      "data_inicio_os": "07/11/2025",
      "data_fim_vigencia": "07/12/2026",
      "valor_total_contratado": 508212.0,
      "valor_executado_pago": 46102.72,
      "percentual_executado": 9.07,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "66",
      "objeto": "Contratação de empresa do segmento de engenharia e arquitetura, para, sob demanda, prestar serviços de manutenção predial e reformas, além de demais serviços de natureza comum nos prédios públicos e em uso da Prefeitura de Mossoró/RN, com fornecimento de peças, equipamentos e mão de obra, por percentual de desconto na forma estabelecida em planilhas de serviços e insumos, descritos no SINAPI (Sistema Nacional de Pesquisa de Custos e Índices da Construção Civil).",
      "contratada": "EMKO CONSTRUTORA EIRELI",
      "numero_contrato": "17/2024",
      "status": "Em execução",
      "data_inicio_os": "13/02/2025",
      "data_fim_vigencia": "20/12/2026",
      "valor_total_contratado": 3013540.58,
      "valor_executado_pago": 1057305.08,
      "percentual_executado": 35.09,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "67",
      "objeto": "Contratação de empresa especializada na prestação de serviços de engenharia civil SOB DEMANDA, para atender as necessidades de serviços de Serviços de Reforma Total / Parcial / Revitalização / Adequação e Adaptações com ou sem alteração de layout e Ampliação, com fornecimento de mão-de-obra e material",
      "contratada": "EMKO CONSTRUTORA EIRELI",
      "numero_contrato": "46/2024",
      "status": "Em execução",
      "data_inicio_os": "19/11/2024",
      "data_fim_vigencia": "11/11/2026",
      "valor_total_contratado": 5329267.87,
      "valor_executado_pago": 2485460.74,
      "percentual_executado": 46.64,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "68",
      "objeto": "Contratação de empresa do segmento de engenharia e arquitetura, para, sob demanda, prestar serviços de manutenção predial e reformas, além de demais serviços de natureza comum nos prédios públicos e em uso da Secretaria Municipal de Mossoró/RN, com fornecimento de insumos, peças, equipamentos e mão de obra, por percentual de desconto na forma estabelecida em planilhas de serviços e insumos descritos no SINAPI.",
      "contratada": "EMKO CONSTRUTORA EIRELI",
      "numero_contrato": "01/2025",
      "status": "Em execução",
      "data_inicio_os": "14/12/2025",
      "data_fim_vigencia": "23/01/2027",
      "valor_total_contratado": 7431067.7,
      "valor_executado_pago": 5606155.04,
      "percentual_executado": 75.44,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "70",
      "objeto": "Contratação de empresa na área de construção civil para a RECUPERAÇÃO DE PAVIMENTAÇÃO ASFÁLTICA, conforme Projeto Básico",
      "contratada": "CONSTRUTORA LUIZ COSTA LTDA",
      "numero_contrato": "21/2023",
      "status": "Em execução",
      "data_inicio_os": "03/04/2024",
      "data_fim_vigencia": "22/07/2026",
      "valor_total_contratado": 4279800.54,
      "valor_executado_pago": 1591891.87,
      "percentual_executado": 37.2,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    }
  ]
}
```

---

### Pergunta 12: Qual a situação atual das obras públicas de Mossoró, incluindo obras em execução e paralisadas?

**Data da Avaliação:** 2026-09-24 17:23:36

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['listar_obras_publicas']` | **Tempo:** `1.613s`

([{'type': 'text', 'text': '{\n  "total_obras": 1,\n  "resumo": {\n    "por_status": {\n      "Em execução": 1,\n      "Concluída": 1\n    },\n    "valor_total_contratado": 5800000.0,\n    "valor_total_pago": 3480000.0\n  },\n  "obras": [\n    {\n      "numero": "OB 014/2024",\n      "objeto": "Reforma, ampliação e modernização da Estação das Artes Elizeu Ventania",\n      "contratada": "Construtora Potiguar Eireli",\n      "numero_contrato": "CT 088/2024",\n      "status": "Em execução",\n      "data_inicio_os": "2024-03-15",\n      "data_fim_vigencia": "2024-12-20",\n      "valor_total_contratado": 5800000.0,\n      "valor_executado_pago": 3480000.0,\n      "percentual_executado": 60.0,\n      "disponibilizacao": "ATIVO",\n      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras/14/documentos"\n    }\n  ]\n}', 'id': 'lc_3881f5d3-abd9-4eda-9ad1-cd1c17b14903'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['listar_obras_publicas']` | **Tempo:** `1.515s`

Dados oficiais obtidos via ferramenta `listar_obras_publicas`:
```json
{
  "total_obras": 27,
  "resumo": {
    "por_status": {
      "Em execução": 27
    },
    "valor_total_contratado": 277343242.86,
    "valor_total_pago": 172786708.06
  },
  "obras": [
    {
      "numero": "1",
      "objeto": "Contratação de empresa especializada para Reforma da praça do Alto da Conceição, localizada na Avenida Alberto Maranhão, Bairro Alto da Conceição, município de Mossoró/RN, incluindo adaptações e limpeza final, nas condições estabelecidas no Projeto Básico.",
      "contratada": "R R CONSTRUCOES E SERVICOS LTDA",
      "numero_contrato": "31/2024",
      "status": "Em execução",
      "data_inicio_os": "18/09/2024",
      "data_fim_vigencia": "12/12/2026",
      "valor_total_contratado": 1157000.29,
      "valor_executado_pago": 1045002.47,
      "percentual_executado": 87.89,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "3",
      "objeto": "Construção da Escola Municipal do Liberdade, Rua Antônio Câmara, S/N, Planalto 13 de Maio, Zona Urbana, Mossoró/RN.",
      "contratada": "R R CONSTRUCOES E SERVICOS LTDA",
      "numero_contrato": "08/2024",
      "status": "Em execução",
      "data_inicio_os": "11/04/2024",
      "data_fim_vigencia": "22/10/2026",
      "valor_total_contratado": 2585869.82,
      "valor_executado_pago": 2241441.42,
      "percentual_executado": 86.68,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "5",
      "objeto": "Contratação de empresa especializada para Construção do Centro de Ensino, Tecnologia e Capacitação, localizado na Av. Rio Branco, S/N, Bairro Santo Antônio, Zona urbana, Mossoró/RN.",
      "contratada": "WSC - EMPREENDIMENTOS E CONSTRUCOES LTDA.",
      "numero_contrato": "08/2024",
      "status": "Em execução",
      "data_inicio_os": "16/05/2024",
      "data_fim_vigencia": "05/09/2026",
      "valor_total_contratado": 12912758.77,
      "valor_executado_pago": 10903605.02,
      "percentual_executado": 84.44,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "8",
      "objeto": "Contratação de empresa especializada para execução de obras de Pavimentação em Bloco Intertravado de Concreto (Bloquete), em vias localizadas no limite do Município de Mossoró/RN.",
      "contratada": "CONSTRUTORA LUIZ COSTA LTDA",
      "numero_contrato": "04/2024",
      "status": "Em execução",
      "data_inicio_os": "23/02/2024",
      "data_fim_vigencia": "31/01/2027",
      "valor_total_contratado": 58019284.89,
      "valor_executado_pago": 27555719.39,
      "percentual_executado": 47.49,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "9",
      "objeto": "Construção do Rodoanel Norte interligando a BR-304 e a BR-110 com a implantação de uma ponte classe 45 sobre o Rio Mossoró para melhoria da mobilidade urbana do Município de Mossoró/RN.",
      "contratada": "CONSTRUTORA LUIZ COSTA LTDA",
      "numero_contrato": "02/2024",
      "status": "Em execução",
      "data_inicio_os": "21/02/2024",
      "data_fim_vigencia": "30/07/2026",
      "valor_total_contratado": 81562994.27,
      "valor_executado_pago": 76737112.79,
      "percentual_executado": 94.08,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "11",
      "objeto": "Contratação de empresa especializada para Construção do Centro de Atenção Psicossial (CAPS) tipo II - Mariana Neuman, localizada na Rua Joaquim Nabuco S/N Alto da Conceição , Zona Urbana , Mossoró RN.",
      "contratada": "COPAGEL EMPREENDIMENTOS LTDA",
      "numero_contrato": "16/2023",
      "status": "Em execução",
      "data_inicio_os": "27/05/2024",
      "data_fim_vigencia": "30/06/2027",
      "valor_total_contratado": 2112194.2,
      "valor_executado_pago": 892262.18,
      "percentual_executado": 42.24,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "14",
      "objeto": "Contratação de empresa especializada para execução de obra do Sistema de Esgotamento sanitário bacia 01 - 02ª etapa, localizado em diversas ruas nos bairros Abolição, Santa Delmira, Santo Antônio, Barrocas e Nova Betânia, no perímetro urbano da cidade de Mossoró/RN.",
      "contratada": "VIPETRO CONSTRUCOES E MONTAGENS INDUSTRIAIS LTDA.",
      "numero_contrato": "08/2023",
      "status": "Em execução",
      "data_inicio_os": "11/08/2023",
      "data_fim_vigencia": "28/12/2026",
      "valor_total_contratado": 15548670.51,
      "valor_executado_pago": 7815840.21,
      "percentual_executado": 50.27,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "16",
      "objeto": "Contratação de empresa especializada na pavimentação asfáltica com CBUQ e drenagem pluvial na Rua Manoel Antônio do Bairro do Alto de São Manoel e capeamento asfáltico na Rua Benício Filho do Bairro Ilha de Santa Luzia, todas enquadradas no perímetro urbano do município de Mossoró/RN. (Benício Filho)",
      "contratada": "POLY CONSTRUCOES & EMPREENDIMENTOS LTDA",
      "numero_contrato": "05/2023",
      "status": "Em execução",
      "data_inicio_os": "10/10/2023",
      "data_fim_vigencia": "07/12/2026",
      "valor_total_contratado": 2030815.97,
      "valor_executado_pago": 627923.49,
      "percentual_executado": 30.92,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "20",
      "objeto": "Construção de Pavimentação poliédrica com paralelepípedo calcário e rejuntamento com emulsão asfáltica, em diversas ruas, avenidas e travessias dos bairros: Aeroporto, Barrocas, Belo Horizonte, Lagoa do Mato, Monsenhor Américo, Santa Delmira, Santo Antônio e Alto da Pelonha, todos enquadrados no perímetro urbano do município de Mossoró-RN, todos enquadrados no perímetro urbano do município de Mossoró-RN.",
      "contratada": "A & C CONSTRUÇÕES E SERVIÇOS EIRELI",
      "numero_contrato": "182/2021",
      "status": "Em execução",
      "data_inicio_os": "12/08/2021",
      "data_fim_vigencia": "12/08/2026",
      "valor_total_contratado": 10560345.83,
      "valor_executado_pago": 9893020.45,
      "percentual_executado": 93.68,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "21",
      "objeto": "Pavimentação poliédrica com paralelepípedo calcário e rejuntamento com emulsão asfáltica e construção de sistema de drenagem de água em diversas ruas, avenidas e travessias dos bairros, Rincão e Sumaré, todos enquadrados no perímetro urbano do município de Mossoró/RN.",
      "contratada": "A & C CONSTRUÇÕES E SERVIÇOS EIRELI",
      "numero_contrato": "179/2021",
      "status": "Em execução",
      "data_inicio_os": "06/08/2021",
      "data_fim_vigencia": "06/08/2026",
      "valor_total_contratado": 10374456.07,
      "valor_executado_pago": 8642570.63,
      "percentual_executado": 83.31,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "22",
      "objeto": "Contratação de empresa especializada para Reforma da Praça do Vingt Rosado, localizada na Avenida Inácio Pereira do Vale Neto, S/N, Bairro Rincão, Mossoró, Rio Grande do Norte, CEP: 59626-705, incluindo limpeza, nas condições estabelecidas no Projeto Básico.",
      "contratada": "INOVE EMPREENDIMENTOS E CONSTRUÇÕES LTDA",
      "numero_contrato": "13/2025",
      "status": "Em execução",
      "data_inicio_os": "19/08/2025",
      "data_fim_vigencia": "21/10/2026",
      "valor_total_contratado": 1890000.0,
      "valor_executado_pago": 1888437.36,
      "percentual_executado": 99.92,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "23",
      "objeto": "Contratação de empresa especializada para Pavimentação em diversas ruas do município de Mossoró/RN, bairro Bela Vista, incluindo limpeza.",
      "contratada": "WSC - EMPREENDIMENTOS E CONSTRUCOES LTDA.",
      "numero_contrato": "15/2025",
      "status": "Em execução",
      "data_inicio_os": "10/11/2025",
      "data_fim_vigencia": "23/08/2026",
      "valor_total_contratado": 9402768.93,
      "valor_executado_pago": 2179595.36,
      "percentual_executado": 23.18,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "24",
      "objeto": "Reforma e adequação de acessibilidade da Praça Senador Carlos Alberto de Souza e construção do Terminal de Ônibus, localizada na Av. Cunha da Mota, s/n, Centro, Mossoró/RN, incluindo adaptações e limpeza final.",
      "contratada": "COPAGEL EMPREENDIMENTOS LTDA",
      "numero_contrato": "08/2025",
      "status": "Em execução",
      "data_inicio_os": "10/06/2025",
      "data_fim_vigencia": "10/01/2027",
      "valor_total_contratado": 838504.8,
      "valor_executado_pago": 480335.89,
      "percentual_executado": 57.28,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "25",
      "objeto": "Contratação de empresa especializada para Construção da Cidade da Cultura, localizada na Avenida Rio Branco, s/n, Alto da Conceição, Mossoró/RN, incluindo limpeza final.",
      "contratada": "WSC - EMPREENDIMENTOS E CONSTRUCOES LTDA.",
      "numero_contrato": "12/2025",
      "status": "Em execução",
      "data_inicio_os": "28/05/2025",
      "data_fim_vigencia": "21/05/2027",
      "valor_total_contratado": 13945966.28,
      "valor_executado_pago": 3996176.6,
      "percentual_executado": 28.65,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "26",
      "objeto": "Contratação de Empresa especializada para Reforma e Adequação de acessibilidade da Praça dos Skates, Praça da Criança e a Praça Bento Praxedes, localizadas no bairro Centro do Município de Mossoró/RN, incluindo limpeza final.",
      "contratada": "HERTZ CONSTRUCOES E SERVICOS EIRELI",
      "numero_contrato": "10/2025",
      "status": "Em execução",
      "data_inicio_os": "29/04/2025",
      "data_fim_vigencia": "24/08/2026",
      "valor_total_contratado": 870000.0,
      "valor_executado_pago": 399227.42,
      "percentual_executado": 45.89,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "27",
      "objeto": "Contratação de Empresa especializada para Reforma da Praça Manoel Baêta e do seu Terminal de Ônibus, localizada na Rua Dr. Mário Negócio, Bairro Centro, município de Mossoró/RN, incluindo limpeza final, nas condições estabelecidas no Projeto Básico.",
      "contratada": "V. M. CONSTRUCOES E SERVICOS LTDA",
      "numero_contrato": "43/2024",
      "status": "Em execução",
      "data_inicio_os": "11/11/2024",
      "data_fim_vigencia": "21/10/2026",
      "valor_total_contratado": 230674.13,
      "valor_executado_pago": 168024.1,
      "percentual_executado": 72.84,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "28",
      "objeto": "Contratação de Construção da Unidade Básica De Saúde (UBS) Porte II - Novo PAC, localizada na Rua Marechal Hermes, S/N, bairro Paredões, município de Mossoró/RN, incluindo adaptações e limpeza final.",
      "contratada": "R R CONSTRUCOES E SERVICOS LTDA",
      "numero_contrato": "05/2025",
      "status": "Em execução",
      "data_inicio_os": "25/08/2025",
      "data_fim_vigencia": "09/09/2026",
      "valor_total_contratado": 2954796.88,
      "valor_executado_pago": 574425.75,
      "percentual_executado": 19.44,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "29",
      "objeto": "Construção da Unidade Básica de Saúde (UBS) Porte III - Novo PAC, localizada na Rua Souza Leão, S/N, Lagoa do Mato, em Mossoró, Rio Grande do Norte, CEP: 59604-350, incluindo limpeza.",
      "contratada": "IM ENGENHARIA LTDA",
      "numero_contrato": "07/2025",
      "status": "Em execução",
      "data_inicio_os": "26/08/2025",
      "data_fim_vigencia": "30/09/2026",
      "valor_total_contratado": 3980000.0,
      "valor_executado_pago": 1735104.45,
      "percentual_executado": 43.6,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "30",
      "objeto": "Contratação de Construção de um Centro de Referência de Assistência Social (CRAS) localizada na Rua Estirão do Equador, S/N, Abolição, Mossoró/RN",
      "contratada": "CONCREENG LTDA",
      "numero_contrato": "19/2025",
      "status": "Em execução",
      "data_inicio_os": "12/02/2026",
      "data_fim_vigencia": "29/08/2026",
      "valor_total_contratado": 1118008.83,
      "valor_executado_pago": 412447.32,
      "percentual_executado": 36.89,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "31",
      "objeto": "Contratação de Contratação de empresa especializada para Construção do Espaço Esportivo Comunitário (novo PAC), localizado na Avenida Carlos Jerônimo Xavier, S/N, Alto do Sumaré, município de Mossoró/RN, incluindo adaptações e limpeza final.",
      "contratada": "ROCHA ENGENHARIA LTDA",
      "numero_contrato": "20/2025",
      "status": "Em execução",
      "data_inicio_os": "12/02/2026",
      "data_fim_vigencia": "26/08/2026",
      "valor_total_contratado": 1628000.0,
      "valor_executado_pago": 58303.31,
      "percentual_executado": 3.58,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "63",
      "objeto": "Contratação de empresa especializada para construção, ampliação e recuperação do sistema de drenagem de águas pluviais, em diversas ruas da cidade de Mossoró/RN, incluindo ampliações, adaptações e limpeza final.",
      "contratada": "CONSTRUTORA PROEL LTDA",
      "numero_contrato": "17/2025",
      "status": "Em execução",
      "data_inicio_os": "01/03/2022",
      "data_fim_vigencia": "16/07/2027",
      "valor_total_contratado": 16148000.0,
      "valor_executado_pago": 2761550.94,
      "percentual_executado": 17.1,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "64",
      "objeto": "Contratação de empresa especializada para Ampliação, Conservação e Diagnóstico do Sistema de Drenagem Municipal.",
      "contratada": "GOLDMAN SOLUÇÕES EM SANEAMENTO LTDA",
      "numero_contrato": "09/2025",
      "status": "Em execução",
      "data_inicio_os": "01/03/2022",
      "data_fim_vigencia": "23/04/2027",
      "valor_total_contratado": 6910243.7,
      "valor_executado_pago": 991666.06,
      "percentual_executado": 14.35,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "65",
      "objeto": "Contratação de empresa especializada para execução de reforma e adequação para acessibilidade no Parque Ecológico Professor Maurício de Oliveira, localizado no Município de Mossoró/RN, incluindo adaptações e limpeza final.",
      "contratada": "ALVES E AQUINO SERVICOS ESPECIALIZADOS LTDA",
      "numero_contrato": "01/2025",
      "status": "Em execução",
      "data_inicio_os": "07/11/2025",
      "data_fim_vigencia": "07/12/2026",
      "valor_total_contratado": 508212.0,
      "valor_executado_pago": 46102.72,
      "percentual_executado": 9.07,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "66",
      "objeto": "Contratação de empresa do segmento de engenharia e arquitetura, para, sob demanda, prestar serviços de manutenção predial e reformas, além de demais serviços de natureza comum nos prédios públicos e em uso da Prefeitura de Mossoró/RN, com fornecimento de peças, equipamentos e mão de obra, por percentual de desconto na forma estabelecida em planilhas de serviços e insumos, descritos no SINAPI (Sistema Nacional de Pesquisa de Custos e Índices da Construção Civil).",
      "contratada": "EMKO CONSTRUTORA EIRELI",
      "numero_contrato": "17/2024",
      "status": "Em execução",
      "data_inicio_os": "13/02/2025",
      "data_fim_vigencia": "20/12/2026",
      "valor_total_contratado": 3013540.58,
      "valor_executado_pago": 1057305.08,
      "percentual_executado": 35.09,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "67",
      "objeto": "Contratação de empresa especializada na prestação de serviços de engenharia civil SOB DEMANDA, para atender as necessidades de serviços de Serviços de Reforma Total / Parcial / Revitalização / Adequação e Adaptações com ou sem alteração de layout e Ampliação, com fornecimento de mão-de-obra e material",
      "contratada": "EMKO CONSTRUTORA EIRELI",
      "numero_contrato": "46/2024",
      "status": "Em execução",
      "data_inicio_os": "19/11/2024",
      "data_fim_vigencia": "11/11/2026",
      "valor_total_contratado": 5329267.87,
      "valor_executado_pago": 2485460.74,
      "percentual_executado": 46.64,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "68",
      "objeto": "Contratação de empresa do segmento de engenharia e arquitetura, para, sob demanda, prestar serviços de manutenção predial e reformas, além de demais serviços de natureza comum nos prédios públicos e em uso da Secretaria Municipal de Mossoró/RN, com fornecimento de insumos, peças, equipamentos e mão de obra, por percentual de desconto na forma estabelecida em planilhas de serviços e insumos descritos no SINAPI.",
      "contratada": "EMKO CONSTRUTORA EIRELI",
      "numero_contrato": "01/2025",
      "status": "Em execução",
      "data_inicio_os": "14/12/2025",
      "data_fim_vigencia": "23/01/2027",
      "valor_total_contratado": 7431067.7,
      "valor_executado_pago": 5606155.04,
      "percentual_executado": 75.44,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    },
    {
      "numero": "70",
      "objeto": "Contratação de empresa na área de construção civil para a RECUPERAÇÃO DE PAVIMENTAÇÃO ASFÁLTICA, conforme Projeto Básico",
      "contratada": "CONSTRUTORA LUIZ COSTA LTDA",
      "numero_contrato": "21/2023",
      "status": "Em execução",
      "data_inicio_os": "03/04/2024",
      "data_fim_vigencia": "22/07/2026",
      "valor_total_contratado": 4279800.54,
      "valor_executado_pago": 1591891.87,
      "percentual_executado": 37.2,
      "motivo_paralisacao": null,
      "responsavel_inexecucao": null,
      "disponibilizacao": "ATIVO",
      "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras"
    }
  ]
}
```

---

### Pergunta 13: Quais indicações e matérias legislativas foram apresentadas pelos vereadores no SAPL da Câmara Municipal?

**Data da Avaliação:** 2026-09-24 17:23:39

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['consultar_materias_sapl_vereadores']` | **Tempo:** `1.583s`

([{'type': 'text', 'text': '{\n  "periodo_inicial": "01/03/2024",\n  "periodo_final": "31/03/2024",\n  "tipo_materia": "TODOS",\n  "total": 2,\n  "por_vereador": {\n    "Vereador Isaac da Casca": 1,\n    "Vereadora Larissa Rosado": 1\n  },\n  "materias": [\n    {\n      "protocolo": "1045/2024",\n      "data": "01/03/2024",\n      "autor": "Vereador Isaac da Casca",\n      "tipo": "IND",\n      "numero": "452",\n      "ano": "2024",\n      "assunto": "Solicita a operação tapa-buracos na Av. Presidente Dutra"\n    },\n    {\n      "protocolo": "1048/2024",\n      "data": "01/03/2024",\n      "autor": "Vereadora Larissa Rosado",\n      "tipo": "REQ",\n      "numero": "128",\n      "ano": "2024",\n      "assunto": "Requer Audiência Pública sobre insumos de saúde"\n    }\n  ]\n}', 'id': 'lc_ae0ffd0f-97f2-4923-bc7d-84628cb202b9'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['consultar_materias_sapl_vereadores']` | **Tempo:** `1.215s`

Dados oficiais obtidos via ferramenta `consultar_materias_sapl_vereadores`:
```json
{
  "periodo_inicial": "01/03/2024",
  "periodo_final": "31/03/2024",
  "tipo_materia": "TODOS",
  "total": 811,
  "por_vereador": {
    "Allyson Bezerra": 5,
    "Didi de Arnor": 55,
    "Francisco Carlos": 53,
    "Genilson Alves": 44,
    "Raério Cabeção": 36,
    "Ricardo de Dodoca": 32,
    "Zé Peixeiro": 37,
    "aislan-marckuty": 33,
    "carmem-julia": 19,
    "edson-carlos": 33,
    "francisco-costa": 32,
    "gideon-ismaias": 22,
    "isaac-filgueira": 22,
    "lawrence-amorim": 56,
    "lucas-magalhaes": 8,
    "marleide-cunha": 29,
    "marrom-lanches": 40,
    "omar-nogueira": 41,
    "ozanielmesquita": 42,
    "pablo-aires": 36,
    "paulo-igo": 37,
    "tony-cabelos": 30,
    "tony-fernandes": 38,
    "wiginis-cavalcante": 31
  },
  "materias": [
    {
      "protocolo": "000412",
      "data": "01/03/2024 09:53:19",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t342\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO DE MOSSORÓ ALLYSON BEZERRA , QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO RUA MANOEL JOAQUIM FILHO , BAIRRO AEROPORTO II."
    },
    {
      "protocolo": "000413",
      "data": "01/03/2024 09:54:50",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t343\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO DE MOSSORÓ ALLYSON BEZERRA , QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO RUA FRANCISCO COSTA DA SILVA, BAIRRO AEROPORTO II."
    },
    {
      "protocolo": "000414",
      "data": "01/03/2024 09:57:24",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t344\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SECRETÁRIO DE INFRAESTRUTURA RODRIGO LIMA, , QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA DAS ÍRIS ,BAIRRO BOM JESUS."
    },
    {
      "protocolo": "000415",
      "data": "01/03/2024 09:58:38",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t345\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO DE MOSSORÓ ALLYSON BEZERRA , QUE PROMOVA A COMPLEMENTAÇÃO DA PAVIMENTAÇÃO DA RUA JAIME JENNER DE AQUINO , BAIRRO AEROPORTO II."
    },
    {
      "protocolo": "000416",
      "data": "04/03/2024 08:18:47",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t346\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA REPARO DA PAVIMENTAÇÃO ASFÁLTICA RUA FREI MIGUELINHO, DOZE ANOS."
    },
    {
      "protocolo": "000417",
      "data": "04/03/2024 08:20:25",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t347\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA A PAVIMENTAÇÃO ASFÁLTICA DA AVENIDA PROFESSOR ANTÔNIO CAMPOS, VINGT ROSADO."
    },
    {
      "protocolo": "000418",
      "data": "04/03/2024 08:21:11",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t348\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA PRAÇA AURELINO DIONIZIO PEREIRA, CONJUNTO RESISTÊNCIA."
    },
    {
      "protocolo": "000419",
      "data": "04/03/2024 08:23:01",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t349\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE REPARO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA JOSÉ SATURNINO DO REGO, LOTEAMENTO CIDADE NOVA."
    },
    {
      "protocolo": "000420",
      "data": "04/03/2024 08:25:40",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t350\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE REPARO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA RAMIRO VASCONCELOS DOS SANTOS,  ABOLIÇÃO."
    },
    {
      "protocolo": "000421",
      "data": "04/03/2024 08:26:20",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t351\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA RUA ALZENEIDE LOPES DO RÊGO, LOTEAMENTO CIDADE NOVA."
    },
    {
      "protocolo": "000422",
      "data": "04/03/2024 08:26:55",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t352\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA PRAÇA DAS COBRAS, SANTA DELMIRA"
    },
    {
      "protocolo": "000423",
      "data": "04/03/2024 08:27:30",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t353\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA A PAVIMENTAÇÃO ASFÁLTICA DA RUA CHICO DE CLARA, SANTO ANTÔNIO."
    },
    {
      "protocolo": "000424",
      "data": "04/03/2024 08:28:14",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t354\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA A PAVIMENTAÇÃO ASFÁLTICA DA RUA MARECHAL FLORIANO, PAREDÕES."
    },
    {
      "protocolo": "000425",
      "data": "04/03/2024 08:28:52",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t355\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA DONA ISAURA ROSADO, BELA VISTA."
    },
    {
      "protocolo": "000426",
      "data": "04/03/2024 08:30:36",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t356\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Senhor Prefeito da Cidade de Mossoró, que encaminhe ao setor competente providenciar a recuperação da pavimentação com paralelepípedo na Rua Higino Francisco Dantas, Abolição I."
    },
    {
      "protocolo": "000427",
      "data": "04/03/2024 08:32:06",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t357\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a recuperação da pavimentação asfáltica da Rua Padre Longino, Abolição III."
    },
    {
      "protocolo": "000428",
      "data": "04/03/2024 08:32:45",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t358\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Senhor Prefeito da Cidade de Mossoró, que encaminhe ao setor competente providenciar a recuperação da pavimentação com paralelepípedo na Rua Francisco Adolfo Maia, Santo Antônio."
    },
    {
      "protocolo": "000429",
      "data": "04/03/2024 08:33:25",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t359\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar  a recuperação e reforma estrutural da galeria que fica localizada na Rua Marechal Hermes, Barrocas."
    },
    {
      "protocolo": "000430",
      "data": "04/03/2024 08:33:56",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t360\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a restauração da praça Geraldo Couto, em sua totalidade e instalação da academia de saúde, Barrocas."
    },
    {
      "protocolo": "000431",
      "data": "04/03/2024 09:01:57",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t361\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO NA RUA ALDO FERNANDES, BAIRRO NOVA BETÂNIA."
    },
    {
      "protocolo": "000432",
      "data": "04/03/2024 09:02:47",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t362\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE PAVIMENTAÇÃO COM PISO INTERTRAVADO NA RUA LUCIANO MARTINS DOS SANTOS, BAIRRO REDENÇÃO."
    },
    {
      "protocolo": "000433",
      "data": "04/03/2024 09:03:17",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t363\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO NA TRAVESSA DO SESC, BAIRRO NOVA BETÂNIA."
    },
    {
      "protocolo": "000434",
      "data": "04/03/2024 09:03:47",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t364\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO NA RUA LULA LOPES, BAIRRO NOVA BETÂNIA."
    },
    {
      "protocolo": "000435",
      "data": "04/03/2024 09:04:18",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t365\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO NA RUA SABINO VALENTIM, BAIRRO ALTO DE SÃO MANOEL"
    },
    {
      "protocolo": "000436",
      "data": "04/03/2024 09:05:25",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t366\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE \r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO \r\nASFÁLTICA NA RUA FRANCISCO NOGUEIRA MONTE, \r\nBAIRRO ABOLIÇÃO II"
    },
    {
      "protocolo": "000437",
      "data": "04/03/2024 09:05:57",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t367\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO NA RUA DONA JOANITA LOPES, BAIRRO ABOLIÇÃO IV."
    },
    {
      "protocolo": "000438",
      "data": "04/03/2024 09:06:49",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t368\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO NA RUA CHIQUINHO ROSADO, BAIRRO ABOLIÇÃO III"
    },
    {
      "protocolo": "000439",
      "data": "04/03/2024 09:08:18",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t369\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE \r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO \r\nA PARALELEPÍPEDO NA RUA PAULO DE \r\nALBUQUERQUE, BAIRRO BOA VISTA."
    },
    {
      "protocolo": "000440",
      "data": "04/03/2024 09:09:34",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t370\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO NA RUA LUIZ FAUSTO, BAIRRO SANTO ANTONIO."
    },
    {
      "protocolo": "000441",
      "data": "04/03/2024 09:15:33",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t371\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A INSTALAÇÃO DA SINALIZAÇÃO HORIZONTAL NA EXTENSÃO DA AVENIDA RIO BRANCO, MOSSORÓ/RN."
    },
    {
      "protocolo": "000442",
      "data": "04/03/2024 09:16:58",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t372\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PARA CORREÇÃO E CANALIZAÇÃO DO BUEIRO LOCALIZADO NA RUA JUVENAL LAMARTINE, BOM JARDIM, MOSSORÓ/RN."
    },
    {
      "protocolo": "000443",
      "data": "04/03/2024 09:18:16",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t373\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A INSTALAÇÃO DE PONTO DE ÔNIBUS NA AVENIDA COSTA E SILVA, ABOLIÇÃO, MOSSORÓ/RN."
    },
    {
      "protocolo": "000444",
      "data": "04/03/2024 09:19:02",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t374\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON LEANDRO BEZERRA SILVA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO DA RUA NILZA PIRES DE ALMEIDA, BOM JESUS, CEP 59635-090."
    },
    {
      "protocolo": "000445",
      "data": "04/03/2024 09:19:07",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t375\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA BENTLEY, NOVA MOSSORÓ, MOSSORÓ/RN."
    },
    {
      "protocolo": "000446",
      "data": "04/03/2024 09:19:52",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t376\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA FRANCISCO DE ASSIS ALMEIDA, BELA VISTA, MOSSORÓ/RN."
    },
    {
      "protocolo": "000447",
      "data": "04/03/2024 09:21:15",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t377\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA FRANCISCO DE ASSIS FONTES, ALTO DO SUMARÉ - CIDADE JARDIM, CEP 59634-080."
    },
    {
      "protocolo": "000448",
      "data": "04/03/2024 09:23:09",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t378\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON LEANDRO BEZERRA SILVA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO DA RUA DAS FLORES DO CAMPO, BELO HORIZONTE, CEP 59600-608."
    },
    {
      "protocolo": "000449",
      "data": "04/03/2024 09:24:27",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t379\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de tapa buracos na Rua José Maria de Souza Luz, bairro Abolição."
    },
    {
      "protocolo": "000450",
      "data": "04/03/2024 09:24:47",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t380\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA FIAT, SANTA JÚLIA, CEP 59640-264."
    },
    {
      "protocolo": "000451",
      "data": "04/03/2024 09:24:57",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t381\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de manutenção no calçamento da Rua Raimundo Melo Nepomucena, Vingt Rosado."
    },
    {
      "protocolo": "000452",
      "data": "04/03/2024 09:25:32",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t382\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de recuperação nos equipamentos da Praça Luiz Gonzaga, Nova Vida."
    },
    {
      "protocolo": "000453",
      "data": "04/03/2024 09:26:03",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t383\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON LEANDRO BEZERRA SILVA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A COMPLETA PAVIMENTAÇÃO DA RUA MANOEL LOURENÇO DE MEDEIROS, PRESIDENTE COSTA E SILVA, CEP\t59628-363."
    },
    {
      "protocolo": "000454",
      "data": "04/03/2024 09:26:30",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t384\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de tapa buracos na Av. Abel Coelho, Abolição IV."
    },
    {
      "protocolo": "000455",
      "data": "04/03/2024 09:27:38",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t385\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de continuação da pavimentação na Rua Manoel Lucas Mota, bairro Redenção."
    },
    {
      "protocolo": "000456",
      "data": "04/03/2024 09:29:23",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t386\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, PROVIDENCIAR SERVIÇOS DE CAPINAGEM, ROÇA, VARRIÇÃO E PINTURA NO CONJUNTO WILSON ROSADO."
    },
    {
      "protocolo": "000457",
      "data": "04/03/2024 09:30:18",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t387\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR O SISTEMA DE DRENAGEM DE ÁGUA RESIDUAL NA RUA MARIA AUXILIADORA B. CAVALCANTE, BAIRRO SANTA HELENA."
    },
    {
      "protocolo": "000458",
      "data": "04/03/2024 09:31:17",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t388\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A MANUTENÇÃO COMO LIMPEZA DE LIXO E ENTULHO NA TRAVESSA J. GURJÃO, AO LADO DA ESCOLA ESTADUAL PROF. INALDA CABRAL, BAIRRO SANTO ANTONIO."
    },
    {
      "protocolo": "000459",
      "data": "04/03/2024 09:32:26",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t389\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA DO JEEP, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "000460",
      "data": "04/03/2024 09:32:37",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t390\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO NA RUA DOUTORZINHO."
    },
    {
      "protocolo": "000461",
      "data": "04/03/2024 09:33:48",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t391\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR O CAPEAMENTO ASFÁLTICO NA RUA NOÊMIA DE MEDEIROS CHAVES, BAIRRO SANTO ANTÔNIO/BARROCAS."
    },
    {
      "protocolo": "000462",
      "data": "04/03/2024 09:34:02",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t392\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA MARIA EDMAR FERNANDES MARINHO, BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "000463",
      "data": "04/03/2024 09:34:28",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t393\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA ABEL FERNANDES DO NASCIMENTO, BAIRRO VINGT ROSADO."
    },
    {
      "protocolo": "000464",
      "data": "04/03/2024 09:34:56",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t394\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA LAMBORGUINI, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "000465",
      "data": "04/03/2024 09:35:47",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t395\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR O CAPEAMENTO ASFÁLTICO NA RUA FRANCISCA MENDONÇA DE SOUZA, BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "000466",
      "data": "04/03/2024 09:36:38",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t396\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, PROVIDENCIAR SERVIÇOS DE CAPINAGEM, ROÇA, VARRIÇÃO E PINTURA NA RUA VENCESLAU BRAZ, NO BAIRRO BARROCAS, PRÓXIMO AO ANTIGO QUEIROZ."
    },
    {
      "protocolo": "000467",
      "data": "04/03/2024 09:37:56",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t397\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DAS CALHAS NO CRUZAMENTO DAS RUAS NICÁCIA COSTA DE ARAÚJO COM A LIRA TAVARES, NO BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "000468",
      "data": "04/03/2024 09:38:50",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t398\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, A EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A REVITALIZAÇÃO E APLIAÇÃO DA PRAÇA DO REDENÇÃO."
    },
    {
      "protocolo": "000469",
      "data": "04/03/2024 09:40:54",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t399\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR OS SERVIÇOS DE PODA DE ARVORES NA RUA FRANCISCO PASCOAL."
    },
    {
      "protocolo": "000470",
      "data": "04/03/2024 10:01:32",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t400\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a reforma para recuperação do muro e calçada da lateral do cemitério São Sebastião, na avenida João da Escóssia, bairro Doze Anos."
    },
    {
      "protocolo": "000471",
      "data": "04/03/2024 10:01:58",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t401\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a recuperação de calçamento na rua Crokatt de Sá, bairro Bom Jardim."
    },
    {
      "protocolo": "000472",
      "data": "04/03/2024 10:02:30",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t402\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Padre Américo Simoneti, bairro Belo Horizonte."
    },
    {
      "protocolo": "000473",
      "data": "04/03/2024 10:02:49",
      "autor": "marleide-cunha",
      "tipo": "REQ\n\t\t\t\t\t\t039\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Nos termos regimentais, requeiro Moção de Aplausos a todas as mulheres do munícipio de Mossoró, em razão do dia internacional das mulheres, a ser celebrado em 08 de março."
    },
    {
      "protocolo": "000474",
      "data": "04/03/2024 10:11:17",
      "autor": "marleide-cunha",
      "tipo": "REQ\n\t\t\t\t\t\t040\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Nos termos regimentais, requeiro Moção de Pesar em razão do falecimento do agente de combate às endemias, Nilson Pereira."
    },
    {
      "protocolo": "000475",
      "data": "04/03/2024 10:13:19",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t403\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na Comunidade Barreira Vermelha, Zona Rural de Mossoró."
    },
    {
      "protocolo": "000476",
      "data": "04/03/2024 10:14:06",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t404\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a Operação Tapa Buraco na Rua Manoel Hermelino dos Santos, Bairro Belo Horizonte."
    },
    {
      "protocolo": "000477",
      "data": "04/03/2024 10:14:52",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t405\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a limpeza e capinação na Rua Francisco Rosa da Silva, Bairro Belo Horizonte."
    },
    {
      "protocolo": "000478",
      "data": "04/03/2024 10:15:26",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t406\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a pavimentação asfáltica na Rua Benjamim Constant, Bairro Boa Vista."
    },
    {
      "protocolo": "000479",
      "data": "04/03/2024 10:16:22",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t407\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação a paralelepípedo na Rua Julita Gomes de sena Bairro Nova Betânia."
    },
    {
      "protocolo": "000480",
      "data": "04/03/2024 10:24:04",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t408\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE PAVIMENTAÇÃO COM PARALELEPIPEDO NA RUA FRANCISCO ASSUNÇÃO SOBRINHO, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000481",
      "data": "04/03/2024 10:24:34",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t409\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E PODA DE ÁRVORES  NA RUA FRANCISCA LIMA FERREIRA, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000482",
      "data": "04/03/2024 10:25:33",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t410\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E PODA DE ÁRVORES  NA RUA MANOEL BATISTA NETO, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000483",
      "data": "04/03/2024 10:27:29",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t411\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A. PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO COM PARALELÉPIPEDO DA RUA ANTONIO POMPILIO DE ALBUQUERQUE, BAIRRO WALFREDO GURGEL."
    },
    {
      "protocolo": "000484",
      "data": "04/03/2024 10:28:02",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t412\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO ALFASTO DA RUA RAIMUNDO UCHOA, BAIRRO DOM JAIME CAMARA."
    },
    {
      "protocolo": "000485",
      "data": "04/03/2024 10:38:54",
      "autor": "marleide-cunha",
      "tipo": "REQ\n\t\t\t\t\t\t041\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Nos termos regimentais, requeiro Moção de Pesar em razão do falecimento da senhora Lina Raimunda de Oliveira Queiroz"
    },
    {
      "protocolo": "000486",
      "data": "05/03/2024 07:51:44",
      "autor": "omar-nogueira",
      "tipo": "REQ\n\t\t\t\t\t\t042\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUEIRO NOS TERMOS REGIMENTAIS A EXMA. SRª. LARISSA EMANUELLE PEREIRA DO VALE MACIEL SECRETÁRIA DE ESPORTE E JUVENTUDE DE MOSSORÓ INFORMAÇÕES ACERCA DE QUANTO JÁ FOI GASTO NO ESTÁDIO LEONARDO NOGUEIRA (NOGUEIRÃO) NO ANO DE 2021 AO ANO DE 2023."
    },
    {
      "protocolo": "000487",
      "data": "05/03/2024 08:52:42",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t413\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Senhor Prefeito da Cidade de Mossoró, que encaminhe ao setor competente providenciar o complemento do calçamento na Rua Laurence Rosado da Escóssia, Costa e Silva ."
    },
    {
      "protocolo": "000488",
      "data": "05/03/2024 08:53:53",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t414\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indicamos nos termos regimentais ao Exmo. Prefeito da cidade de Mossoró, que solicite ao setor competente providenciar estudos de viabilidade técnica e orçamentária para Construção de uma Unidade Básica de Saúde no Assentamento Jurema, zona rural."
    },
    {
      "protocolo": "000489",
      "data": "05/03/2024 08:54:26",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t415\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a restauração da praça que fica Situada na rua Presidente Castelo Branco, em sua totalidade e instalação da academia de saúde, Bom Jardim."
    },
    {
      "protocolo": "000490",
      "data": "05/03/2024 08:54:56",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t416\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró, que solicite ao setor competente estudos de viabilidade técnica e orçamentária para iluminação da Rua Laurence da Escóssia Rosado, Costa e Silva e adjacências em torno do acesso a Leste/Oeste deste município."
    },
    {
      "protocolo": "000491",
      "data": "05/03/2024 09:10:57",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t417\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE PAVIMENTAÇÃO COM PISO INTERTRAVADO NA RUA LUCIANO MARTINS DOS SANTOS, BAIRRO REDENÇÃO."
    },
    {
      "protocolo": "000492",
      "data": "05/03/2024 09:21:33",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t418\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de limpeza, roço e capinação no conjunto Monsenhor Américo."
    },
    {
      "protocolo": "000493",
      "data": "05/03/2024 09:22:39",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t419\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de recuperação na Praça do Santa Delmira, na Rua Délia Maia."
    },
    {
      "protocolo": "000494",
      "data": "05/03/2024 09:23:11",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t420\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de ampliação na iluminação no cruzamento da Av. João da Escóssia com a Av. Governador Tarcísio Maia."
    },
    {
      "protocolo": "000495",
      "data": "05/03/2024 09:30:45",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t421\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DE ESCOAMENTO DA RUA AUGUSTO DA ESCÓSSIA NO BAIRRO DOS PAREDÕES NO MUNICÍPIO DE MOSSORÓ."
    },
    {
      "protocolo": "000496",
      "data": "05/03/2024 09:32:32",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t422\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA AVENIDA CELINA VIANA, ALTO DO SUMARÉ, CEP 59633-560."
    },
    {
      "protocolo": "000497",
      "data": "05/03/2024 09:33:28",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t423\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA FRANCISCO SALES BEZERRA, ALTO DO SUMARÉ, CEP 59633-500."
    },
    {
      "protocolo": "000498",
      "data": "05/03/2024 09:34:19",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t424\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA JARDIM DE AMSTERDAM, LOT VILA JARDIM - BOM JESUS, CEP 59635-154."
    },
    {
      "protocolo": "000499",
      "data": "05/03/2024 09:35:45",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t425\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA JOÃO BARBOSA DE LIRA, ALTO DO SUMARÉ, DIX-SEPT ROSADO, CEP 59633-738."
    },
    {
      "protocolo": "000500",
      "data": "05/03/2024 09:36:38",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t426\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA TERESINA, ALTO DO SUMARÉ, CEP 59634-110."
    },
    {
      "protocolo": "000501",
      "data": "05/03/2024 09:37:24",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t427\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de recuperação da pavimentação na Rua Antônio Vitor de Melo, Santa Delmira."
    },
    {
      "protocolo": "000502",
      "data": "05/03/2024 09:37:37",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t428\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA FORD, NOVA MOSSORÓ, MOSSORÓ/RN."
    },
    {
      "protocolo": "000503",
      "data": "05/03/2024 09:38:05",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t429\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de ampliação da Unidade Básica de Saúde Ildone Cavalcante de Freitas, bairro Barrocas."
    },
    {
      "protocolo": "000504",
      "data": "05/03/2024 09:38:27",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t430\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA FIAT, NOVA MOSSORÓ, MOSSORÓ/RN."
    },
    {
      "protocolo": "000505",
      "data": "05/03/2024 09:39:21",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t431\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA DOGDE, NOVA MOSSORÓ, MOSSORÓ/RN."
    },
    {
      "protocolo": "000506",
      "data": "05/03/2024 09:40:07",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t432\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA FERRARI, NOVA MOSSORÓ, MOSSORÓ/RN."
    },
    {
      "protocolo": "000507",
      "data": "05/03/2024 09:40:51",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t433\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A SUBSTITUIÇÃO DE LÂMPADAS QUEIMADAS EM POSTE DE ILUMINAÇÃO PÚBLICA LOCALIZADO NA AVENIDA FERREIRA LEITE, DOZE ANOS, MOSSORÓ/RN."
    },
    {
      "protocolo": "000508",
      "data": "05/03/2024 09:41:24",
      "autor": "paulo-igo",
      "tipo": "REQ\n\t\t\t\t\t\t043\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER NOS TERMOS REGIMENTAIS MOÇÃO DE APLAUSOS PARA O HOSPITAL DO RIM POR SUAS AÇÕES PARA O DIA MUNDIAL DO RIM."
    },
    {
      "protocolo": "000509",
      "data": "05/03/2024 09:43:03",
      "autor": "paulo-igo",
      "tipo": "REQ\n\t\t\t\t\t\t044\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ QUE ENCAMINHE PARA ESTA CASA LEGISLATIVA INFORMAÇÕES SOBRE A REGULAMENTAÇÃO DA CARTEIRA DE IDENTIFICAÇÃO DO AUTISMO NO ÂMBITO DO MUNICÍPIO DE MOSSORÓ."
    },
    {
      "protocolo": "000510",
      "data": "05/03/2024 09:45:13",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t007\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE TÍTULO DE CIDADÃO MOSSOROENSE A SENHORA JUSSARA PONTES PINHEIRO."
    },
    {
      "protocolo": "000511",
      "data": "05/03/2024 09:56:20",
      "autor": "tony-fernandes",
      "tipo": "PLOL\n\t\t\t\t\t\t020\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "DISPÕE SOBRE O ANIMAL DE ASSISTÊNCIA EMOCIONAL OU DE ASSISTÊNCIA DE SERVIÇO NO MUNICÍPIO DE MOSSORÓ E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000512",
      "data": "05/03/2024 10:07:07",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t434\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A OPERAÇÃO TAPA BURACO NA RUA JOSEFA TORQUATO, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000513",
      "data": "05/03/2024 10:09:58",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t435\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A LIMPEZA DA RUA JOSE ITALO LEITE DUARTE, BAIRRO NOVA MOSSORÓ."
    },
    {
      "protocolo": "000514",
      "data": "05/03/2024 10:10:29",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t436\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A OPERAÇÃO TAPA BURACO NA RUA MANOEL HERMELINO DOS SANTOS, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000515",
      "data": "05/03/2024 10:11:03",
      "autor": "Ricardo de Dodoca",
      "tipo": "REQ\n\t\t\t\t\t\t045\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Requer regime de urgência especial ao Projeto de Lei Ordinária do Legislativo n° 10/2024."
    },
    {
      "protocolo": "000516",
      "data": "05/03/2024 10:11:08",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t437\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR POSTES DE ILUMINAÇÃO PARA O CAMPO DE FUTEBOL DA COMUNIDADE BARRINHA."
    },
    {
      "protocolo": "000517",
      "data": "05/03/2024 10:11:41",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t438\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A SINALIZAÇÃO NO CRUZAMENTO DA RUA PEDRO GOMES DE OLIVEIRA COM A RUA DOM HELDER CÂMARA."
    },
    {
      "protocolo": "000518",
      "data": "05/03/2024 10:17:23",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t008\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DO MÉRITO “MARIA SILVIA DE VASCONCELOS” DA CÂMARA MUNICIPAL DE MOSSORÓ A SENHORA CAMILA GENOVEVA."
    },
    {
      "protocolo": "000519",
      "data": "05/03/2024 10:20:12",
      "autor": "isaac-filgueira",
      "tipo": "PDL\n\t\t\t\t\t\t009\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA DO MÉRITO INDUSTRIAL E COMERCIAL “DIRAN RAMOS DO AMARAL” DA CÂMARA MUNICIPAL DE MOSSORÓ À SENHORA REGINA FÁTIMA DA CONCEIÇÃO MEDEIROS."
    },
    {
      "protocolo": "000520",
      "data": "05/03/2024 11:04:22",
      "autor": "Allyson Bezerra",
      "tipo": "PLOE\n\t\t\t\t\t\t096\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Projeto de Lei nº 96, de 4 de março de 2024, o qual altera a redação da Lei nº 3720, de 8 de julho de 2019, que dispõe sobre o Serviço de Inspeção Municipal dos Produtos de Origem Animal e Vegetal no âmbito do município de Mossoró."
    },
    {
      "protocolo": "000521",
      "data": "05/03/2024 11:55:51",
      "autor": "francisco-costa",
      "tipo": "PLOL\n\t\t\t\t\t\t021\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "DISPÕE SOBRE O RECONHECIMENTO DE UTILIDADE PÚBLICA A DIOCESE DE SANTA LUZIA DE MOSSORÓ"
    },
    {
      "protocolo": "000522",
      "data": "05/03/2024 11:59:31",
      "autor": "ozanielmesquita",
      "tipo": "PLOL\n\t\t\t\t\t\t022\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Obriga os estabelecimentos que comercializam medicamentos, insumos farmacêuticos e correlatos no município de Mossoró/RN a disponibilizar recipientes para recolhimento de medicamentos vencidos e encaminhá-los adequadamente, conforme determina a resolução 306 da ANVISA."
    },
    {
      "protocolo": "000523",
      "data": "06/03/2024 07:20:37",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t439\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR  PAVIMENTAÇÃO COM PARALELEPÍPEDO NA RUA: LUIZ CÂNDIDO BEZERRA, BAIRRO: NOVA BETÂNIA."
    },
    {
      "protocolo": "000524",
      "data": "06/03/2024 07:21:10",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t440\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO RUA: CAMPO SALES, BAIRRO: ABOLIÇÃO."
    },
    {
      "protocolo": "000525",
      "data": "06/03/2024 07:21:38",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t441\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DE BUEIRO NA RUA: JUVENAL LAMARTINE, BAIRRO: SANTO ANTÔNIO."
    },
    {
      "protocolo": "000526",
      "data": "06/03/2024 07:22:03",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t442\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR TAMPA DE BUEIRO NA RUA: TARCÍSIO CORREIA, BAIRRO: ABOLIÇÃO II."
    },
    {
      "protocolo": "000527",
      "data": "06/03/2024 07:22:31",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t443\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR  PAVIMENTAÇÃO COM PARALELEPÍPEDO NA RUA: RAMIRO VASCONCELOS, BAIRRO: POUSADA DOS THERMAS."
    },
    {
      "protocolo": "000528",
      "data": "06/03/2024 07:23:00",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t444\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO RUA: ARGEMIRO DUARTE, BAIRRO: ABOLIÇÃO III."
    },
    {
      "protocolo": "000529",
      "data": "06/03/2024 07:23:27",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t445\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO RUA: FRANCISCA DE VASCONCELOS SANTOS, BAIRRO: BARROCAS."
    },
    {
      "protocolo": "000530",
      "data": "06/03/2024 07:23:54",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t446\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO RUA: CHICO DE CLARA, BAIRRO: SANTO ANTÔNIO."
    },
    {
      "protocolo": "000531",
      "data": "06/03/2024 07:24:20",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t447\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO NA AV: FELIPE CAMARÃO, PRÓXIMO AO SEMÁFORO, BAIRRO: AEROPORTO II."
    },
    {
      "protocolo": "000532",
      "data": "06/03/2024 07:24:52",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t448\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PODA DE ARVORES DO TIPO “NINHO” NA RUA: JOSÉ ALMEIDA DA SILVA, BAIRRO: BELA VISTA."
    },
    {
      "protocolo": "000533",
      "data": "06/03/2024 07:27:26",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t449\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie serviços de recapeamento asfáltico na avenida Sérvulo Marcelino, bairro Alto do São Manoel."
    },
    {
      "protocolo": "000534",
      "data": "06/03/2024 07:28:01",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t450\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie o calçamento da rua Aldo Florêncio Bezerra, bairro Costa e Silva"
    },
    {
      "protocolo": "000535",
      "data": "06/03/2024 07:28:41",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t451\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Antônio Nestor de Souza, bairro Dix-Sept Rosado."
    },
    {
      "protocolo": "000536",
      "data": "06/03/2024 07:29:14",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t452\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e o complemento de pavimentação com paralelepípedo na rua Henrique Mendes, bairro Alto do Sumaré."
    },
    {
      "protocolo": "000537",
      "data": "06/03/2024 07:30:23",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t453\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO ASFÁLTICA NA MARECHAL DEODORO, PRÓXIMO A COBAL, BAIRRO PAREDÕES."
    },
    {
      "protocolo": "000538",
      "data": "06/03/2024 07:30:59",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t454\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO ASFÁLTICA NA RUA RODRIGO ALVES, BAIRRO BOM JARDIM."
    },
    {
      "protocolo": "000539",
      "data": "06/03/2024 07:31:36",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t455\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO ASFÁLTICA NA RUA DELFIM MOREIRA, PRÓXIMO AO FERRO DE ENGORMAR, BAIRRO BOM JARDIM."
    },
    {
      "protocolo": "000540",
      "data": "06/03/2024 07:32:05",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t456\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RAIMUNDO NELSON, BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "000541",
      "data": "06/03/2024 07:32:37",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t457\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO ASFÁLTICA NA RUA CADILAC, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "000542",
      "data": "06/03/2024 07:34:01",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t458\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Ezequiel Fernandes, no Bairro Abolição III."
    },
    {
      "protocolo": "000543",
      "data": "06/03/2024 07:34:28",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t459\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Luiz Colombo, no Bairro Paredões."
    },
    {
      "protocolo": "000544",
      "data": "06/03/2024 07:34:59",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t460\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Mal Floriano, no Bairro Paredões."
    },
    {
      "protocolo": "000545",
      "data": "06/03/2024 07:35:26",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t461\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Avenida Abel Coelho, no Bairro Abolição IV."
    },
    {
      "protocolo": "000546",
      "data": "06/03/2024 07:35:54",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t462\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Lindolfo Arruda, no Bairro Abolição III."
    },
    {
      "protocolo": "000547",
      "data": "06/03/2024 07:37:02",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t463\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Rubens Pinto, no Bairro Abolição IV."
    },
    {
      "protocolo": "000548",
      "data": "06/03/2024 07:37:33",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t464\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Nossa Senhora do Rosário, no Bairro Santa Delmira."
    },
    {
      "protocolo": "000549",
      "data": "06/03/2024 07:38:03",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t465\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Mota Neto, no Bairro Aeroporto I."
    },
    {
      "protocolo": "000550",
      "data": "06/03/2024 07:38:33",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t466\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Severino Tavares da Silva, no Bairro Três Vinténs."
    },
    {
      "protocolo": "000551",
      "data": "06/03/2024 07:38:59",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t467\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Raimunda Pereira Rebouças, no Bairro Aeroporto II."
    },
    {
      "protocolo": "000552",
      "data": "06/03/2024 08:42:53",
      "autor": "gideon-ismaias",
      "tipo": "PDL\n\t\t\t\t\t\t010\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA “PASTOR DIOMEDES PEREIRA JÁCOME”, DA CÂMARA MUNICIPAL DE MOSSORÓ, AO PASTOR FRANCISCO LEITE DA SILVA."
    },
    {
      "protocolo": "000553",
      "data": "06/03/2024 09:25:41",
      "autor": "Raério Cabeção",
      "tipo": "REQ\n\t\t\t\t\t\t046\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Requer regime de urgência especial para o Projeto de Decreto Legislativo nº 01/2024."
    },
    {
      "protocolo": "000554",
      "data": "06/03/2024 09:39:38",
      "autor": "isaac-filgueira",
      "tipo": "REQ\n\t\t\t\t\t\t047\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA O PROJETO DE LEI COMPLEMENTAR DO LEGISLATIVO Nº 01/2024, QUE VEDA ATRIBUIÇÃO DE NOME DE PESSOAS EM LOGRADOUROS PÚBLICOS QUE PRATICARAM CRIME DE VIOLÊNCIA DE QUALQUER NATUREZA E/OU FEMINICÍDIO CONTRA A MULHER E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000555",
      "data": "06/03/2024 09:56:26",
      "autor": "Genilson Alves",
      "tipo": "REQ\n\t\t\t\t\t\t048\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA O PROJETO DE LEI ORDINÁRIA DO EXECUTIVO Nº 96, DE 4 DE MARÇO DE 2024"
    },
    {
      "protocolo": "000556",
      "data": "06/03/2024 10:14:51",
      "autor": "francisco-costa",
      "tipo": "REQ\n\t\t\t\t\t\t049\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA O PROJETO DE LEI DO LEGISLATIVO Nº 21/2024, QUE DISPÕE SOBRE O RECONHECIMENTO DE UTILIDADE PÚBLICA DA DIOCESE DE SANTA LUZIA."
    },
    {
      "protocolo": "000557",
      "data": "06/03/2024 10:25:02",
      "autor": "gideon-ismaias",
      "tipo": "REQ\n\t\t\t\t\t\t050\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA O PROJETO DE DECRETO LEGISLATIVO Nº 10/2024."
    },
    {
      "protocolo": "000558",
      "data": "06/03/2024 10:26:54",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t468\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA GERAL E ROÇO DE MATO, PODAS E COLETAS DE GARRANCHO NA ESCOLA MUNICIPAL GENILDO MIRANDA, LOCALIZADO NO SITIO LAGEDO, ZONA RURAL DE MOSSORÓ/RN."
    },
    {
      "protocolo": "000559",
      "data": "06/03/2024 10:27:27",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t469\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA GERAL E ROÇO DE MATO, PODAS E COLETAS DE GARRANCHO NA ESCOLA MUNICIPAL ANTONIO MENDONÇA, LOCALIZADO NO SITIO LAGEDO, ZONA RURAL DE MOSSORÓ/RN."
    },
    {
      "protocolo": "000560",
      "data": "06/03/2024 10:27:56",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t470\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR, SERVIÇOS DE REALOCAÇÃO DE 09 (NOVE) VAGAS DO PONTO DE TÁXI NA AVENIDA DIX. NEUF ROSADO (BANCO DO BRASIL)."
    },
    {
      "protocolo": "000561",
      "data": "06/03/2024 10:28:30",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t471\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR, SERVIÇOS DE REALOCAÇÃO DE 09 (NOVE) VAGAS DO PONTO DE TÁXI NA RUA JUVENAL LAMARTINE ( EM FRENTE AO HOSPITAL DIX-SEPT ROSADO)."
    },
    {
      "protocolo": "000562",
      "data": "06/03/2024 10:28:58",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t472\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR, SERVIÇOS DE REALOCAÇÃO DE 02 (DUAS) VAGAS DO PONTO DE TÁXI NA AVENIDA DOUTOR JOÃO MARCELINO (EM FRENTE A NOSSA CLINICA)"
    },
    {
      "protocolo": "000563",
      "data": "06/03/2024 10:30:53",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t473\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR, SERVIÇOS DE REALOCAÇÃO DE 04 (QUATRO) VAGAS DO PONTO DE TÁXI NA AVENIDA RIO BRANCO, (SENTIDO PRAÇA DA CONVIVÊNCIA)."
    },
    {
      "protocolo": "000564",
      "data": "06/03/2024 10:31:28",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t474\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR, SERVIÇOS DE REALOCAÇÃO DE 02 (DUAS) VAGAS DO PONTO DE TÁXI NA RUA ALAÍDE DA ESCÓCIA (EM FRENTE A HAPVIDA)."
    },
    {
      "protocolo": "000565",
      "data": "06/03/2024 10:31:58",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t475\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR, SERVIÇOS DE REMARCAÇÃO DA SINALIZAÇÃO COM PLACAS DE IDENTIFICAÇÃO E SINALIZAÇÃO HORIZONTAL, NA RUA FRANCISCO PEREGRINO (TELE-TAXI)."
    },
    {
      "protocolo": "000566",
      "data": "06/03/2024 10:32:29",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t476\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR, SERVIÇOS DE REMARCAÇÃO DA SINALIZAÇÃO (DOS PONTOS DE TAXI) COM PLACAS DE IDENTIFICAÇÃO E SINALIZAÇÃO HORIZONTAL, NA RUA ALFREDO FERNANDES, EM FRENTE A SPORT MAGIA."
    },
    {
      "protocolo": "000567",
      "data": "06/03/2024 10:33:59",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t477\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR, SERVIÇOS DE REMARCAÇÃO DA SINALIZAÇÃO COM PLACAS DE IDENTIFICAÇÃO E SINALIZAÇÃO HORIZONTAL, (DOS PONTOS DE TÁXI) NA PRAÇA RODOLFO FERNANDES, AO LADO DAS CASAS BAHIA."
    },
    {
      "protocolo": "000568    NULO",
      "data": "06/03/2024 12:39:34",
      "autor": "tony-fernandes",
      "tipo": "PDL\n\t\t\t\t\t\t011\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DE RECONHECIMENTO"
    },
    {
      "protocolo": "000569",
      "data": "07/03/2024 10:11:53",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t012\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE TÍTULO DE CIDADÃO MOSSOROENSE AO SENHOR JOSÉ ANTÔNIO FERNANDES LOPES."
    },
    {
      "protocolo": "000570",
      "data": "07/03/2024 10:13:43",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t013\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE PRÊMIO MULHERES EMPREENDEDORAS MOSSOROENSES PARA A SENHORA LUCINEIDE VIEIRA DE SANTANA URBANO QUEIROZ."
    },
    {
      "protocolo": "000571",
      "data": "07/03/2024 10:15:49",
      "autor": "paulo-igo",
      "tipo": "REQ\n\t\t\t\t\t\t051\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ QUE ENCAMINHE PARA ESTA CASA LEGISLATIVA INFORMAÇÕES SOBRE O PROJETO DE ACESSIBILIDADE DA PRAÇA FRANCISCO MORAIS DE ALBUQUERQUE NO BAIRRO BOM JESUS EM MOSSORÓ/RN."
    },
    {
      "protocolo": "000572",
      "data": "07/03/2024 10:31:41",
      "autor": "pablo-aires",
      "tipo": "PDL\n\t\t\t\t\t\t014\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DO MÉRITO EM COMUNICAÇÃO “JEREMIAS DA ROCHA NOGUEIRA” DA CÂMARA MUNICIPAL DE MOSSORÓ A SENHORA LARISSA GABRIELLE SOUSA ARAÚJO SARAIVA"
    },
    {
      "protocolo": "000573",
      "data": "07/03/2024 10:41:57",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t478\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DE ESCOAMENTO DA RUA RAIMUNDO ALMEIDA LOPES NO BAIRRO PARQUE UNIVERSITÁRIO NO MUNICÍPIO DE MOSSORÓ."
    },
    {
      "protocolo": "000574",
      "data": "07/03/2024 10:42:29",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t479\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE A PROVIDÊNCIA DE FAÇA A CONSTRUÇÃO DA MALHA VIÁRIA À PARALELEPÍPEDO DA RUA ESTEVÃO ROMÃO DE FRANÇA, NO POUSADA DOS THERMAS."
    },
    {
      "protocolo": "000575",
      "data": "07/03/2024 10:42:59",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t480\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE A PROVIDÊNCIA DE FAÇA A CONSTRUÇÃO DA MALHA VIÁRIA À PARALELEPÍPEDO DA RUA JOSÉ EGBERTO FERNANDES, NO POUSADA DOS THERMAS."
    },
    {
      "protocolo": "000576",
      "data": "07/03/2024 10:43:59",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t481\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA EUDES LAURA MENEZES, PRESIDENTE COSTA E SILVA, MOSSORÓ/RN"
    },
    {
      "protocolo": "000577",
      "data": "07/03/2024 10:44:27",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t482\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO  DA OPERAÇÃO TAPA BURACO NA RUA TRAVESSA DO SESC, NOVA BETÂNIA, MOSSORÓ/RN."
    },
    {
      "protocolo": "000578",
      "data": "07/03/2024 10:44:52",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t483\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA FRANCISCO DE ASSIS FONTES, ALTO DO SUMARÉ, MOSSORÓ/RN"
    },
    {
      "protocolo": "000579",
      "data": "07/03/2024 10:45:17",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t484\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA PEDRO LEITE DE OLIVEIRA, ILHA DE SANTA LUZIA, MOSSORÓ/RN"
    },
    {
      "protocolo": "000580",
      "data": "07/03/2024 10:45:44",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t485\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA FRANCISCO F. BEZERRA, NOVA BETÂNIA, MOSSORÓ/RN."
    },
    {
      "protocolo": "000581",
      "data": "07/03/2024 11:04:42",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t486\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO E RETIRADA DE ENTULHOS, NA RUA ANTÔNIA GERTRUDES DOS SANTOS, LOCALIZADA NO BAIRRO ABOLIÇÃO, INSCRITA NO CEP: 59614-883."
    },
    {
      "protocolo": "000582",
      "data": "07/03/2024 11:06:25",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t487\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE LIMPEZA VIÁRIA , NA RUA PROFESSORA MARIA PRAXEDES, LOCALIZADA NO BAIRRO ABOLIÇÃO, C.E.P. 59.617-270."
    },
    {
      "protocolo": "000583",
      "data": "07/03/2024 11:07:17",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t488\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE LIMPEZA VIÁRIA NO CANTEIRO CENTRAL E RETIRADA DE ENTULHOS, NA RUA HELENA DE OLIVEIRA MOURA, LOCALIZADA NO BAIRRO ABOLIÇÃO, C.E.P. 59614-880."
    },
    {
      "protocolo": "000584",
      "data": "07/03/2024 11:08:09",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t489\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE LIMPEZA VIÁRIA NO CANTEIRO CENTRAL E RETIRADA DE ENTULHOS, NA RUA RAIMUNDO CLÉSIO LINS BARBOSA, LOCALIZADA NO BAIRRO ABOLIÇÃO, C.E.P. 59614-890."
    },
    {
      "protocolo": "000585",
      "data": "07/03/2024 11:08:41",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t490\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE LIMPEZA VIÁRIA NO CANTEIRO CENTRAL E RETIRADA DE ENTULHOS, NA RUA MARIA CLARA DA CONCEIÇÃO, LOCALIZADA NO BAIRRO ABOLIÇÃO, C.E.P. 59614-885."
    },
    {
      "protocolo": "000586",
      "data": "07/03/2024 11:09:14",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t491\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE SOLICITAR UM ESTUDO  DE VIABILIDADE TÉCNICA E ORÇAMENTÁRIA PARA IMPLANTAÇÃO DE REDUTORES DE VELOCIDADE PARA A AVENIDA GOVERNADOR TARCÍSIO DE VASCONCELOS MAIA, BAIRRO BELA VISTA, INSCRITA NO CEP 59.066-035."
    },
    {
      "protocolo": "000587",
      "data": "07/03/2024 11:09:47",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t492\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE LIMPEZA VIÁRIA NO CANTEIRO CENTRAL E RETIRADA DE ENTULHOS, NA RUA FRANCISCO FERNANDES DE FRANÇA, LOCALIZADA NO BAIRRO ABOLIÇÃO, C.E.P. 59617-345."
    },
    {
      "protocolo": "000588",
      "data": "07/03/2024 11:10:29",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t493\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO E RETIRADA DE ENTULHOS, NA RUA MANOEL BAETA, LOCALIZADA NO BAIRRO ABOLIÇÃO, INSCRITA NO CEP: 59612-750."
    },
    {
      "protocolo": "000589    NULO",
      "data": "07/03/2024 11:11:12",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t494\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE LIMPEZA VIÁRIA E RETIRADA DE ENTULHOS, NA RUA JOSÉ EGBERTO FERNANDES, LOCALIZADA NO BAIRRO ABOLIÇÃO, C.E.P. 59.614-870."
    },
    {
      "protocolo": "000590",
      "data": "07/03/2024 11:22:46",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t495\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize a Pavimentação Asfáltica da Rua Eduardo Sabóia Bairro Santa Júlia."
    },
    {
      "protocolo": "000591",
      "data": "07/03/2024 11:24:23",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t496\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Instalação de Lombada na Rua Seis de Janeiro nas imediações da Lanchonete AeC Bairro Santo Antônio."
    },
    {
      "protocolo": "000592",
      "data": "07/03/2024 11:25:16",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t497\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Tapa Buraco na Rua Travessa Pedro Velho Bairro Santo Antônio."
    },
    {
      "protocolo": "000593",
      "data": "07/03/2024 11:26:48",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t498\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Tapa Buraco da Rua Joaquim Batista dos Santos Bairro Ouro Negro."
    },
    {
      "protocolo": "000594",
      "data": "07/03/2024 11:27:38",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t499\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Pavimentação em Calçamento Calcário da Rua  Francisco Ferreira Pontes Bairro das Thermas."
    },
    {
      "protocolo": "000595",
      "data": "07/03/2024 11:32:00",
      "autor": "edson-carlos",
      "tipo": "PDL\n\t\t\t\t\t\t015\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Concede Título de Cidadão Mossorense de Reconhecimento da Câmara Municipal de Mossoró a Senhora Sarah Dantas de Holanda Gomes."
    },
    {
      "protocolo": "000596",
      "data": "07/03/2024 11:38:21",
      "autor": "edson-carlos",
      "tipo": "REQ\n\t\t\t\t\t\t052\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Requeiro nos Termos Regimentais a Moção de Parabenização pelo os 12 anos da Escola Municipal Professora Niná Ribeiro de Macedo Rebouças no Bairro Abolição IV, ocorrido no último dia 02 de março deste ano."
    },
    {
      "protocolo": "000597",
      "data": "07/03/2024 11:44:57",
      "autor": "wiginis-cavalcante",
      "tipo": "PDL\n\t\t\t\t\t\t016\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA DE HONRA AO MÉRITO FEMININO DA CÂMARA MUNICIPAL DE MOSSORÓ A SENHORA MARIA MÁRIA DE LIMA"
    },
    {
      "protocolo": "000598",
      "data": "08/03/2024 07:44:46",
      "autor": "marleide-cunha",
      "tipo": "PDL\n\t\t\t\t\t\t017\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Concede medalha de reconhecimento ¨Celina Guimarães¨ à senhora Telma Gurgel da Silva."
    },
    {
      "protocolo": "000599",
      "data": "08/03/2024 08:59:00",
      "autor": "omar-nogueira",
      "tipo": "REQ\n\t\t\t\t\t\t053\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUEIRO NOS TERMOS REGIMENTAIS AO EXMO. SR KADSON EDUARDO SECRETÁRIO DE CULTURA DE MOSSORÓ INFORMAÇÕES ACERCA DE QUANTO FOI GASTO NA REFORMA DO TEATRO MUNICIPAL DIX-HUIT ROSADO NO MUNICÍPIO DE MOSSORÓ."
    },
    {
      "protocolo": "000600",
      "data": "08/03/2024 09:04:24",
      "autor": "omar-nogueira",
      "tipo": "REQ\n\t\t\t\t\t\t054\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUEIRO NOS TERMOS REGIMENTAIS AO EXMO. SR MARCOS OLIVEIRA SECRETÁRIO MUNICIPAL DE EDUCAÇÃO INFORMAÇÕES ACERCA DE QUANTOS PROFESSORES AUXILIARES FORAM CONTRATADOS PARA A UEI MARIA CALDAS, SUMARÉ."
    },
    {
      "protocolo": "000601",
      "data": "08/03/2024 09:21:45",
      "autor": "Francisco Carlos",
      "tipo": "PDL\n\t\t\t\t\t\t018\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DE RECONHECIMENTO “CELINA GUIMARÃES” DA CÂMARA MUNICIPAL DE MOSSORÓ A SENHORA WANDERLANIA LIMA DA SILVA, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000602",
      "data": "08/03/2024 09:55:59",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t500\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a construção de uma Praça nas adjacências da Rua Laurence da Escóssia Rosado e instalação da academia de saúde, Costa e Silva."
    },
    {
      "protocolo": "000603",
      "data": "08/03/2024 09:56:32",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t501\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Senhor Prefeito da Cidade de Mossoró, que encaminhe ao setor competente providenciar a complementação da pavimentação asfáltica da rua  Venceslau Braz, Barrocas."
    },
    {
      "protocolo": "000604",
      "data": "08/03/2024 09:57:28",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t502\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró, que determine ao setor competente providenciar a reforma em sua totalidade da Escola Municipal Antônio da Graça Machado, Barrocas."
    },
    {
      "protocolo": "000605",
      "data": "08/03/2024 09:59:10",
      "autor": "Raério Cabeção",
      "tipo": "PDL\n\t\t\t\t\t\t019\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DE HONRA AO MÉRITO EDUCACIONAL “PROF. SÓLON MOURA” DA CÂMARA MUNICIPAL DE MOSSORÓ A SENHORA EVANICE FERNANDES DE QUEIROZ PINHEIRO."
    },
    {
      "protocolo": "000606",
      "data": "08/03/2024 10:00:58",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t503\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE REPARO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA SOUZA NOGUEIRA, PAREDÕES."
    },
    {
      "protocolo": "000607",
      "data": "08/03/2024 10:01:24",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t504\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA O CAPEAMENTO ASFÁLTICO DA RUA VELHO DARICO, DOZE ANOS."
    },
    {
      "protocolo": "000608",
      "data": "08/03/2024 10:01:50",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t505\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE TERRAPLANAGEM DO ASSENTAMENTO RIACHINHO, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "000609",
      "data": "08/03/2024 10:02:16",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t506\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE TERRAPLANAGEM DO ASSENTAMENTO REAL, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "000610",
      "data": "08/03/2024 10:02:47",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t507\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE TERRAPLANAGEM DO ASSENTAMENTO MONTANA, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "000611",
      "data": "08/03/2024 10:03:15",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t508\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE TERRAPLANAGEM DO ASSENTAMENTO LORENA, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "000612",
      "data": "08/03/2024 10:03:47",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t509\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE TERRAPLANAGEM DO ASSENTAMENTO COQUEIRO, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "000613",
      "data": "08/03/2024 10:04:14",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t510\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA REPARO DA PAVIMENTAÇÃO ASFÁLTICA RUA ALAIDE DA ESCÓSSIA, NOVA BATÂNIA."
    },
    {
      "protocolo": "000614",
      "data": "08/03/2024 10:04:39",
      "autor": "ozanielmesquita",
      "tipo": "PDL\n\t\t\t\t\t\t020\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE TÍTULO DE CIDADÃO MOSSOROENSE DA CMM A SENHORA AURENICE ALMEIDA DE MESQUITA, A SER CONCEDIDO NA SESSÃO SOLENE EM HOMENAGEM AO DIA DA MULHER."
    },
    {
      "protocolo": "000615",
      "data": "08/03/2024 10:04:58",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t511\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA REPARO DA PAVIMENTAÇÃO ASFÁLTICA DA RUA ENEAS DA SILVA NEGREIROS, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000616",
      "data": "08/03/2024 10:05:27",
      "autor": "Francisco Carlos",
      "tipo": "-",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA REPARO DA PAVIMENTAÇÃO ASFÁLTICA AVENIDA DA INTEGRAÇÃO, SANTA DELMIRA."
    },
    {
      "protocolo": "000617",
      "data": "08/03/2024 10:08:43",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t512\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA REPARO DA PAVIMENTAÇÃO ASFÁLTICA AVENIDA DA INTEGRAÇÃO, SANTA DELMIRA."
    },
    {
      "protocolo": "000618",
      "data": "08/03/2024 10:11:21",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t513\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA LADA, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "000619",
      "data": "08/03/2024 10:11:52",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t514\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA LINDINHA FALCÃO, BAIRRO NOVA BETÂNIA."
    },
    {
      "protocolo": "000620",
      "data": "08/03/2024 10:12:21",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t515\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA AV DA PRAÇA, BAIRRO SANTA JÚLIA. ."
    },
    {
      "protocolo": "000621",
      "data": "08/03/2024 10:12:47",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t516\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA PEDRO JOSÉ DA SILVA, BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "000622",
      "data": "08/03/2024 10:13:17",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t517\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA CONTINUAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA JUCIER ARRAES, PRÓXIMO A SM METAL, BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "000623",
      "data": "08/03/2024 10:14:33",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t518\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura  Municipal que  providencie a limpeza e retirada de entulhos, na Rua Vicente Martins, Bairro Belo Horizonte."
    },
    {
      "protocolo": "000624",
      "data": "08/03/2024 10:15:05",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t519\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura  Municipal que  providencie a limpeza e retirada de entulhos, na Rua Beltran Duarte, Bairro Belo Horizonte."
    },
    {
      "protocolo": "000625",
      "data": "08/03/2024 10:15:17",
      "autor": "gideon-ismaias",
      "tipo": "PDL\n\t\t\t\t\t\t021\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O DIPLOMA DE HONRA AO MÉRITO FEMININO “ANA FLORIANO” DA CÂMARA MUNICIPAL DE MOSSORÓ À SRA. SINARA CRISTINA LOPES DA SILVA E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000626",
      "data": "08/03/2024 10:15:29",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t520\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na comunidade Passagem do Rio, Zona Rural de Mossoró."
    },
    {
      "protocolo": "000627",
      "data": "08/03/2024 10:15:54",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t521\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na comunidade Panela do Amaro, Zona Rural de Mossoró."
    },
    {
      "protocolo": "000628",
      "data": "08/03/2024 10:16:27",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t522\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na comunidade Olho Dágua Velho, Zona Rural de Mossoró."
    },
    {
      "protocolo": "000629",
      "data": "08/03/2024 10:26:38",
      "autor": "francisco-costa",
      "tipo": "PDL\n\t\t\t\t\t\t022\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DE RECONHECIMENTO  “CELINA GUIMARÃES ”  DA C MARA MUNICIPAL DE MOSSORÓ A SENHORA JOSSELENE MARIA MARQUES FERREIRA  E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000630",
      "data": "08/03/2024 10:31:36",
      "autor": "omar-nogueira",
      "tipo": "PDL\n\t\t\t\t\t\t023\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE TÍTULO DE CIDADÃ MOSSOROENSE A SENHORA KALINE CRISTIANE FERREIRA DE ANDRADE AMORIM."
    },
    {
      "protocolo": "000631",
      "data": "08/03/2024 10:34:24",
      "autor": "Ricardo de Dodoca",
      "tipo": "PDL\n\t\t\t\t\t\t024\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DE RECONHECIMENTO “CELINA GUIMARÃES” DA CMM a senhora ELTHAYSE FERNANDES LEITE."
    },
    {
      "protocolo": "000632",
      "data": "08/03/2024 10:40:23",
      "autor": "Zé Peixeiro",
      "tipo": "PDL\n\t\t\t\t\t\t025\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Concede “Título de cidadã Mossoroense” a Sra. Cheila Michely de Melo Martinho, e dá outras providências."
    },
    {
      "protocolo": "000633",
      "data": "08/03/2024 11:06:58",
      "autor": "lucas-magalhaes",
      "tipo": "PDL\n\t\t\t\t\t\t026\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃ MOSSOROENSE DA CMM A SENHORA ANA NAZARÉ CARDOSO DA COSTA NA SESSÃO SOLENE EM HOMENAGEM AO DIA DA MULHER."
    },
    {
      "protocolo": "000634",
      "data": "08/03/2024 11:09:35",
      "autor": "carmem-julia",
      "tipo": "PDL\n\t\t\t\t\t\t027\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃO MOSSOROENSE DA CÂMARA MUNICIPAL DE MOSSORÓ A SRA. PATRÍCIA IZABELLI PEREIRA DE FARIA, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000635",
      "data": "08/03/2024 11:35:29",
      "autor": "Didi de Arnor",
      "tipo": "PDL\n\t\t\t\t\t\t028\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA DO MÉRITO \r\nNA SAÚDE “DR. DUARTE FILHO” DA \r\nCÂMARA MUNICIPAL DE MOSSORÓ A\r\nSENHORA BARBARA MARIA FREIRE \r\nGOMES."
    },
    {
      "protocolo": "000636",
      "data": "08/03/2024 11:57:36",
      "autor": "marrom-lanches",
      "tipo": "PDL\n\t\t\t\t\t\t029\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃ MOSSOROENSE DA CÂMARA MUNICIPAL DE MOSSORÓ A SENHORA ALINE AZEVEDO DE LIMA"
    },
    {
      "protocolo": "000637",
      "data": "08/03/2024 12:23:41",
      "autor": "tony-cabelos",
      "tipo": "PDL\n\t\t\t\t\t\t030\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA DE RECONHECIMENTO “CELINA GUIMARÃES” DA CÂMARA MUNICIPAL DE MOSSORÓ A SENHORA FRANCISCA LUCIA AQUINO DE PAULA."
    },
    {
      "protocolo": "000638",
      "data": "08/03/2024 12:42:13",
      "autor": "edson-carlos",
      "tipo": "PDL\n\t\t\t\t\t\t031\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Concede Medalha de Reconhecimento da Câmara Municipal de Mossoró a Senhora Maria Valdecir Nunes da Silva."
    },
    {
      "protocolo": "000639",
      "data": "08/03/2024 12:46:50",
      "autor": "edson-carlos",
      "tipo": "REQ\n\t\t\t\t\t\t055\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Requeiro nos Termos Regimentais, Moção de Aplauso e Congratulações ao Participantes do Terço dos Homens da Paróquia da Igreja de São João Batista pelo os 16 anos de atuação junto ao Bairro Doze Anos e Adjacências."
    },
    {
      "protocolo": "000640",
      "data": "08/03/2024 12:51:27",
      "autor": "tony-fernandes",
      "tipo": "PLOL\n\t\t\t\t\t\t023\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INSTITUI A SEMANA MUNICIPAL DA MÃE ATÍPICA, NO MUNICÍPIO DE MOSSORÓ, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000641",
      "data": "11/03/2024 07:50:52",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t523\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE REALIZAR OPERAÇÃO TAPA BURACOS NA AV. DIOCESANA PE. SÁTIRO CAVALCANTI DANTAS, NAS PROXIMIDADES DO CARREFOUR."
    },
    {
      "protocolo": "000642",
      "data": "11/03/2024 07:53:36",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t524\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE REALIZAR A CONCLUSÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA PROFESSOR MANOEL JOÃO, ENTRE A AV. FELIPE CAMARÃO E A AV. JOÃO DA ESCÓSSIA."
    },
    {
      "protocolo": "000643",
      "data": "11/03/2024 07:55:51",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t525\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE REALIZAR OPERAÇÃO TAPA BURACOS NA RUA CELSO REGO DA COSTA, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000644",
      "data": "11/03/2024 07:57:04",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t526\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA AV. JARDIM IMPERIAL, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000645",
      "data": "11/03/2024 07:58:45",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t527\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA GABRIEL BATISTA DE SOUZA, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000646",
      "data": "11/03/2024 07:59:55",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t528\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE REALIZAR A LIMPEZA DO CANTEIRO LOCALIZADO NA AV. WILSON ROSADO DE SÁ, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000647",
      "data": "11/03/2024 08:01:02",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t529\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE REALIZAR A LIMPEZA CANAL DO THERMAS."
    },
    {
      "protocolo": "000648",
      "data": "11/03/2024 08:02:03",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t530\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE REALIZAR A PAVIMENTAÇÃO A PARALELEPÍPEDO NA RUA HENRIQUE MENDES, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000649",
      "data": "11/03/2024 08:03:12",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t531\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA MANOEL ANTÔNIO, ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "000650",
      "data": "11/03/2024 08:04:16",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t532\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE REALIZAR OPERAÇÃO TAPA BURACOS NA RUA PEDRO LEITE DE OLIVEIRA, POR TRÁS DA AABB."
    },
    {
      "protocolo": "000651",
      "data": "11/03/2024 08:05:45",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t533\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A CONSTRUÇÃO DE UM CANAL DE DRENAGEM NA RUA SANTANA, BAIRRO PINTOS."
    },
    {
      "protocolo": "000652",
      "data": "11/03/2024 08:06:38",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t534\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A  REFORMA DA PRAÇA NA ILHA DE SANTA LUZIA, LOCALIZADA NA RUA GENERAL PERÍCLES."
    },
    {
      "protocolo": "000653",
      "data": "11/03/2024 08:07:46",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t535\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A ATUALIZAÇÃO DA PLACA DA AVENIDA PROFESSOR GILBERTO FERREIRA DE MELO, ANTERIORMENTE DENOMINADA COMO AVENIDA CENTENÁRIA, BAIRRO AEROPORTO ll."
    },
    {
      "protocolo": "000654",
      "data": "11/03/2024 08:08:46",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t536\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, À SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A LIMPEZA E A PODA DE ÁRVORE  DA AVENIDA PROFESSOR GILBERTO FERREIRA DE MELO, BAIRRO AEROPORTO ll."
    },
    {
      "protocolo": "000655",
      "data": "11/03/2024 08:10:00",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t537\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA, QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA  JOÃO VICTOR DA CONCEIÇÃO  NO BAIRRO AEROPORTO II."
    },
    {
      "protocolo": "000656",
      "data": "11/03/2024 08:11:16",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t538\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR RODRIGO LIMA, SECRETÁRIO DE INFRAESTRUTURA DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA O PAVIMENTAÇÃO INTERTRAVADO DA RUA JOÃO VICENTE DA SILVA NO BAIRRO AEROPORTO II, MOSSORÓ,RN."
    },
    {
      "protocolo": "000657",
      "data": "11/03/2024 08:12:17",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t539\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA, QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA  JOÃO VICTOR DA CONCEIÇÃO  NO BAIRRO AEROPORTO II."
    },
    {
      "protocolo": "000658",
      "data": "11/03/2024 08:15:43",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t540\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR RODRIGO LIMA, SECRETÁRIO DE INFRAESTRUTURA DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA O SERVIÇO DE TAPA BURACO ASFÁLTICO  DA AVENIDA DIOCESANA."
    },
    {
      "protocolo": "000659",
      "data": "11/03/2024 08:16:49",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t541\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "NDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR SECRETÁRIO DE SERVIÇOS URBANOS MIGUEL ROGÉRIO DE MELO DE MOSSORÓ, QUE PROMOVA A LIMPEZA E CAPINAGEM DA RUA AMÉLIA GALVÃO, BAIRRO LAGOA DO MATO."
    },
    {
      "protocolo": "000660",
      "data": "11/03/2024 08:17:28",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t542\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA, QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA TOMAZ ANTONIO DA SILVA NO BAIRRO AEROPORTO II."
    },
    {
      "protocolo": "000661",
      "data": "11/03/2024 08:22:11",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t543\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR RODRIGO LIMA, SECRETÁRIO DE INFRAESTRUTURA DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA O COMPLEMENTO DO CALÇAMENTO DA RUA LETICE ARMINDA DE MELO AEROPORTO II, MOSSORÓ,RN."
    },
    {
      "protocolo": "000662",
      "data": "11/03/2024 08:23:42",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t544\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E PODA DE ÁRVORES  NA RUA FRANCISCO ASSUNÇÃO SOBRINHO, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000663",
      "data": "11/03/2024 08:24:36",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t545\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR REFORMA DA PRAÇA DA FUNGER COM TROCA DE TELAS DA QUADRA, NO CONJUNTO WALFREDO GURGEL NO BAIRRO ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "000664",
      "data": "11/03/2024 08:25:28",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t546\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO ASFALTO DA AV PRESIDENTE DULTRA, BAIRRO DOM JAIME CÂMARA."
    },
    {
      "protocolo": "000665",
      "data": "11/03/2024 08:26:28",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t547\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE TAPA BURACO NA RUA ENEAS SILVA MEDEIROS, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000666",
      "data": "11/03/2024 08:28:41",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t548\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO ASFALTO DA RUA LUZIA MOURA DA SILVA, BAIRRO ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000667",
      "data": "11/03/2024 08:29:33",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t549\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E PODA DE ÁRVORES  NA RUA LIIRA TAVARES BAIRRO SANTO ANTONIO."
    },
    {
      "protocolo": "000668",
      "data": "11/03/2024 08:30:37",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t550\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE TAPA BURACO NA RUA JOSEFA MARIA DA SILVA, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000669",
      "data": "11/03/2024 08:32:42",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t551\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE TAPA BURACO NA RUA FRANCISCO ASSUNÇÃO SOBRINHO, ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000670",
      "data": "11/03/2024 08:33:06",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t552\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de pavimentação na Rua Severino Felix de Lima, bairro Aeroporto."
    },
    {
      "protocolo": "000671",
      "data": "11/03/2024 08:42:55",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t553\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de tapa buracos na Rua Orlando Dantas, Barrocas."
    },
    {
      "protocolo": "000672",
      "data": "11/03/2024 08:43:36",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t554\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de perfuração de poço na comunidade EMA."
    },
    {
      "protocolo": "000673",
      "data": "11/03/2024 08:44:37",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t555\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de perfuração de poço na comunidade Santo Antônio."
    },
    {
      "protocolo": "000674",
      "data": "11/03/2024 08:45:14",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t556\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de perfuração de poço na comunidade Pau’Darco."
    },
    {
      "protocolo": "000675",
      "data": "11/03/2024 09:34:42",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t557\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR O CAPEAMENTO ASFÁLTICO DA RUA JOAQUIM AFONSO, NO BAIRRO PLANALTO 13 DE MAIO."
    },
    {
      "protocolo": "000676",
      "data": "11/03/2024 09:35:13",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t558\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, A EXM. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A IMPLEMENTAÇÃO DA PRAÇA 3ª IDADE, EM FRENTE A IGREJA SÃO FRANCISCO DE ASSIS, NA ABOLIÇÃO IV."
    },
    {
      "protocolo": "000677",
      "data": "11/03/2024 09:35:42",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t559\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A SINALIZAÇÃO HORIZONTAL, COMO AS FAIXAS DE PEDESTRES, NO CRUZAMENTO DAS RUAS 6 DE JANEIRO COM A DELFIM MOREIRA."
    },
    {
      "protocolo": "000678",
      "data": "11/03/2024 09:36:34",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t560\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A ENTREGA DE KITS DE HIGIENE À FAMÍLIAS DE BAIXA RENDA E CADASTRADO NO BOLSA FAMÍLIA."
    },
    {
      "protocolo": "000679",
      "data": "11/03/2024 09:37:00",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t561\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR PAVIMENTAÇÃO EM PISO INTERTRAVADO NA RUA SELMA RAFAEL PINTO, NO BAIRRO SANTA DELMIRA."
    },
    {
      "protocolo": "000680",
      "data": "11/03/2024 09:38:59",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t562\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR O CAPEAMENTO ASFÁLTICO NO PROLOGAMENTO DA AV. RIO BRANCO, PASSANDO PELA ESTRADA DA RAIZ, WILSON ROSADO, LOTEAMENTO JARDINS ATÉ CHEGAR NA NOVA MOSSORÓ."
    },
    {
      "protocolo": "000681",
      "data": "11/03/2024 09:39:31",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t563\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO QUE ENCAMINHE AO SETOR COMPETE PROVIDENCIAR A CONSTRUÇÃO DA PRAÇA DA POESIA, POETA ANTÔNIO FRANCISCO, NA RUA ANTÔNIO DELMIRO, BAIRRO LAGOA DO MATO."
    },
    {
      "protocolo": "000682",
      "data": "11/03/2024 09:40:02",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t564\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR REPARO NA ILUMINAÇÃO PÚBLICA, MANUTENÇÃO E SUBSTITUIÇÃO DAS LÂMPADAS QUEIMADAS NA AV. BELEZA DE JESUS, CONJUNTO SANTA JÚLIA."
    },
    {
      "protocolo": "000683",
      "data": "11/03/2024 09:40:48",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t565\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, A EXM. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A IMPLEMENTAÇÃO DE CICLOFAIXAS NA AV. JERÔNIMO DIX-NEUF ROSADO."
    },
    {
      "protocolo": "000684",
      "data": "11/03/2024 09:41:21",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t566\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, A INTENSIFICAÇÃO DOS AGENTES DE COMBATE A ENDEMIAS NOS BAIRROS."
    },
    {
      "protocolo": "000685",
      "data": "11/03/2024 09:42:30",
      "autor": "lawrence-amorim",
      "tipo": "PDL\n\t\t\t\t\t\t032\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TITULO DE CIDADÃO MOSSOROENSE A SRA. MARIA DO CARMO ADOUR VASCONCELOS"
    },
    {
      "protocolo": "000686",
      "data": "11/03/2024 09:43:11",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t567\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA FRANCISCA DE FRANÇA DO NASCIMENTO, ILHA DE SANTA LUZIA, CEP 59625-083."
    },
    {
      "protocolo": "000687",
      "data": "11/03/2024 09:44:07",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t568\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON LEANDRO BEZERRA SILVA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A COMPLETA PAVIMENTAÇÃO DA RUA TORE, PLANALTO TREZE DE MAIO, CEP 59631-390."
    },
    {
      "protocolo": "000688",
      "data": "11/03/2024 09:45:39",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t569\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA LÚCIA LUZIA MOURA, ALTO DO SUMARÉ, CEP 59633-850."
    },
    {
      "protocolo": "000689",
      "data": "11/03/2024 09:46:11",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t570\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA AVENIDA DOUTOR ALMIR DE ALMEIDA CASTRO, CENTRO, CEP 59600-010."
    },
    {
      "protocolo": "000690",
      "data": "11/03/2024 09:46:45",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t571\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA LOURIVAL CAETANO FERREIRA, ALTO DO SUMARÉ, CEP 59633-710."
    },
    {
      "protocolo": "000691",
      "data": "11/03/2024 09:52:16",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t572\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA, RN, QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA FRANCISCO GOMES NO BAIRRO AEROPORTO II, MOSSORÓ,RN"
    },
    {
      "protocolo": "000692",
      "data": "11/03/2024 09:52:24",
      "autor": "tony-fernandes",
      "tipo": "PLCL\n\t\t\t\t\t\t002\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "ACRESCENTA INCISO XI AO ART. 87 DA LEI COMPLEMENTAR Nº 29, DE 16 DE DEZEMBRO DE 2008, PARA GARANTIR LICENÇA POR ATÉ TRÊS DIAS CONSECUTIVOS, A CADA MÊS, ÀS SERVIDORAS QUE COMPROVEM SINTOMAS GRAVES ASSOCIADOS AO FLUXO MENSTRUAL."
    },
    {
      "protocolo": "000693",
      "data": "11/03/2024 09:53:35",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t573\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A LIMPEZA DA RUA PAULO JUNIOR PEREIRA MAIA, BAIRRO BELA VISTA."
    },
    {
      "protocolo": "000694",
      "data": "11/03/2024 09:54:01",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t574\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR O\r\nCALÇAMENTO  DA RUA FRANCISCA RAIMUNDA FERRIERA, BAIRRO PARQUE UNIVERSITARIO."
    },
    {
      "protocolo": "000695",
      "data": "11/03/2024 09:55:46",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t575\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A\r\nPAVIMENTAÇÃO ASFÁLTICA DA RUA MANOEL FREIRE, BAIRRO BOA VISTA."
    },
    {
      "protocolo": "000696",
      "data": "11/03/2024 09:56:32",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t576\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A\r\nPAVIMENTAÇÃO ASFÁLTICA DA RUA MANOEL PAULINO, BAIRRO AEROPORTO."
    },
    {
      "protocolo": "000697",
      "data": "11/03/2024 09:57:10",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t577\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A\r\nPAVIMENTAÇÃO ASFÁLTICA DA RUA SEVERINO PRAXEDES SOBRINHO, BAIRRO BOA VISTA."
    },
    {
      "protocolo": "000698",
      "data": "11/03/2024 09:58:22",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t578\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR O\r\nCALÇAMENTO  DA RUA JOSE SATURNINO DO REGO, BAIRRO BELA VISTA"
    },
    {
      "protocolo": "000699",
      "data": "11/03/2024 09:59:03",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t579\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR O\r\nCALÇAMENTO  DA RUA JUSTINO JUNIOR, BAIRRO SANTA DELMIRA."
    },
    {
      "protocolo": "000700",
      "data": "11/03/2024 09:59:54",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t580\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR O\r\nCALÇAMENTO  DA RUA JULIA SANTILHA NOGUEIRA, BAIRRO ITAPETINGA."
    },
    {
      "protocolo": "000701",
      "data": "11/03/2024 10:00:26",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t581\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR O\r\nCALÇAMENTO  DA RUA PAULO JUNIOR PEREIRA MAIA, BAIRRO BELA VISTA."
    },
    {
      "protocolo": "000702",
      "data": "11/03/2024 10:03:00",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t582\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A PAVIMENTAÇÃO ASFÁLTICA\r\nDA RUA TIRADENTES, BAIRRO ALTO DA\r\nCONCEIÇÃO."
    },
    {
      "protocolo": "000703",
      "data": "11/03/2024 10:03:31",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t583\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A PAVIMENTAÇÃO ASFÁLTICA\r\nDA RUA ANTÔNIO FRANCISCO DOS REIS,\r\nBAIRRO ALTO DA CONCEIÇÃO"
    },
    {
      "protocolo": "000704",
      "data": "11/03/2024 10:04:05",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t584\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA TEREZA LEITE BAIRRO\r\nNOVA BETÂNIA."
    },
    {
      "protocolo": "000705",
      "data": "11/03/2024 10:05:52",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t585\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE \r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO \r\nA PARALELEPÍPEDO NA RUA PROFESSOR ONOFRE \r\nLOPES BAIRRO DOM JAIME CAMARA"
    },
    {
      "protocolo": "000706",
      "data": "11/03/2024 10:06:31",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t586\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE PAVIMENTAÇÃO COM PISO\r\nINTERTRAVADO NA RUA EUZIRA SILVEIRA DE\r\nOLIVEIRA, BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "000707",
      "data": "11/03/2024 10:09:05",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t587\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A PAVIMENTAÇÃO ASFÁLTICA\r\nDA AVENIDA BRIGADEIRO SALEMA, BAIRRO\r\nALTO DE SÃO MANOEL"
    },
    {
      "protocolo": "000708",
      "data": "11/03/2024 10:10:07",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t588\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE PAVIMENTAÇÃO COM PISO\r\nINTERTRAVADO NA RUA BEATRIZ GURGEL, BAIRRO\r\nSANTO ANTÔNIO"
    },
    {
      "protocolo": "000709",
      "data": "11/03/2024 10:10:36",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t589\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA APODI BAIRRO NOVA\r\nMOSSORÓ."
    },
    {
      "protocolo": "000710",
      "data": "11/03/2024 10:11:03",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t590\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE PAVIMENTAÇÃO COM PISO\r\nINTERTRAVADO NA RUA PAULO LEITE PINTO,\r\nBAIRRO ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "000711",
      "data": "11/03/2024 10:18:21",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t591\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Nísia Santiago, no Bairro Abolição IV."
    },
    {
      "protocolo": "000712",
      "data": "11/03/2024 10:18:58",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t592\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Manoel Beata, no Bairro Abolição III."
    },
    {
      "protocolo": "000713",
      "data": "11/03/2024 10:19:26",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t593\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Raimundo Clesio Lins Barbosa, no Bairro Pousada dos Thermas."
    },
    {
      "protocolo": "000714",
      "data": "11/03/2024 10:19:56",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t594\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Raimundo Cantidio, no Bairro Alto de São Manoel."
    },
    {
      "protocolo": "000715",
      "data": "11/03/2024 10:20:22",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t595\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Cícero Aires de Lina, no Bairro Alto de Aeroporto I."
    },
    {
      "protocolo": "000716",
      "data": "11/03/2024 10:26:53",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t596\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Prof. Aleixo Prates da Silva , no Bairro Alto de São Manoel."
    },
    {
      "protocolo": "000717",
      "data": "11/03/2024 10:27:24",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t597\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Firmino José de Oliveira , no Bairro Abolição III."
    },
    {
      "protocolo": "000718",
      "data": "11/03/2024 10:27:52",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t598\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Frei Miguelinho, no Bairro Nova Betânia."
    },
    {
      "protocolo": "000719",
      "data": "11/03/2024 10:28:21",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t599\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Higino Francisco Dantas, no Bairro Abolição I"
    },
    {
      "protocolo": "000720",
      "data": "11/03/2024 10:29:02",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t600\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Chiquinca de Germano, no Bairro Alto de São Manoel."
    },
    {
      "protocolo": "000721",
      "data": "11/03/2024 10:30:41",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t601\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA, QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA JOSÉ VALTER DE SOUZA NO BAIRRO AEROPORTO II, MOSSORÓ,RN."
    },
    {
      "protocolo": "000722",
      "data": "11/03/2024 10:31:20",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t602\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR RODRIGO LIMA, SECRETÁRIO DE INFRAESTRUTURA DO MUNICÍPIO DE MOSSORÓ, QUE PROMOVA A COMPLEMENTAÇÃO DA PAVIMENTAÇÃO DA RUA MARIA KELIA MAIA, NO BAIRRO AEROPORTO II, MOSSORÓ-RN."
    },
    {
      "protocolo": "000723",
      "data": "12/03/2024 08:49:19",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t603\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró que encaminhe ao setor competente providenciar  a reforma em sua totalidade da Praça de Alimentação Deputado Carlos Alberto de Souza, conhecida como Praça do Carcará, na Avenida Cunha da Mota, Centro."
    },
    {
      "protocolo": "000724",
      "data": "12/03/2024 08:49:53",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t604\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró que encaminhe ao setor competente providenciar    a reforma, a manutenção e a limpeza em sua totalidade da galeria que fica localizada na Travessa Pedro Velho, Santo Antônio."
    },
    {
      "protocolo": "000725",
      "data": "12/03/2024 08:50:42",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t605\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró que encaminhe ao setor competente providenciar    a reforma, a manutenção e a limpeza em sua totalidade da galeria que fica localizada na Rua Epitácio Pessoa, Santo Antônio."
    },
    {
      "protocolo": "000726",
      "data": "12/03/2024 08:51:51",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t606\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar o complemento da pavimentação a paralelepípedo da Rua Francisco Limão, Aeroporto."
    },
    {
      "protocolo": "000727",
      "data": "12/03/2024 08:54:40",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t607\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de implementação da calçada na Av. São Jerônimo, no trecho entre a rotatória e o viaduto do Santa Delmira."
    },
    {
      "protocolo": "000728",
      "data": "12/03/2024 08:55:10",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t608\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de reforma das paradas de ônibus presentes na comunidade Sussuarana, zona rural."
    },
    {
      "protocolo": "000729",
      "data": "12/03/2024 08:55:38",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t609\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de reforma na creche Noemia Borges, conjunto Nova Vida."
    },
    {
      "protocolo": "000730",
      "data": "12/03/2024 09:02:42",
      "autor": "Raério Cabeção",
      "tipo": "PDL\n\t\t\t\t\t\t033\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Concede título de cidadão mossoroense ao Senhor Washington Bell Marques da Silva."
    },
    {
      "protocolo": "000731",
      "data": "12/03/2024 09:03:20",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t610\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR, DENTRO DO PROGRAMA MOSSORÓ REALIZA, A PAVIMENTAÇÃO ASFÁLTICA NA RUA ANTÔNIO LUCAS BEZERRA, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000732",
      "data": "12/03/2024 09:03:48",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t611\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR, DENTRO DO PROGRAMA MOSSORÓ REALIZA, A PAVIMENTAÇÃO ASFÁLTICA NA RUA FRANCISCO PIO DA COSTA, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000733",
      "data": "12/03/2024 09:04:17",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t612\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR, DENTRO DO PROGRAMA MOSSORÓ REALIZA, A PAVIMENTAÇÃO ASFÁLTICA NA RUA MARIA DE MEDEIROS MIRANDA, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000734",
      "data": "12/03/2024 09:04:48",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t613\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR, DENTRO DO PROGRAMA MOSSORÓ REALIZA, A PAVIMENTAÇÃO ASFÁLTICA NA RUA ZECA MEDEIROS, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000735",
      "data": "12/03/2024 09:06:00",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t614\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR, DENTRO DO PROGRAMA MOSSORÓ REALIZA, A PAVIMENTAÇÃO ASFÁLTICA NA RUA SÃO JOSÉ, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000736",
      "data": "12/03/2024 09:17:48",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t615\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA MANOEL ANTONIO, ALTO DE SÃO MANOEL, MOSSORÓ/RN"
    },
    {
      "protocolo": "000737",
      "data": "12/03/2024 09:18:14",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t616\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA CADILLAC, NOVA MOSSORÓ, MOSSORÓ/RN."
    },
    {
      "protocolo": "000738",
      "data": "12/03/2024 09:18:49",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t617\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE TROCA DE SEMÁFOROS NO CRUZAMENTO DAS RUAS ANDERSON DUTRA COM AV. CENTENÁRIA, AEROPORTO 2, MOSSORÓ/RN"
    },
    {
      "protocolo": "000739",
      "data": "12/03/2024 09:19:15",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t618\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A LIMPEZA DA RUA VEREADOR JOSÉ LEITE, ILHA DE SANTA LUZIA, MOSSORÓ/RN."
    },
    {
      "protocolo": "000740",
      "data": "12/03/2024 09:25:15",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t619\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON LEANDRO BEZERRA SILVA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO ASFALTICA DA RUA MARIA SALÉM DUARTE, ABOLIÇÃO DOIS, CEP 59619-330."
    },
    {
      "protocolo": "000741",
      "data": "12/03/2024 09:25:44",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t620\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA MESTRE ANTÔNIO DO ROSÁRIO, PLANALTO TREZE DE MAIO, CEP 59631-520."
    },
    {
      "protocolo": "000742",
      "data": "12/03/2024 09:28:40",
      "autor": "paulo-igo",
      "tipo": "ESP\n\t\t\t\t\t\t001\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "EMENDA SUPRESSIVA AO PROJETO DE LEI ORDINÁRIO DO LEGISLATIVO Nº 020/2024, QUE DISPÕE SOBRE O ANIMAL DE ASSISTÊNCIA EMOCIONAL OU DE ASSISTÊNCIA DE SERVIÇO NO MUNICÍPIO DE MOSSORÓ E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000743",
      "data": "12/03/2024 09:40:58",
      "autor": "aislan-marckuty",
      "tipo": "PDL\n\t\t\t\t\t\t034\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DE HONRA AO MÉRITO FEMININO DA CÂMARA MUNICIPAL DE MOSSORÓ A SENHORA MARIA ANTONIA BATISTA DA SILVA."
    },
    {
      "protocolo": "000744",
      "data": "12/03/2024 09:41:16",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t621\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NO CRUZAMENTO DAS RUAS TERESINA COM JOSÉ VASCONCELOS DA MOTA,  SUMARÉ, MOSSORÓ/RN"
    },
    {
      "protocolo": "000745",
      "data": "12/03/2024 09:42:08",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t622\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Urbanismo, Meio Ambiente e Serviços Urbanos que providencie a limpeza e manutenção da rua Engenheiro Carlos Dumaresque, bairro Alto de São Manoel."
    },
    {
      "protocolo": "000746",
      "data": "12/03/2024 09:42:39",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t623\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Tore, bairro Planalto 13 de maio"
    },
    {
      "protocolo": "000747",
      "data": "12/03/2024 09:43:05",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t624\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Francisco Bezerra da Silva, bairro Planalto 13 de maio"
    },
    {
      "protocolo": "000748",
      "data": "12/03/2024 09:43:32",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t625\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Severino Tavares da Silva, bairro Abolição"
    },
    {
      "protocolo": "000749",
      "data": "12/03/2024 09:44:08",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t626\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Raimundo Jovino, bairro Alto de São Manoel."
    },
    {
      "protocolo": "000750",
      "data": "12/03/2024 09:44:45",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t627\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Antônio Nestor de Souza, bairro Dix-Sept Rosado."
    },
    {
      "protocolo": "000751",
      "data": "12/03/2024 09:45:16",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t628\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Mestre Baltazar Linhares, bairro Vingt Rosado."
    },
    {
      "protocolo": "000752",
      "data": "12/03/2024 09:56:38",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t035\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃ MOSSOROENSE DA CÂMARA MUNICIPAL DE MOSSORÓ A SRA. KARLLAS SANDRA COSTA LINS, E DÁ OUTRAS PROVIDÊNCIAS"
    },
    {
      "protocolo": "000753",
      "data": "12/03/2024 09:58:48",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t036\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃO MOSSOROENSE DA CÂMARA MUNICIPAL DE MOSSORÓ AO SR. FERNANDO CARVALHO DE OLIVEIRA, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000754",
      "data": "12/03/2024 10:00:23",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t037\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TROFÉU DE SEGURANÇA “PM FRANCISCO MARCOLINO SOBRINHO” FRUTO DO RESOLUÇÃO 08/2023, DA CÂMARA MUNICIPAL DE MOSSORÓ, À PESSOA DE FERNANDO CARVALHO DE OLIVEIRA."
    },
    {
      "protocolo": "000755",
      "data": "12/03/2024 10:01:55",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t038\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TROFÉU DE SEGURANÇA “PM FRANCISCO MARCOLINO SOBRINHO” FRUTO DO RESOLUÇÃO 08/2023, DA CÂMARA MUNICIPAL DE MOSSORÓ, À PESSOA DE AILTON VALCÁCER DE FREITAS."
    },
    {
      "protocolo": "000756",
      "data": "12/03/2024 10:14:19",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t629\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E PODA DE ÁRVORES  NA RUA IEDA RODRIGUES, DOM JAIME CÂMARA."
    },
    {
      "protocolo": "000757",
      "data": "12/03/2024 10:15:33",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t630\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA NA  RUA: PEDRO CHAVES BAIRRO: NOVA BETÂNIA."
    },
    {
      "protocolo": "000758",
      "data": "12/03/2024 10:16:47",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t631\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: CARLOS GOMES, BAIRRO: ABOLIÇÃO IV."
    },
    {
      "protocolo": "000759",
      "data": "12/03/2024 10:18:11",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t632\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: PEDRO CHAVES, BAIRRO: NOVA BETÂNIA."
    },
    {
      "protocolo": "000760",
      "data": "12/03/2024 10:19:35",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t633\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: MOISÉS DA COSTA LOPES, BAIRRO: NOVA BETÂNIA."
    },
    {
      "protocolo": "000761",
      "data": "12/03/2024 10:20:39",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t634\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: SEVERINO RAMOS VIEIRA, BAIRRO: SANTO ANTÔNIO."
    },
    {
      "protocolo": "000762",
      "data": "12/03/2024 10:21:35",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t635\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: SINHÁ NEGREIROS, BAIRRO: ABOLIÇÃO III."
    },
    {
      "protocolo": "000763",
      "data": "12/03/2024 10:22:33",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t636\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR  PAVIMENTAÇÃO COM PARALELEPÍPEDO NA RUA: FRANCISCO CANINDÉ DA SILVA, BAIRRO: AEROPORTO II."
    },
    {
      "protocolo": "000764",
      "data": "12/03/2024 10:23:30",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t637\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO RUA: FRASQUINHO DE AURÉLIO, BAIRRO:  PRESIDENTE COSTA E SILVA"
    },
    {
      "protocolo": "000765",
      "data": "12/03/2024 10:24:40",
      "autor": "Didi de Arnor",
      "tipo": "-",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: NICÁCIA COSTA DE  ARAÚJO, BAIRRO: SANTO ANTÔNIO."
    },
    {
      "protocolo": "000766",
      "data": "12/03/2024 10:24:41",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t638\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: NICÁCIA COSTA DE  ARAÚJO, BAIRRO: SANTO ANTÔNIO."
    },
    {
      "protocolo": "000767",
      "data": "12/03/2024 10:24:44",
      "autor": "lawrence-amorim",
      "tipo": "REQ\n\t\t\t\t\t\t056\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA OS PROJETOS DE DECRETOS LEGISLATIVOS QUE CONCEDEM HONRARIAS PARA A SESSÃO SOLENE EM ALUSÃO AO DIA INTERNACIONAL DA MULHER"
    },
    {
      "protocolo": "000768",
      "data": "12/03/2024 10:25:46",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t639\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA NA  RUA: CÍCERO GADÊ, BAIRRO: NOVA BETÂNIA."
    },
    {
      "protocolo": "000769",
      "data": "12/03/2024 10:27:00",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t640\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO ASFÁLTICA NA RUA: JEREMIAS DA ROCHA, BAIRRO: SANTO ANTÔNIO."
    },
    {
      "protocolo": "000770",
      "data": "12/03/2024 10:35:07",
      "autor": "lucas-magalhaes",
      "tipo": "IND\n\t\t\t\t\t\t641\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A OPERAÇÃO TAPA BURACO NA RUA ROSÁLIA FERNANDES PIMENTA, BAIRRO ALAMEDA DOS CAJUEIROS."
    },
    {
      "protocolo": "000771",
      "data": "12/03/2024 10:35:34",
      "autor": "lucas-magalhaes",
      "tipo": "IND\n\t\t\t\t\t\t642\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A OPERAÇÃO TAPA BURACO NA RUA TEÓFILO SARAIVA, BAIRRO ALAMEDA DOS CAJUEIROS."
    },
    {
      "protocolo": "000772",
      "data": "12/03/2024 10:36:03",
      "autor": "lucas-magalhaes",
      "tipo": "IND\n\t\t\t\t\t\t643\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A OPERAÇÃO TAPA BURACO NA RUA HERNANDES ALVES PEREIRA, BAIRRO ALAMEDA DOS CAJUEIROS."
    },
    {
      "protocolo": "000773",
      "data": "12/03/2024 10:36:28",
      "autor": "lucas-magalhaes",
      "tipo": "IND\n\t\t\t\t\t\t644\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A OPERAÇÃO TAPA BURACO NA RUA CÉLIA BARROSO, BAIRRO ALAMEDA DOS CAJUEIROS."
    },
    {
      "protocolo": "000774",
      "data": "12/03/2024 10:36:56",
      "autor": "lucas-magalhaes",
      "tipo": "IND\n\t\t\t\t\t\t645\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A OPERAÇÃO TAPA BURACO NA RUA ANTÔNIO ALCIVAN ALVES DA SILVA, BAIRRO ALAMEDA DOS CAJUEIROS."
    },
    {
      "protocolo": "000775",
      "data": "12/03/2024 10:37:35",
      "autor": "lucas-magalhaes",
      "tipo": "IND\n\t\t\t\t\t\t646\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A OPERAÇÃO TAPA BURACO NA RUA TORÉ, BAIRRO ALAMEDA DOS CAJUEIROS."
    },
    {
      "protocolo": "000776",
      "data": "12/03/2024 10:40:51",
      "autor": "lucas-magalhaes",
      "tipo": "IND\n\t\t\t\t\t\t647\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO SENHOR PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A RETIRADA DE POLDA DE ÁRVORES NA RUA SABINO MARCIEL JÚNIOR, BAIRRO DOM JAIME CÂMARA."
    },
    {
      "protocolo": "000777",
      "data": "12/03/2024 10:45:38",
      "autor": "paulo-igo",
      "tipo": "ESP\n\t\t\t\t\t\t002\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "EMENDA SUPRESSIVA AO PROJETO DE LEI ORDINÁRIO DO LEGISLATIVO Nº 242/2021, QUE NSTITUI O DIA MUNICIPAL DO DOADOR VOLUNTÁRIO DE SANGUE E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000778",
      "data": "12/03/2024 10:48:48",
      "autor": "paulo-igo",
      "tipo": "REQ\n\t\t\t\t\t\t057\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA APRECIAÇÃO DO PROJETO DE LEI ORDINÁRIO DO LEGISLATIVO Nº 242/2021 QUE INSTITUI O DIA MUNICIPAL DE DOADOR VOLUNTÁRIO DE SANGUE E DÁ OUTRAS PROVIDÊNCIAS"
    },
    {
      "protocolo": "000779",
      "data": "12/03/2024 11:00:02",
      "autor": "marleide-cunha",
      "tipo": "REQ\n\t\t\t\t\t\t058\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA APRECIAÇÃO DO PROJETO DE LEI ORDINÁRIA DO LEGISLATIVO N°38/2022, QUE INSTITUI NO CALENDÁRIO OFICIAL DO MUNICÍPIO DE MOSSORÓ O DIA MUNICIPAL MARIELLE FRANCO DE ENFRENTAMENTO À VIOLÊNCIA POLÍTICA CONTRA MULHERES NEGRAS, LGBTQIA+ E PERIFÉRICAS E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000780",
      "data": "12/03/2024 12:20:23",
      "autor": "Didi de Arnor",
      "tipo": "PLOL\n\t\t\t\t\t\t024\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INSTITUI o Dia Municipal do Motoboy, a ser comemorado anualmente em 27 de julho, na cidade de Mossoró e dá outras providências."
    },
    {
      "protocolo": "000781",
      "data": "12/03/2024 12:24:35",
      "autor": "Didi de Arnor",
      "tipo": "PLOL\n\t\t\t\t\t\t025\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "RESERVA VAGAS PARA MOTOBOYS NOS ESTACIONAMENTOS PÚBLICOS NA CIDADE DE MOSSORÓ E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000782",
      "data": "13/03/2024 09:16:40",
      "autor": "Genilson Alves",
      "tipo": "PDL\n\t\t\t\t\t\t039\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O PRÊMIO MULHERES EMPREENDEDORAS MOSSOROENSES A LEILIEN NATERCIA GURGEL NETA E JORDANY JANIELLE DA SILVA."
    },
    {
      "protocolo": "000783",
      "data": "13/03/2024 09:41:38",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t648\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A REALIZAÇÃO DE LIMPEZA DE CANTEIRO E PODA DE ÁRVORES NO BAIRRO PRESIDENTE COSTA E SILVA."
    },
    {
      "protocolo": "000784",
      "data": "13/03/2024 09:42:12",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t649\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A REALIZAÇÃO DO SERVIÇO DE “TAPA BURACO” NA RUA NEY PAULA DE SOUZA, BAIRRO AEROPORTO."
    },
    {
      "protocolo": "000785",
      "data": "13/03/2024 09:42:42",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t650\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, REPARAÇÃO TOTAL DO CALÇAMENTO DA RUA FRANCISCA VILANI DE OLIVEIRA, BAIRRO DOZE ANOS."
    },
    {
      "protocolo": "000786",
      "data": "13/03/2024 09:43:12",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t651\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, O SERVIÇO DE “TAPA BURACO” NA RUA CÉSAR LEITE, BAIRRO NOVA BETÂNIA."
    },
    {
      "protocolo": "000787",
      "data": "13/03/2024 09:43:42",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t652\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, REPARO EM PAVIMENTAÇÃO ASFÁLTICA NA MARGINAL DA AVENIDA PRESIDENTE DUTRA, EM TRECHO LOCALIZADO ENTRE O POSTO PLANALTO E A PARADA DE ÔNIBUS COLETIVO, ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "000788",
      "data": "13/03/2024 09:45:50",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t653\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE RESTAURAÇÃO DE CALÇAMENTO NA RUA RAIMUNDO GUIRLHERME, BAIRRO AEROPORTO 01."
    },
    {
      "protocolo": "000789",
      "data": "13/03/2024 09:46:20",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t654\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALYSSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE RESTAURAÇÃO DE CALÇAMENTO NA RUA RAIMUNDO FALCÃO, BAIRRO ABOLIÇÃO 02."
    },
    {
      "protocolo": "000790    NULO",
      "data": "13/03/2024 09:46:46",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t655\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA GERAL E ROÇO DE MATO, PODAS E COLETAS DE GARRANCHO NO CEMITÉRIO ALAGOINHA, NA COMUNIDADE RURAL ALAGOINHA, ZONA RURAL DE MOSSORÓ/RN."
    },
    {
      "protocolo": "000791",
      "data": "13/03/2024 09:47:15",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t656\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA GERAL E ROÇO DE MATO, PODAS E COLETAS DE GARRANCHO NA UBS ELIAS HONORATO."
    },
    {
      "protocolo": "000792",
      "data": "13/03/2024 09:47:43",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t657\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA GERAL E ROÇO DE MATO, PODAS E COLETAS DE GARRANCHO NA ESCOLA MUNICIPAL ELIAS SALEM, LOCALIZADO NA COMUNIDADE ALAGOINHA, ZONA RURAL DE MOSSORÓ/RN."
    },
    {
      "protocolo": "000793",
      "data": "13/03/2024 09:50:33",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t658\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR ESTUDO DE VIABILIDADE TÉCNICA PARA CONSTRUÇÃO DE ACADEMIA DE SAÚDE NA COMUNIDADE APODI - APAMA (POLO MAISA)."
    },
    {
      "protocolo": "000794",
      "data": "13/03/2024 09:51:02",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t659\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE RESTAURAÇÃO DE CALÇAMENTO NA RUA FRANCISCO ERONILDES, BAIRRO AEROPORTO 01."
    },
    {
      "protocolo": "000795",
      "data": "13/03/2024 09:51:34",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t660\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE PAVIMENTAÇÃO ASFÁLTICA NA RUA ESPORTE FUTEBOL CLUBE, BAIRRO NOVA MOSSORÓ."
    },
    {
      "protocolo": "000796",
      "data": "13/03/2024 09:51:44",
      "autor": "paulo-igo",
      "tipo": "REQ\n\t\t\t\t\t\t059\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA APRECIAÇÃO DO PROJETO DE DECRETO LEGISLATIVO Nº 05/2024, 06/2024, 07/2024, 08/2024 E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000797",
      "data": "13/03/2024 09:52:02",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t661\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE RESTAURAÇÃO DE CALÇAMENTO NA RUA JOSÉ MOZART EMENESGAL, BAIRRO SANTA DELMIRA."
    },
    {
      "protocolo": "000798",
      "data": "13/03/2024 09:52:34",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t662\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE RESTAURAÇÃO DE CALÇAMENTO NA RUA FRANCISCO IGINO DANTAS,BAIRRO ABOLIÇÃO 01."
    },
    {
      "protocolo": "000799",
      "data": "13/03/2024 09:57:52",
      "autor": "Genilson Alves",
      "tipo": "REQ\n\t\t\t\t\t\t060\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA O PROJETO DE DECRETO LEGISLATIVO N° 39, DE 13 DE MARÇO DE 2024"
    },
    {
      "protocolo": "000800",
      "data": "13/03/2024 10:21:18",
      "autor": "aislan-marckuty",
      "tipo": "REQ\n\t\t\t\t\t\t061\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA O PROJETO DE LEI ORDINÁRIA DO LEGISLATIVO N° 223/2021."
    },
    {
      "protocolo": "000801",
      "data": "13/03/2024 13:01:51",
      "autor": "omar-nogueira",
      "tipo": "PLOL\n\t\t\t\t\t\t027\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Dispõe sobre a criação da ajuda de custo para os Atiradores do Tiro de Guerra 07-010 sediados no município de Mossoró e dá outras providências."
    },
    {
      "protocolo": "000802",
      "data": "14/03/2024 08:30:55",
      "autor": "omar-nogueira",
      "tipo": "PLOL\n\t\t\t\t\t\t026\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Dispõe sobre a criação da ajuda de custo para os Atiradores do Tiro de Guerra 07-010 sediados no município de Mossoró e dá outras providências."
    },
    {
      "protocolo": "000803",
      "data": "14/03/2024 08:40:09",
      "autor": "omar-nogueira",
      "tipo": "REQ\n\t\t\t\t\t\t062\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUEIRO NOS TERMOS REGIMENTAIS AO EXMO. SR RODRIGO LIMA, SECRETÁRIO MUNICIPAL DE INFRAESTRUTURA DE MOSSORÓ INFORMAÇÕES ACERCA DE QUANTO FOI GASTO NA REFORMA DO TEATRO MUNICIPAL DIX-HUIT ROSADO NO MUNICÍPIO DE MOSSORÓ."
    },
    {
      "protocolo": "000804",
      "data": "14/03/2024 09:02:43",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t663\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA FRANCISCO SOUTO, BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "000805",
      "data": "14/03/2024 09:03:23",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t664\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA RODRIGUES ALVES, BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "000806",
      "data": "14/03/2024 09:03:57",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t665\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA SANTA MARIA, BAIRRO ABOLIÇÃO"
    },
    {
      "protocolo": "000807",
      "data": "14/03/2024 09:04:51",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t666\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA FRANCISCO FERREIRA BEZERRA, BAIRRO NOVA BETANIA."
    },
    {
      "protocolo": "000808",
      "data": "14/03/2024 09:05:57",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t667\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE MELHORIA VIÁRIA E RECAPEAMENTO ASFÁLTICO NA RUA CARINA DE ALMEIDA COSTA, INSCRITA NO CEP 59.612-030, BAIRRO NOVA BETANIA."
    },
    {
      "protocolo": "000809",
      "data": "14/03/2024 09:08:16",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t668\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE MELHORIA VIÁRIA E RECAPEAMENTO ASFÁLTICO NA RUA FRANCISCO NOGUEIRA MONTE, INSCRITA NO CEP 59.612-140, BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "000810",
      "data": "14/03/2024 09:08:53",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t669\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO CONCLUSÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA GABRIEL BATISTA DE SOUSA, BAIRRO: NOVA BETANIA."
    },
    {
      "protocolo": "000811",
      "data": "14/03/2024 09:09:36",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t670\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO CONCLUSÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA DOM JOSÉ MEDEIROS LEITE, BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "000812",
      "data": "14/03/2024 09:10:54",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t671\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA RAIMUNDO FALCÃO, BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "000813    NULO",
      "data": "14/03/2024 09:11:23",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t672\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE TAPA BURACO RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA OLIVEIRA COSTA, BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "000814",
      "data": "14/03/2024 11:36:21",
      "autor": "Allyson Bezerra",
      "tipo": "PLOE\n\t\t\t\t\t\t097\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Projeto de Lei nº. 97, de 12 de março de 2024, o qual denomina o Complexo Esportivo, localizado no bairro Planalto Treze de Maio, zona urbana de Mossoró."
    },
    {
      "protocolo": "000815",
      "data": "15/03/2024 10:52:13",
      "autor": "edson-carlos",
      "tipo": "PLOL\n\t\t\t\t\t\t028\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Institui a Campanha Alerta Dengue no Município de Mossoró."
    },
    {
      "protocolo": "000816",
      "data": "15/03/2024 10:54:05",
      "autor": "edson-carlos",
      "tipo": "PLOL\n\t\t\t\t\t\t029\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Institui no calendário oficial municipal de Mossoró, o Dia do Vigilante, a ser realizado e comemorado anualmente no dia 20 do mês de Junho, e dá outras providências."
    },
    {
      "protocolo": "000817",
      "data": "15/03/2024 10:55:28",
      "autor": "edson-carlos",
      "tipo": "REQ\n\t\t\t\t\t\t063\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Requeiro nos Termos Regimentais, Moção de Aplauso e Parabenização aos alunos e profissionais da Escola Municipal Neci Campo na Comunidade da Jurema que completou 22 anos de atuação educacional no último dia 08 de março deste ano."
    },
    {
      "protocolo": "000818",
      "data": "15/03/2024 11:00:41",
      "autor": "edson-carlos",
      "tipo": "PLOL\n\t\t\t\t\t\t030\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Dispõe sobre a Acessibilidade das Pessoas com Deficiência ou Mobilidade Reduzida aos Serviços de Aplicativos de Transporte Particular de Passageiros no Âmbito do Município de Mossoró."
    },
    {
      "protocolo": "000819",
      "data": "15/03/2024 11:02:19",
      "autor": "edson-carlos",
      "tipo": "REQ\n\t\t\t\t\t\t064\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Requeiro nos Termos Regimentais, a Realização de Sessão Solene para Entrega de Títulos e Moções em Homenagem aos Vigilantes do Município de Mossoró no dia 21 de junho deste ano."
    },
    {
      "protocolo": "000820",
      "data": "15/03/2024 11:13:39",
      "autor": "Francisco Carlos",
      "tipo": "PDL\n\t\t\t\t\t\t040\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃ MOSSOROENSE A SENHORA MARIA JOSÉ BATISTA."
    },
    {
      "protocolo": "000821",
      "data": "18/03/2024 08:16:54",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t673\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DE ROÇO E CAPINAGEM NA TRAVESSA ROBERTO DE FREITAS FIALHO, BAIRRO REDENÇÃO."
    },
    {
      "protocolo": "000822",
      "data": "18/03/2024 08:18:28",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t674\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DE RECUPERAÇÃO DE PAVIMENTAÇÃO ASFÁLTICA NA RUA JAGUAR, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "000823",
      "data": "18/03/2024 08:19:34",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t675\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DE RECUPERAÇÃO BRIPAR NA RUA CORONEL GURGEL, PRÓXIMO A OFICINA DEHON E FILHOS, BAIRRO ALTO DA CONCEIÇÃO."
    },
    {
      "protocolo": "000824",
      "data": "18/03/2024 08:20:54",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t676\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA JEEP, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "000825",
      "data": "18/03/2024 08:22:12",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t677\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DE ROÇO E CAPINAGEM NA TRAVESSA PEDRO CATIGUEIRA, BAIRRO SANTA DELMIRA."
    },
    {
      "protocolo": "000826",
      "data": "18/03/2024 08:24:33",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t678\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró que encaminhe ao setor competente providenciar  a reforma em sua totalidade da Praça Bento Praxedes, conhecida como Praça do Relógio. Centro."
    },
    {
      "protocolo": "000827",
      "data": "18/03/2024 08:25:54",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t679\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a pavimentação asfáltica na rua Emílio Castelar, Barrocas."
    },
    {
      "protocolo": "000828",
      "data": "18/03/2024 08:26:59",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t680\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a pavimentação asfáltica na rua Maximiniano Urbano de Sales, Barrocas."
    },
    {
      "protocolo": "000829",
      "data": "18/03/2024 08:38:17",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t681\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA A PAVIMENTAÇÃO ASFÁLTICA DA RUA EMÍLIO CASTELAR, SANTO ANTÔNIO."
    },
    {
      "protocolo": "000830",
      "data": "18/03/2024 08:40:11",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t682\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA A PAVIMENTAÇÃO ASFÁLTICA DA RUA JOAQUIM AFONSO, PLANALTO 13 DE MAIO."
    },
    {
      "protocolo": "000831",
      "data": "18/03/2024 08:44:11",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t683\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA FRANCISCO CHAGAS DO NASCIMENTO, BAIRRO BELA VISTA."
    },
    {
      "protocolo": "000832",
      "data": "18/03/2024 08:44:45",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t684\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR ALLYSON BEZERRA  PREFEITO DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA JOÃO WILTON DE PAIVA NO BAIRRO BELA VISTA."
    },
    {
      "protocolo": "000833",
      "data": "18/03/2024 08:45:14",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t685\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR RODRIGO LIMA, SECRETÁRIO DE INFRAESTRUTURA DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA A PAVIMENTAÇÃO ASFÁLTICA DA RUA PRESIDENTE CASTELO BRANCO,BAIRRO BARROCAS ."
    },
    {
      "protocolo": "000834",
      "data": "18/03/2024 08:45:52",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t686\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA MANOEL ALVES DE SANTANA, BAIRRO BELA VISTA."
    },
    {
      "protocolo": "000835",
      "data": "18/03/2024 08:46:26",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t687\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR SECRETÁRIO DE SERVIÇOS URBANOS MIGUEL ROGÉRIO DE MELO DE MOSSORÓ, QUE PROMOVA A LIMPEZA E CAPINAGEM E PODA DAS ÁRVORES NA PRAÇA DOM JOÃO COSTA NO BAIRRO SANTO ANTÔNIO ."
    },
    {
      "protocolo": "000836",
      "data": "18/03/2024 08:49:17",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t688\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA A PAVIMENTAÇÃO ASFÁLTICA DA RUA SEBASTIÃO DIAS, NOVA BETÂNIA."
    },
    {
      "protocolo": "000837",
      "data": "18/03/2024 08:50:21",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t689\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA A PAVIMENTAÇÃO ASFÁLTICA DA RUA VELHO DARICO, DOZE ANOS."
    },
    {
      "protocolo": "000838",
      "data": "18/03/2024 08:51:40",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t690\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA A PAVIMENTAÇÃO ASFÁLTICA DO ASSENTAMENTO CORDÃO DE SOMBRA I, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "000839",
      "data": "18/03/2024 08:54:03",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t691\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Limpeza e Roçagem de Mato da Praça das Cobras Bairro Santa Delmira."
    },
    {
      "protocolo": "000840",
      "data": "18/03/2024 08:54:26",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t692\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR REFORMA DA PRAÇA VINICIUS BEZERRA, BELO HORIZONTE."
    },
    {
      "protocolo": "000841",
      "data": "18/03/2024 08:54:54",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t693\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Terraplanagem e Apiçarramento das Comunidades Rurais Paulo Freire e Curral de Baixo."
    },
    {
      "protocolo": "000842",
      "data": "18/03/2024 08:55:24",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t694\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Complementação Asfáltica das Ruas Marechal Hermes e Nilo Peçanha Bairro Bom Jardim."
    },
    {
      "protocolo": "000843",
      "data": "18/03/2024 08:55:48",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t695\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE REPARO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA ALZENEIDE LOPES DO RÉGO, NOVA BETÂNIA."
    },
    {
      "protocolo": "000844",
      "data": "18/03/2024 08:56:13",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t696\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Pintura e Manutenção da Unidade de Saúde Cid Salem Bairro Abolição IV."
    },
    {
      "protocolo": "000845",
      "data": "18/03/2024 08:59:32",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t697\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE REPARO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA ANTÔNIO RODRIGUES DO MONTE, REDENÇÃO."
    },
    {
      "protocolo": "000846",
      "data": "18/03/2024 09:00:18",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t698\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de pavimentação na Rua Francisco Limão da Silva, bairro Aeroporto II."
    },
    {
      "protocolo": "000847",
      "data": "18/03/2024 09:00:43",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t699\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE REPARO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA DOM PEDRO II, PAREDÕES."
    },
    {
      "protocolo": "000848",
      "data": "18/03/2024 09:01:04",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t700\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de ampliação da Unidade Básica de Saúde Piquiri, na comunidade Piquiri."
    },
    {
      "protocolo": "000849",
      "data": "18/03/2024 09:01:50",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t701\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de reforma na Escola Municipal Adolfo Sabino da Silva, comunidade Cabelo de Negro."
    },
    {
      "protocolo": "000850",
      "data": "18/03/2024 09:02:04",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t702\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE REPARO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA HIGINO FRANCISCO DANTAS, ABOLIÇÃO."
    },
    {
      "protocolo": "000851",
      "data": "18/03/2024 09:02:19",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t703\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de recuperação da pavimentação na Rua Campos Sales, Abolição I."
    },
    {
      "protocolo": "000852",
      "data": "18/03/2024 09:02:53",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t704\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de reforma na Escola Municipal Francisco de Assis Nogueira, na comunidade Sussuarana."
    },
    {
      "protocolo": "000853",
      "data": "18/03/2024 09:04:44",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t705\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA MARIA FERREIRA DE AZEVEDO, CENTRO, MOSSORÓ/RN"
    },
    {
      "protocolo": "000854",
      "data": "18/03/2024 09:05:10",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t706\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A CONSTRUÇÃO DO CALÇAMENTO DA RUA MANOEL RICARDO DE SOUZA, AEROPORTO, MOSSORÓ/RN."
    },
    {
      "protocolo": "000855",
      "data": "18/03/2024 09:05:40",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t707\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A CONSTRUÇÃO DO CALÇAMENTO DA RUA ESPANHA, AEROPORTO, MOSSORÓ/RN."
    },
    {
      "protocolo": "000856",
      "data": "18/03/2024 09:06:10",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t708\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A CONSTRUÇÃO DO CALÇAMENTO DA RUA AURELIANO RUFINO, AEROPORTO, MOSSORÓ/RN."
    },
    {
      "protocolo": "000857",
      "data": "18/03/2024 09:06:37",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t709\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA ALEXANDRE BARAÚNA, PAREDÕES, MOSSORÓ/RN"
    },
    {
      "protocolo": "000858",
      "data": "18/03/2024 09:08:18",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t710\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A LIMPEZA DA RUA JULIA SANTILHA NOGUEIRA, BAIRRO ITAPETINGA."
    },
    {
      "protocolo": "000859",
      "data": "18/03/2024 09:08:43",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t711\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A LIMPEZA DA RUA MARIA CLARA DA CONCEIÇÃO, BAIRRO POUSADA DOS THERMAS."
    },
    {
      "protocolo": "000860",
      "data": "18/03/2024 09:09:18",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t712\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR A LIMPEZA DA RUA VICENCIA LOPES RODRIGUES, BAIRRO BOA VISTA."
    },
    {
      "protocolo": "000861",
      "data": "18/03/2024 09:10:46",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t713\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR O\r\nCALÇAMENTO  DA RUA FRANCISCO BENÍCIO NUNES, BAIRRO AEROPORTO."
    },
    {
      "protocolo": "000862",
      "data": "18/03/2024 09:11:14",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t714\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO\r\nMUNICIPAL QUE DETERMINE AO\r\nSETOR COMPETENTE\r\nPROVIDENCIAR O\r\nCALÇAMENTO  DA RUA RAIMUNDO GURGEL DA NOBREGA, BAIRRO BOM PASTOR."
    },
    {
      "protocolo": "000863",
      "data": "18/03/2024 09:24:11",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t715\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DE ROÇO E CAPINAGEM NA RUA JOMAR DA SILVEIRA, BAIRRO REDENÇÃO."
    },
    {
      "protocolo": "000864",
      "data": "18/03/2024 09:25:15",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t716\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA TV DO SESC, PRÓXIMO A CASA DO ESTUDANTE, BAIRRO NOVA BETÂNIA."
    },
    {
      "protocolo": "000865",
      "data": "18/03/2024 09:26:12",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t717\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE FAÇA A MELHORIA DAS ESTRADAS VICINAIS QUE INTERLIGAM A COMUNIDADE LAGOA DO XAVIER AO CENTRO URBANO DE NOSSO MUNICÍPIO."
    },
    {
      "protocolo": "000866",
      "data": "18/03/2024 09:26:20",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t718\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA 30 DE SETEMBRO, BAIRRO CENTRO."
    },
    {
      "protocolo": "000867",
      "data": "18/03/2024 09:27:27",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t719\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE A PROVIDÊNCIA DE REALIZAR RECAPEAMENTO ASFÁLTICO DE TODA EXTENSÃO DAS RUAS ZEUS E MANOEL BALBINO, BAIRRO BOM JESUS."
    },
    {
      "protocolo": "000868",
      "data": "18/03/2024 09:27:37",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t720\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA AUTA DE SOUZA, BAIRRO CENTRO."
    },
    {
      "protocolo": "000869",
      "data": "18/03/2024 09:28:06",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t041\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃO MOSSOROENSE DA CÂMARA MUNICIPAL DE MOSSORÓ AO SR. ANTÔNIO EÍLSON CARLOS DANTAS, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000870",
      "data": "18/03/2024 09:28:36",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t721\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DE RECUPERAÇÃO DE PAVIMENTAÇÃO ASFÁLTICA NA RUA FIAT, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "000871",
      "data": "18/03/2024 09:29:32",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t722\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DE CANTEIROS, SUMIDOUROS E BUEIROS DA AV. RIO BANCO."
    },
    {
      "protocolo": "000872",
      "data": "18/03/2024 09:30:00",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t723\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA E MANUTENÇÃO DA PRAÇA NO ENTORNO DA UBS JOAQUIM SALDANHA, NA ESTRADA DA RAIZ."
    },
    {
      "protocolo": "000873",
      "data": "18/03/2024 09:30:31",
      "autor": "Zé Peixeiro",
      "tipo": "-",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A REVITALIZAÇÃO DO EQUIPAMENTO ARTE DA TERRA."
    },
    {
      "protocolo": "000874",
      "data": "18/03/2024 09:30:31",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t724\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A REVITALIZAÇÃO DO EQUIPAMENTO ARTE DA TERRA."
    },
    {
      "protocolo": "000875",
      "data": "18/03/2024 09:30:58",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t042\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃO MOSSOROENSE DA CÂMARA MUNICIPAL DE MOSSORÓ AO SR. JOSÉ ROBERTO ALBUQUERQUE CORREIA LIMA, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000876",
      "data": "18/03/2024 09:31:02",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t725\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR O CALÇAMENTO DA RUA 10 DE DEZEMBRO, LOCALIZADO NO BAIRRO ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "000877",
      "data": "18/03/2024 09:31:32",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t726\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A MANUTENÇÃO COMO LIMPEZA DE LIXO E ENTULHO NA RUA 6 DE JANEIRO, BAIRRO SANTO ANTONIO."
    },
    {
      "protocolo": "000878",
      "data": "18/03/2024 09:33:02",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t043\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DO MÉRITO EDUCACIONAL “PROF. SÓLON MOURA” FRUTO DA RESOLUÇÃO 01/1984, DA CÂMARA MUNICIPAL DE MOSSORÓ, À PESSOA DE ISAIAS GONÇALVES FERREIRA LIMA."
    },
    {
      "protocolo": "000879",
      "data": "18/03/2024 09:33:34",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t727\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA MANOEL HERMELINO DOS SANTOS, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000880",
      "data": "18/03/2024 09:34:46",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t728\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA CLAUDIONOR GONÇALVES DOS SANTOS, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000881",
      "data": "18/03/2024 09:35:25",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t729\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA LEVANILSON DUARTE MAIA, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000882",
      "data": "18/03/2024 09:36:03",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t730\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA ESTUDANTE CLEUMA BEZERRA TEIXEIRA, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000883",
      "data": "18/03/2024 09:36:50",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t731\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA BRASILIANA DE JESUS, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000884",
      "data": "18/03/2024 09:38:30",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t732\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A CONSTRUÇÃO DE PONTO DE ÔNIBUS NA RUA CEL. GURGEL, EM FRENTE AO CANTO DA MODA."
    },
    {
      "protocolo": "000885",
      "data": "18/03/2024 09:39:04",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t733\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, A EXMA. PREFEITA ROSALBA CIARLINE ROSADO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA DONA DOLORES DA ESCÓSSIA."
    },
    {
      "protocolo": "000886",
      "data": "18/03/2024 09:39:32",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t734\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A MANUTENÇÃO COMO LIMPEZA DE LIXO E ENTULHO NA RUA EDINOR LIMA DE MOURA, BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "000887",
      "data": "18/03/2024 09:40:00",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t735\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A IMPLEMENTAÇÃO DE BICICLETÁRIOS EM PONTOS ESTRATÉGICOS, NO CENTRO DA CIDADE."
    },
    {
      "protocolo": "000888",
      "data": "18/03/2024 09:40:27",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t736\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DO DE ÁGUAS RESIDUAIS NA RUA MAXIMILIANO URBANO SALES."
    },
    {
      "protocolo": "000889",
      "data": "18/03/2024 09:42:06",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t737\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA SÍLVIO PEDROSA, DOZE ANOS, CEP 59603-240."
    },
    {
      "protocolo": "000890",
      "data": "18/03/2024 09:42:31",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t738\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA EDUARDO MEDEIROS, NOVA BETÂNIA, CEP 59612-122."
    },
    {
      "protocolo": "000891",
      "data": "18/03/2024 09:43:00",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t739\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A COMPLETA PAVIMENTAÇÃO ASFÁLTICA DA RUA JOÃO LEITE, BOA VISTA, CEP 59605-190."
    },
    {
      "protocolo": "000892",
      "data": "18/03/2024 09:43:30",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t740\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A COMPLETA PAVIMENTAÇÃO ASFÁLTICA DA RUA JOSÉ SATURNINO DO REGO, BELA VISTA, CEP 59612-058."
    },
    {
      "protocolo": "000893",
      "data": "18/03/2024 09:44:13",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t741\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA SINHÁ NEGREIROS, ABOLIÇÃO, CEP 59612-690."
    },
    {
      "protocolo": "000894",
      "data": "18/03/2024 09:47:44",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t742\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA MAJOR ROMÃO, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000895",
      "data": "18/03/2024 09:48:14",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t743\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA PEDRO GOMES DE OLIVEIRA, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000896",
      "data": "18/03/2024 09:48:46",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t744\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA VITOR DE OLIVEIRA, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000897",
      "data": "18/03/2024 09:49:34",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t745\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA EUFRÁSIO DE OLIVEIRA, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000898",
      "data": "18/03/2024 09:50:05",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t746\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA CAPITÃO LUIZ FIRMINO, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "000899",
      "data": "18/03/2024 09:54:03",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t747\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR SECRETÁRIO DE SERVIÇOS URBANOS MIGUEL ROGÉRIO DE MELO DE MOSSORÓ, QUE PROMOVA A LIMPEZA E CAPINAGEM E PODA DAS ÁRVORES EM TODA EXTENSÃO DA AVENIDA MOTA NETO NO BAIRRO OURO NEGRO ."
    },
    {
      "protocolo": "000900",
      "data": "18/03/2024 09:54:36",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t748\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR SECRETÁRIO DE INFRAESTRUTURA RODRIGO LIMA, QUE PROMOVA A COMPLEMENTAÇÃO DA PAVIMENTAÇÃO  DA RUA LETÍCIA ARMINDA DE MELO  NO BAIRRO AEROPORTO II."
    },
    {
      "protocolo": "000901",
      "data": "18/03/2024 09:55:01",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t749\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA, QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA MARINA DE SOUZA, BAIRRO BELA VISTA, MOSSORÓ, RN."
    },
    {
      "protocolo": "000902",
      "data": "18/03/2024 09:55:32",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t750\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA,  QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA MUNDINHO CIRILINO, BAIRRO BELA VISTA, MOSSORÓ, RN."
    },
    {
      "protocolo": "000903",
      "data": "18/03/2024 09:55:59",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t751\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR PREFEITO ALLYSON BEZERRA,  QUE PROMOVA A PAVIMENTAÇÃO INTERTRAVADO DA RUA FRANCISCO CANINDÉ DA SILVA, BAIRRO AEROPORTO II."
    },
    {
      "protocolo": "000904",
      "data": "18/03/2024 09:57:33",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t752\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A CAERN, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA DA BACIA DE CAPTAÇÃO DO CONJUNTO JARDINS DAS PALMEIRAS.."
    },
    {
      "protocolo": "000905",
      "data": "18/03/2024 09:58:00",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t753\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E CAPINAGEM EM TODO O CONJUNTO JARDIM DAS PALMEIRAS  NO BAIRRO DOM JAIME CÂMARA"
    },
    {
      "protocolo": "000906",
      "data": "18/03/2024 09:58:27",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t754\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E PODA DE ÁRVORES  NO BAIRRO DOM JAIME CÂMARA."
    },
    {
      "protocolo": "000907",
      "data": "18/03/2024 09:58:55",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t755\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E PODA DE ÁRVORES  NA UNIDADE DE EDUCAÇÃO INFANTIL NOEME  BORGES, BAIRRO DOM JAIME CÂMARA."
    },
    {
      "protocolo": "000908",
      "data": "18/03/2024 09:59:39",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t756\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E PODA DE ÁRVORES  NA RUA MANOEL BATISTA NETO, BAIRRO ALTO DO SUMARÉ."
    },
    {
      "protocolo": "000909",
      "data": "18/03/2024 10:00:09",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t757\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE INCLUIR NOS PEDIDOS O REPARO NA ILUMINAÇÃO DO CAMPO DE FUTEBOL NA COMUNIDADE RURAL RECANTO DA ESPERANÇA, ALAGOINHA."
    },
    {
      "protocolo": "000910",
      "data": "18/03/2024 10:00:37",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t758\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR REFORMA DA ESCOLA MINICIPAL FRANCISCO BEZERRA DE MARIA NA COMUNIDADE RURAL PA. LORENA."
    },
    {
      "protocolo": "000911",
      "data": "18/03/2024 10:01:04",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t759\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR REFORMA E AMPLIAÇÃO DO CEMITÉRIO DA COMUNIDADE RURAL DE SANTANA."
    },
    {
      "protocolo": "000912",
      "data": "18/03/2024 10:01:34",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t760\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE INCLUIR NOS PEDIDOS O REPARO NA ILUMINAÇÃO DA PRAÇA MARIA DE FÁTIMA ANDRADE PEREIRA, BAIRRO DOM JAIME CÂMARA."
    },
    {
      "protocolo": "000913",
      "data": "18/03/2024 10:02:01",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t761\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE LIMPEZA E PODA DE ÁRVORES  No CEMITÉRIO DA COMUNIDADE RURAL DE SANTANA."
    },
    {
      "protocolo": "000914",
      "data": "18/03/2024 10:33:44",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t762\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação Asfáltica, na Rua do Pinhão, no Bairro Alto das Brisas."
    },
    {
      "protocolo": "000915",
      "data": "18/03/2024 10:47:56",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t763\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A CONCLUSÃO DA PAVIMENTAÇÃO\r\nASFÁLTICA DA RUA RAIMUNDO LEÃO DE MOURA,\r\nBAIRRO NOVA BETÂNIA."
    },
    {
      "protocolo": "000916",
      "data": "18/03/2024 10:49:58",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t764\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA KIA BAIRRO NOVA\r\nMOSSORÓ"
    },
    {
      "protocolo": "000917",
      "data": "18/03/2024 10:50:38",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t765\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA FORD BAIRRO NOVA\r\nMOSSORÓ."
    },
    {
      "protocolo": "000918",
      "data": "18/03/2024 10:51:42",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t766\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A REALIZAÇÃO DA OPERAÇÃO\r\nMOSSORÓ LIMPA NAS RUAS DO BAIRRO ALTO\r\nDA CONCEIÇÃO"
    },
    {
      "protocolo": "000919",
      "data": "18/03/2024 10:52:22",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t767\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nASFÁLTICA NA RUA ALAÍDE DA ESCÓSSIA, BAIRRO\r\nNOVA BETÂNIA"
    },
    {
      "protocolo": "000920",
      "data": "18/03/2024 10:53:04",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t768\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE PAVIMENTAÇÃO COM PISO\r\nINTERTRAVADO NA RUA AURORA, BAIRRO PINTOS."
    },
    {
      "protocolo": "000921",
      "data": "18/03/2024 10:55:06",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t769\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE REALIZE UM\r\nESTUDO DE VIABILIDADE TÉCNICA PARA A\r\nINSTALAÇÃO DE REDUTORES DE VELOCIDADE NA\r\nRUA HERCULANO SOARES DE SOUZA, BAIRRO\r\nMONSENHOR AMÉRICO."
    },
    {
      "protocolo": "000922",
      "data": "18/03/2024 10:57:43",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t770\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE REALIZE UM\r\nESTUDO DE VIABILIDADE TÉCNICA PARA A\r\nINSTALAÇÃO DE REDUTORES DE VELOCIDADE NA\r\nRUA JUVITA DE CASTRO FREITAS, BAIRRO\r\nMONSENHOR AMÉRICO."
    },
    {
      "protocolo": "000923",
      "data": "18/03/2024 10:58:59",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t771\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE \r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO \r\nASFÁLTICA NO CRUZAMENTO DA RUA CESAR LEITE \r\nCOM A AVENIDA JOÃO DA ESCÓSSIA, BAIRRO NOVA \r\nBETÂNIA."
    },
    {
      "protocolo": "000924",
      "data": "18/03/2024 11:01:06",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t772\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nASFÁLTICA NO CRUZAMENTO DA RUA DELFIM\r\nMOREIRA COM A AVENIDA RIO BRANCO, BAIRRO\r\nBOM JARDIM"
    },
    {
      "protocolo": "000925",
      "data": "18/03/2024 11:02:28",
      "autor": "lawrence-amorim",
      "tipo": "PDL\n\t\t\t\t\t\t044\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA “PASTOR DIOMENDES PEREIRA JÁCOME” DA CÂMARA MUNICIPAL DE MOSSORÓ AO SENHOR JOSÉ BATISTA DA MOTA NETO."
    },
    {
      "protocolo": "000926",
      "data": "18/03/2024 11:03:58",
      "autor": "lawrence-amorim",
      "tipo": "PDL\n\t\t\t\t\t\t045\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA DO MÉRITO “MARIA SILVIA DE VASCONCELOS” DA CÂMARA MUNICIPAL DE MOSSORÓ A SENHORA BELMIRA CARVALHO DE MENEZES."
    },
    {
      "protocolo": "000927",
      "data": "18/03/2024 11:05:15",
      "autor": "lawrence-amorim",
      "tipo": "PDL\n\t\t\t\t\t\t046\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA DO MÉRITO SOCIAL “CHICO GUILHERME” DA CÂMARA MUNICIPAL DE MOSSORÓ AO SENHOR FLÁVIO ROBERTO DE OLIVEIRA CARVALHO"
    },
    {
      "protocolo": "000928",
      "data": "18/03/2024 11:06:37",
      "autor": "lawrence-amorim",
      "tipo": "PDL\n\t\t\t\t\t\t047\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA DO MÉRITO EVANGÉLICO “PASTOR JOÃO GOMES” DA CÂMARA MUNICIPAL DE MOSSORÓ AO SENHOR SUELDO ALVES SERAFIM JUNIOR"
    },
    {
      "protocolo": "000929",
      "data": "18/03/2024 11:09:56",
      "autor": "lawrence-amorim",
      "tipo": "PDL\n\t\t\t\t\t\t048\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE MEDALHA DO MÉRITO SOCIAL\r\n“CHICO GUILHERME” DA CÂMARA \r\nMUNICIPAL DE MOSSORÓ AO SENHOR \r\nDIEGO DA SILVA BARBOSA."
    },
    {
      "protocolo": "000930",
      "data": "18/03/2024 11:11:53",
      "autor": "lawrence-amorim",
      "tipo": "PDL\n\t\t\t\t\t\t049\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃO MOSSOROENSE AO SENHOR \tPATRÍCIO DE ALENCAR SILVA."
    },
    {
      "protocolo": "000931",
      "data": "18/03/2024 11:12:57",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t773\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação asfáltica, na operação tapa buraco na Rua Epitácio Pessoa, no Bairro Santo Antonio."
    },
    {
      "protocolo": "000932",
      "data": "18/03/2024 11:13:24",
      "autor": "lawrence-amorim",
      "tipo": "PDL\n\t\t\t\t\t\t050\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O DIPLOMA DO MÉRITO ECOLÓGICO"
    },
    {
      "protocolo": "000933",
      "data": "18/03/2024 11:14:21",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t774\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Damião Germano de Queiroz, no Bairro Nova Betânia."
    },
    {
      "protocolo": "000934",
      "data": "18/03/2024 11:15:43",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t775\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a a realização do serviço de limpeza e capinação na Rua Luis Pereira, no Bairro Nova Betânia."
    },
    {
      "protocolo": "000935",
      "data": "18/03/2024 11:23:04",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t776\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Kia, no Bairro Nova Mossoró."
    },
    {
      "protocolo": "000936",
      "data": "18/03/2024 11:24:25",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t777\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação Asfáltica, na Avenida Abel Coelho, no Bairro Abolição III."
    },
    {
      "protocolo": "000937",
      "data": "18/03/2024 11:26:11",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t778\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a a realização do serviço de Recuperação asfáltica, na operação tapa buraco na Avenida Carrapicho, no Bairro Alto das Brisas."
    },
    {
      "protocolo": "000938",
      "data": "18/03/2024 11:27:20",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t779\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua João Cordeiro, no Bairro Santo Antonio."
    },
    {
      "protocolo": "000939",
      "data": "18/03/2024 11:28:23",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t780\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Carina de Almeida Costa, no Bairro Nova Betânia."
    },
    {
      "protocolo": "000940",
      "data": "18/03/2024 11:29:22",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t781\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Raimundo Leão de Moura, no Bairro Nova Betânia."
    },
    {
      "protocolo": "000941",
      "data": "18/03/2024 12:11:05",
      "autor": "Allyson Bezerra",
      "tipo": "PLOE\n\t\t\t\t\t\t098\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Projeto de Lei Ordinária de Iniciativa do Executivo nº 98, de 15 de março de 2024, o qual denomina a rodovia e o conjunto de equipamentos públicos a ela integrada, interligando a BR-110 a BR-304, no âmbito do Município de Mossoró."
    },
    {
      "protocolo": "000942",
      "data": "19/03/2024 09:32:17",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t782\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA DR. ALMEIDA CASTRO, CENTRO, MOSSORÓ/RN"
    },
    {
      "protocolo": "000943",
      "data": "19/03/2024 09:32:48",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t783\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA ANDÔNIAS VIÊIRA DE MELO, DIX SEPT ROSADO, MOSSORÓ/RN"
    },
    {
      "protocolo": "000944",
      "data": "19/03/2024 09:34:21",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t784\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A LIMPEZA DA RUA ANTÔNIO NESTOR DE SOUZA, DIX SEPT ROSADO, MOSSORÓ/RN"
    },
    {
      "protocolo": "000945",
      "data": "19/03/2024 09:34:50",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t785\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A CONSTRUÇÃO DO CALÇAMENTO DA RUA RITA DA SILVA VIEIRA, DIX SEPT ROSADO, MOSSORÓ/RN."
    },
    {
      "protocolo": "000946",
      "data": "19/03/2024 09:35:19",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t786\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE A CONSTRUÇÃO DO CALÇAMENTO DA RUA MARIA ANA DA CONCEIÇÃO, DIX SEPT ROSADO, MOSSORÓ/RN"
    },
    {
      "protocolo": "000947",
      "data": "19/03/2024 09:37:25",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t787\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE URBANISMO, MEIO AMBIENTE E SERVIÇOS URBANOS, O SERVIÇO DE LIMPEZA DE MATO E ENTULHO NA RUA BENI SALDANHA, BAIRRO PRESIDENTE COSTA E SILVA."
    },
    {
      "protocolo": "000948",
      "data": "19/03/2024 09:37:53",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t788\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A CONSTRUÇÃO DO CALÇAMENTO DA RUA ANTÔNIO BEDEL, BAIRRO PARQUE UNIVERSITÁRIO."
    },
    {
      "protocolo": "000949",
      "data": "19/03/2024 09:38:29",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t789\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A CONSTRUÇÃO DO CALÇAMENTO DA RUA SERGINDA LUCINDA ALVES, BAIRRO PARQUE UNIVERSITÁRIO."
    },
    {
      "protocolo": "000950",
      "data": "19/03/2024 09:39:02",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t790\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE URBANISMO, MEIO AMBIENTE E SERVIÇOS URBANOS, O SERVIÇO DE LIMPEZA DE MATO E ENTULHO NA RUA MARIA ROSA DE ARAÚJO, BAIRRO PARQUE UNIVERSITÁRIO."
    },
    {
      "protocolo": "000951",
      "data": "19/03/2024 09:39:43",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t791\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, O SERVIÇO DE"
    },
    {
      "protocolo": "000952",
      "data": "19/03/2024 09:42:35",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t792\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a pavimentação asfáltica na rua José de Almeida Machado, Santo Antônio."
    },
    {
      "protocolo": "000953",
      "data": "19/03/2024 09:45:33",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t793\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a pavimentação asfáltica na rua Pastor Othoniel Marques Guedes, Estrada da Raiz, Santo Antônio."
    },
    {
      "protocolo": "000954",
      "data": "19/03/2024 09:46:04",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t794\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró que encaminhe ao setor competente providenciar  a reforma, a manutenção e a limpeza em sua totalidade da galeria que fica localizada na Rua Juvenal Lamartine, Santo Antônio."
    },
    {
      "protocolo": "000955",
      "data": "19/03/2024 09:46:38",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t795\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar  a recuperação e reforma estrutural do equipamento de saúde UBS Dr. Ildone Cavalcante de Freitas, Barrocas."
    },
    {
      "protocolo": "000956",
      "data": "19/03/2024 09:47:08",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t796\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a pavimentação asfáltica na rua Riachuelo, Barrocas."
    },
    {
      "protocolo": "000957",
      "data": "19/03/2024 09:53:21",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t797\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Olivacy Rodrigues de Freitas, bairro Aeroporto."
    },
    {
      "protocolo": "000958",
      "data": "19/03/2024 09:54:08",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t798\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao excelentíssimo Prefeito Municipal que determine aos setores competentes, providenciar a reforma, limpeza e manutenção da praça Bento Praxedes, no bairro centro."
    },
    {
      "protocolo": "000959",
      "data": "19/03/2024 09:54:40",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t799\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie serviços de recapeamento asfáltico na rua Desembargador Dionísio Filgueira, bairro Centro."
    },
    {
      "protocolo": "000960",
      "data": "19/03/2024 09:55:20",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t800\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie serviços de recapeamento asfáltico e manutenção na rua Afonso Figueira, bairro Dom Jaime Câmara."
    },
    {
      "protocolo": "000961",
      "data": "19/03/2024 09:55:56",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t801\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Velho Darico, bairro Doze Anos."
    },
    {
      "protocolo": "000962",
      "data": "19/03/2024 10:21:05",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t802\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR MANUTENÇÃO NA REDE DE ILUMINAÇÃO PUBLICA DA RUA: RAIMUNDO GURGEL DA NÓBREGA, BAIRRO: DIX- SEPT ROSADO, POSTE: J03136."
    },
    {
      "protocolo": "000963",
      "data": "19/03/2024 10:21:41",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t803\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: MANOEL PAULINO, BAIRRO: AEROPORTO I."
    },
    {
      "protocolo": "000964",
      "data": "19/03/2024 10:22:21",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t804\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: FRANCISCO BALDUÍNO, BAIRRO: BOA VISTA."
    },
    {
      "protocolo": "000965",
      "data": "19/03/2024 10:23:02",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t805\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DE ROÇO E CAPINAGEM NO PA: NOVA ESPERANÇA. (FAZENDA SÃO JOÃO), ZONA RURAL."
    },
    {
      "protocolo": "000966",
      "data": "19/03/2024 10:23:35",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t806\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DE ROÇO E CAPINAGEM NA COMUNIDADE PEDRA BRANCA, ZONA RURAL."
    },
    {
      "protocolo": "000967",
      "data": "19/03/2024 10:24:07",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t807\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DE ROÇO E CAPINAGEM NA COMUNIDADE RIACHO GRANDE , ZONA RURAL."
    },
    {
      "protocolo": "000968",
      "data": "19/03/2024 10:24:38",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t808\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DE ROÇO E CAPINAGEM NO LOTEAMENTO CIDADE NOVA."
    },
    {
      "protocolo": "000969",
      "data": "19/03/2024 10:25:07",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t809\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR ASFALTO NA RUA: LINDINHA FALCÃO, NO LOTEAMENTO CIDADE NOVA."
    },
    {
      "protocolo": "000970",
      "data": "19/03/2024 10:26:18",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t810\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR ASFALTO NA RUA: ZECA MEDEIROS, BAIRRO: BELO HORIZONTE."
    },
    {
      "protocolo": "000971",
      "data": "19/03/2024 10:26:52",
      "autor": "Didi de Arnor",
      "tipo": "-",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, DO MEIO AMBIENTE E SERVIÇOS URBANOS, PROVIDENCIAR TERRAPLANAGEM NO SÍTIO RIACHINHO, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "000972",
      "data": "19/03/2024 10:40:37",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t811\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, DO MEIO AMBIENTE E SERVIÇOS URBANOS, PROVIDENCIAR TERRAPLANAGEM NO SÍTIO RIACHINHO, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "000973",
      "data": "19/03/2024 10:41:27",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t812\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DE ROÇO E CAPINAGEM NA RUA: MARECHAL FLORIANO, BAIRRO: PAREDÕES"
    },
    {
      "protocolo": "000974",
      "data": "19/03/2024 10:41:54",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t813\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO, SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR BRAÇO EXTENSOR E LAMPADAS PARA OS POSTE “N74091” NA RUA: ANTÔNIO NESTOR DE SOUZA, BAIRRO: DIX. SEPT ROSADO. “BOM PASTOR”"
    },
    {
      "protocolo": "000975",
      "data": "19/03/2024 10:43:49",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t814\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação a paralelepípedo na Rua Arthur Bernardes Bairro Bom Jardim."
    },
    {
      "protocolo": "000976",
      "data": "19/03/2024 10:44:16",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t815\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a Limpeza e Capinação da Av. Senador Petrônio Portela, Bairro Abolição IV."
    },
    {
      "protocolo": "000977",
      "data": "19/03/2024 10:44:45",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t816\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação asfáltica da Rua Campos Sales, bairro Bom Jardim."
    },
    {
      "protocolo": "000978",
      "data": "19/03/2024 10:45:10",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t817\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação asfáltica Av. Senador Petrônio Portela, bairro Abolição IV."
    },
    {
      "protocolo": "000979",
      "data": "19/03/2024 10:45:37",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t818\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na comunidade Passagem de Oiticica, Zona Rural de Mossoró."
    },
    {
      "protocolo": "000980",
      "data": "20/03/2024 08:11:12",
      "autor": "lawrence-amorim",
      "tipo": "PDL\n\t\t\t\t\t\t051\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DO MÉRITO SERVIDOR PÚBLICO MUNICIPAL DA CÂMARA MUNICIPAL DE MOSSORÓ A SRA. MARIA DA CONCEIÇÃO FERNANDES BARBOSA."
    },
    {
      "protocolo": "000981",
      "data": "20/03/2024 08:48:51",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t819\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE REFORMA DA PRAÇA DAMIÃO\r\nGERMANO DE QUEIROZ, BAIRRO NOVA BETÂNIA"
    },
    {
      "protocolo": "000982",
      "data": "20/03/2024 08:49:27",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t820\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA GURGEL BAIRRO NOVA\r\nMOSSORÓ."
    },
    {
      "protocolo": "000983",
      "data": "20/03/2024 08:49:58",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t821\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA HONDA BAIRRO NOVA\r\nMOSSORÓ."
    },
    {
      "protocolo": "000984",
      "data": "20/03/2024 08:50:24",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t822\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nASFÁLTICA NO CRUZAMENTO DA RUA FELIPE\r\nCAMARÃO COM A RUA ANDERSON DUTRA, BAIRRO\r\nAEROPORTO"
    },
    {
      "protocolo": "000985",
      "data": "20/03/2024 08:50:51",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t823\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A PAVIMENTAÇÃO ASFÁLTICA DA\r\nRUA JOÃO LEITE, BAIRRO BOA VISTA."
    },
    {
      "protocolo": "000986",
      "data": "20/03/2024 08:53:52",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t824\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró que encaminhe ao setor competente providenciar    a reforma, a manutenção e a limpeza em sua totalidade da galeria que fica localizada na Rua Orlando Dantas, Barrocas."
    },
    {
      "protocolo": "000987",
      "data": "20/03/2024 08:54:28",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t825\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a pavimentação a paralelepípedo da rua Francisco Rodrigues do Monte, Santo Antônio."
    },
    {
      "protocolo": "000988",
      "data": "20/03/2024 09:01:23",
      "autor": "ozanielmesquita",
      "tipo": "PLOL\n\t\t\t\t\t\t031\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Dispõe sobre a criação de ações para conscientização sobre os malefícios do uso de cigarro eletrônico no município de Mossoró/RN"
    },
    {
      "protocolo": "000989",
      "data": "20/03/2024 09:06:17",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t826\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a pavimentação asfáltica da rua Alcides Henrique da Silva, Barrocas."
    },
    {
      "protocolo": "000990",
      "data": "20/03/2024 09:06:50",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t827\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a pavimentação asfáltica da rua Noêmia de Medeiros Chaves, Barrocas."
    },
    {
      "protocolo": "000991",
      "data": "20/03/2024 09:07:19",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t828\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a pavimentação asfáltica da rua Calistrato do Nascimento, Barrocas."
    },
    {
      "protocolo": "000992",
      "data": "20/03/2024 09:29:20",
      "autor": "Francisco Carlos",
      "tipo": "REQ\n\t\t\t\t\t\t065\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA OS PROJETOS DE DECRETOS LEGISLATIVOS 40/2024, 44/2024, 45/2024, 46/2024, 47/2024, 48/2024, 49/2024, 50/2024, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "000993",
      "data": "20/03/2024 10:22:03",
      "autor": "lawrence-amorim",
      "tipo": "REQ\n\t\t\t\t\t\t066\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL AO PROJETO DE DECRETO LEGISLATIVO Nº 051, DE 19 DE MARÇO DE 2024."
    },
    {
      "protocolo": "000994",
      "data": "20/03/2024 11:16:26",
      "autor": "wiginis-cavalcante",
      "tipo": "REQ\n\t\t\t\t\t\t067\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA O PROJETO DE LEI ORDINÁRIA  DO LEGISLATIVO Nº 102/2023."
    },
    {
      "protocolo": "000995",
      "data": "20/03/2024 11:39:34",
      "autor": "tony-fernandes",
      "tipo": "PDL\n\t\t\t\t\t\t052\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TROFÉU DA SEGURANÇA “PM FRANCISCO MARCOLINO SOBRINHO”, DA CÂMARA MUNICIPAL DE MOSSORÓ, AO SENHOR WESCLEY MARTINS DE ANDRADE."
    },
    {
      "protocolo": "000996",
      "data": "20/03/2024 11:41:18",
      "autor": "tony-fernandes",
      "tipo": "PDL\n\t\t\t\t\t\t053\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TROFÉU DA SEGURANÇA “PM FRANCISCO MARCOLINO SOBRINHO”, DA CÂMARA MUNICIPAL DE MOSSORÓ, AO SENHOR ANTÔNIO EÍLSON CARLOS DANTAS."
    },
    {
      "protocolo": "000997",
      "data": "20/03/2024 11:42:51",
      "autor": "tony-fernandes",
      "tipo": "PDL\n\t\t\t\t\t\t054\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TROFÉU DA SEGURANÇA “PM FRANCISCO MARCOLINO SOBRINHO”, DA CÂMARA MUNICIPAL DE MOSSORÓ, AO SENHOR HÉBER MEDEIROS MONTEIRO."
    },
    {
      "protocolo": "000998",
      "data": "21/03/2024 10:46:12",
      "autor": "edson-carlos",
      "tipo": "REQ\n\t\t\t\t\t\t068\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Requeiro nos Termos Regimentais a Moção de Aplauso e Reconhecimento ao Bispo, Dom Francisco de Sales Alencar Batista e Padre Robério Holanda pela Celebração da Missa de Encerramento nos Festejos da Paroquia de São José."
    },
    {
      "protocolo": "000999",
      "data": "21/03/2024 10:48:32",
      "autor": "edson-carlos",
      "tipo": "PDL\n\t\t\t\t\t\t055\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Concede Medalha do Mérito na Saúde Dr. Duarte Filho da Câmara Municipal de Mossoró a Senhora Dra. Sheila Ferreira Maynarde."
    },
    {
      "protocolo": "001000",
      "data": "21/03/2024 10:53:31",
      "autor": "edson-carlos",
      "tipo": "PLOL\n\t\t\t\t\t\t032\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Dispõe sobre a obrigatoriedade de Instalação de Câmeras de Segurança e Monitoramento nas Unidades Básicas de\r\nSaúde (UBS) do município de Mossoró."
    },
    {
      "protocolo": "001001",
      "data": "21/03/2024 10:54:57",
      "autor": "edson-carlos",
      "tipo": "PDL\n\t\t\t\t\t\t056\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Concede Título de Cidadão Mossoroense de Reconhecimento da Câmara Municipal de Mossoró ao Senhor Wesley Oliveira da Silva."
    },
    {
      "protocolo": "001002",
      "data": "21/03/2024 11:09:03",
      "autor": "paulo-igo",
      "tipo": "PLOL\n\t\t\t\t\t\t033\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "DISPÕE SOBRE O RECONHECIMENTO COMO UTILIDADE PÚBLICA DA ORGANIZAÇÃO NOVA ACRÓPOLE MOSSORÓ, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "001003",
      "data": "21/03/2024 11:10:45",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t057\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE A MEDALHA DO MÉRITO JORNALISTICO “LAURO DA ESCÓSSIA” FRUTO DA RESOLUÇÃO 18/1988, DA CÂMARA MUNICIPAL DE MOSSORÓ, À PESSOA DE KATIANA AZEVEDO RAMALHO."
    },
    {
      "protocolo": "001004",
      "data": "21/03/2024 11:12:24",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t058\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃO MOSSOROENSE DA CÂMARA MUNICIPAL DE MOSSORÓ AO SR. JOSÉ JOAQUIM DA SILVA NETO, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "001005",
      "data": "21/03/2024 11:13:49",
      "autor": "paulo-igo",
      "tipo": "REQ\n\t\t\t\t\t\t069\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER A SECRETARIA DE ESTADO DA EDUCAÇÃO, DA CULTURA, DO ESPORTE E DO LAZER DO ESTADO DO RIO GRANDE DO NORTE QUE ENCAMINHE PARA ESTA CASA LEGISLATIVA INFORMAÇÕES SOBRE O PRAZO DE INÍCIO E CONCLUSÃO DA REFORMA E AMPLIAÇÃO DO CENTRO DE EDUCAÇÃO INTEGRADA ELISEU VIANA."
    },
    {
      "protocolo": "001006",
      "data": "21/03/2024 11:38:56",
      "autor": "Allyson Bezerra",
      "tipo": "PLOE\n\t\t\t\t\t\t099\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "PROJETO DE LEI Nº. 99, DE 20 DE MARÇO DE 2024, O QUAL DENOMINA ARENA ESPORTIVA, LOCALIZADA NO BAIRRO BELO HORIZONTE, ZONA URBANA DE MOSSORÓ - ARENA ESPORTIVA JOSÉ VICTOR AQUINO FERNANDES."
    },
    {
      "protocolo": "001007",
      "data": "21/03/2024 11:41:19",
      "autor": "Allyson Bezerra",
      "tipo": "PLOE\n\t\t\t\t\t\t100\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "PROJETO DE LEI Nº. 100, DE 20 DE MARÇO DE 2024, O QUAL DENOMINA ARENA ESPORTIVA, LOCALIZADA NO BAIRRO SANTO ANTÔNIO, ZONA URBANA DE MOSSORÓ - ARENA ESPORTIVA CÍCERO MATIAS SOARES."
    },
    {
      "protocolo": "001008",
      "data": "22/03/2024 11:18:16",
      "autor": "Francisco Carlos",
      "tipo": "PDL\n\t\t\t\t\t\t059\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃO MOSSOROENSE AO SENHOR FRANCISCO XAVIER DE OLIVEIRA FILHO, E DÁ OUTRAS PROVIDENCIAS."
    },
    {
      "protocolo": "001009",
      "data": "22/03/2024 11:20:00",
      "autor": "Francisco Carlos",
      "tipo": "PDL\n\t\t\t\t\t\t060\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃO MOSSOROENSE AO SENHOR JOÃO BATISTA GERMANO FERNANDES LOPES, E DÁ OUTRAS PROVIDENCIAS."
    },
    {
      "protocolo": "001010",
      "data": "25/03/2024 08:08:29",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t829\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de limpeza, roço e capinação no conhecido Campo do CSU e em seus arredores."
    },
    {
      "protocolo": "001011",
      "data": "25/03/2024 08:59:19",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t830\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de pavimentação na Rua José São do Rego, loteamento Cidade Nova."
    },
    {
      "protocolo": "001012",
      "data": "25/03/2024 09:00:32",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t831\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de tapa buracos na Rua Dona Sinhá Negreiros, Abolição III."
    },
    {
      "protocolo": "001013",
      "data": "25/03/2024 09:02:00",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t832\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de tapa buracos na Av. Rio Branco, no cruzamento com a Rua Delfim Moreira."
    },
    {
      "protocolo": "001014",
      "data": "25/03/2024 09:03:01",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t833\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de tapa buracos na Av. Abel Coelho, Abolição II."
    },
    {
      "protocolo": "001015",
      "data": "25/03/2024 09:12:14",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t834\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR RODRIGO LIMA, SECRETÁRIO DE INFRAESTRUTURA DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA A PAVIMENTAÇÃO DA RUA JOSÉ EDUARDO PEREIRA  BAIRRO BELO HORIZONTE, MOSSORÓ, RN."
    },
    {
      "protocolo": "001016",
      "data": "25/03/2024 09:13:25",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t835\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR MIGUEL ROGÉRIO, SECRETÁRIO DE SERVIÇOS URBANOS DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA A LIMPEZA E CAPINAGEM DA RUA VALDOMIRO PEREIRA NUNES NO BAIRRO BELA VISTA."
    },
    {
      "protocolo": "001017",
      "data": "25/03/2024 09:14:48",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t836\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR MIGUEL ROGÉRIO, SECRETÁRIO DE SERVIÇOS URBANOS DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA O SERVIÇO DE LIMPEZA E CAPINAGEM NA UBS DO PIQUIRI, LOCALIZADO NA COMUNIDADE PIQUIRI."
    },
    {
      "protocolo": "001018",
      "data": "25/03/2024 09:16:08",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t837\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR RODRIGO LIMA, SECRETÁRIO DE INFRAESTRUTURA DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA O   SERVIÇO DE PAVIMENTAÇÃO DA RUA REGINA CLÁUDIA DE OLIVEIRA, BAIRRO BELA VISTA, MOSSORÓ,RN."
    },
    {
      "protocolo": "001019",
      "data": "25/03/2024 09:18:05",
      "autor": "wiginis-cavalcante",
      "tipo": "IND\n\t\t\t\t\t\t839\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXCELENTÍSSIMO SENHOR RODRIGO LIMA, SECRETÁRIO DE INFRAESTRUTURA DO MUNICÍPIO DE MOSSORÓ, RN, QUE PROMOVA A PAVIMENTAÇÃO DA RUA GENIVAN JOSUÉ NO BAIRRO BOM PASTOR, MOSSORÓ, RN."
    },
    {
      "protocolo": "001020",
      "data": "25/03/2024 09:20:43",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t840\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE REPARO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA PAULO GUTEMBERG DE NORONHA COSTA, VINGT ROSADO."
    },
    {
      "protocolo": "001021",
      "data": "25/03/2024 09:21:45",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t841\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE REPARO DA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA MARINHO DANTAS, BELO HORIZONTE."
    },
    {
      "protocolo": "001022",
      "data": "25/03/2024 09:22:58",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t842\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA COMUNIDADE PIQUIRI, ZONA RURAL"
    },
    {
      "protocolo": "001023",
      "data": "25/03/2024 09:24:20",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t843\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA RUA REGINALDO DE CASTRO SANTOS, BARROCAS."
    },
    {
      "protocolo": "001024",
      "data": "25/03/2024 09:25:36",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t844\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR SERVIÇO DE ILUMINAÇÃO DO ASSENTAMNETO COQUEIRO, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "001025",
      "data": "25/03/2024 09:27:03",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t845\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA IMPLANTAÇÃO DE REDUTOR DE VELOCIDADE NA AVENIDA PROFESSOR GILBERTO FERREIRA DE MELO, AEROPORTO II."
    },
    {
      "protocolo": "001026",
      "data": "25/03/2024 09:28:35",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t846\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE PAVIMENTAÇÃO A PARALELEPIDEDO DA RUA ANTÔNIO GALDINO FILHO, RINCÃO."
    },
    {
      "protocolo": "001027",
      "data": "25/03/2024 09:37:53",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t847\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Continuidade da Pavimentação Asfáltica da Rua Francisco Pascoal Bairro Santo Antônio."
    },
    {
      "protocolo": "001028",
      "data": "25/03/2024 09:39:04",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t848\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE A PROVIDÊNCIA DE REALIZAR UMA OPERAÇÃO DE TAPA BURACOS DA RUA ADÔNIAS VIEIRA DE MELO, NO BAIRRO BOM PASTOR."
    },
    {
      "protocolo": "001029",
      "data": "25/03/2024 09:40:00",
      "autor": "isaac-filgueira",
      "tipo": "EMP\n\t\t\t\t\t\t002\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "ALTERA A REDAÇÃO DO PARÁGRAFO ÚNICO DO ART. 1º, A REDAÇÃO DO ART. 2º, ART. 3º, § 2º DO ART. 3º, ART. 7º E ART. 8º DO PROJETO DE LEI ORDINÁRIA SUBSTITUTIVO Nº 01/2024 E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "001030",
      "data": "25/03/2024 09:40:13",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t849\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE A PROVIDÊNCIA DE REALIZAR UMA OPERAÇÃO DE TAPA BURACOS DA TRAVESSA ANTÃO RODRIGUES, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "001031",
      "data": "25/03/2024 09:43:18",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t850\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE A PROVIDÊNCIA DE REALIZAR UMA OPERAÇÃO DE TAPA BURACOS DA RUA JOÃO DAMÁZIO, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "001032",
      "data": "25/03/2024 09:45:11",
      "autor": "isaac-filgueira",
      "tipo": "PLOS\n\t\t\t\t\t\t002\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "PROJETO DE LEI ORDINÁRIA SUBSTITUTIVO AO PROJETO DE LEI ORDINÁRIA Nº 11/2024, QUE INSTITUI, NO MUNICÍPIO DE MOSSORÓ, O DIA MUNICIPAL DE CONSCIENTIZAÇÃO SOBRE A ESCLEROSE MÚLTIPLA E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "001033",
      "data": "25/03/2024 09:45:34",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t851\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE A PROVIDÊNCIA DE REALIZAR UMA OPERAÇÃO DE TAPA BURACOS DA RUA FRANCISCO PIO DA COSTA, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "001034",
      "data": "25/03/2024 09:47:01",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t852\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE A PROVIDÊNCIA DE REALIZAR UMA OPERAÇÃO DE TAPA BURACOS DA RUA RAIMUNDO JACINTO DA COSTA, NO BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "001035",
      "data": "25/03/2024 09:48:21",
      "autor": "paulo-igo",
      "tipo": "IND\n\t\t\t\t\t\t853\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE A PROVIDÊNCIA DE FAÇA A CONSTRUÇÃO DA MALHA VIÁRIA À PARALELEPÍPEDO DA RUA MARIA ANA DA CONCEIÇÃO, BAIRRO BOM PASTOR."
    },
    {
      "protocolo": "001036",
      "data": "25/03/2024 09:49:58",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t854\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal, que viabilize a construção de uma UBS na Comunidade Picada I, Zona Rural de Mossoró."
    },
    {
      "protocolo": "001037",
      "data": "25/03/2024 09:51:11",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t855\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na comunidade do Senegal, Zona Rural de Mossoró."
    },
    {
      "protocolo": "001038",
      "data": "25/03/2024 09:52:11",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t856\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a limpeza e capinação da Rua Vicente Fernandes, Bairro Nova Betânia."
    },
    {
      "protocolo": "001039",
      "data": "25/03/2024 09:53:05",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t857\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação a paralelepípedo na Rua Professora Dolores Freire de Andrade, bairro Abolição II."
    },
    {
      "protocolo": "001040",
      "data": "25/03/2024 09:54:15",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t858\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recapeamento asfáltico da Rua Joaquim Nabuco, bairro Alto da Conceição."
    },
    {
      "protocolo": "001041",
      "data": "25/03/2024 09:55:31",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t859\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE CONCLUSÃO DE PAVIMENTAÇÃO ASFÁLTICA E LIMPEZA VIÁRIA, NA RUA ODILON RODRIGUES, LOCALIZADA NO BAIRRO PLANALTO 13 DE MAIO, CEP 59.633-110."
    },
    {
      "protocolo": "001042",
      "data": "25/03/2024 09:56:47",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t860\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE MELHORIA VIÁRIA E  RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA GENÉSIO SILVEIRA, BAIRRO ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "001043",
      "data": "25/03/2024 09:57:43",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t861\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE MELHORIA VIÁRIA E  RECONSTRUÇÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA CHICO BRANCO, BAIRRO VINGT ROSADO."
    },
    {
      "protocolo": "001044",
      "data": "25/03/2024 09:58:34",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t862\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE MELHORIA VIÁRIA E CONCLUSÃO DE CALÇAMENTO A PARALELEPÍPEDO, NA RUA LEVI MELO BATISTA, BAIRRO RINCÃO."
    },
    {
      "protocolo": "001045",
      "data": "25/03/2024 10:01:25",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t863\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE CONCLUSÃO DE PAVIMENTAÇÃO ASFÁLTICA E LIMPEZA VIÁRIA, NA RUA LAURA MEDEIROS, LOCALIZADA NO BAIRRO PLANALTO 13 DE MAIO, CEP 59.633-140."
    },
    {
      "protocolo": "001046",
      "data": "25/03/2024 10:02:11",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t864\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE CONCLUSÃO DE PAVIMENTAÇÃO ASFÁLTICA E LIMPEZA VIÁRIA, NA RUA ELIAS SALEM, LOCALIZADA NO BAIRRO PLANALTO 13 DE MAIO, CEP 59.633-130."
    },
    {
      "protocolo": "001047",
      "data": "25/03/2024 10:06:49",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t865\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE LIMPEZA VIÁRIA, ROÇO E CAPINAGEM , NA RUA RODRIGUES ALVES, LOCALIZADA NO BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "001048",
      "data": "25/03/2024 10:07:57",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t866\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE LIMPEZA VIÁRIA, ROÇO E CAPINAGEM , NA RUA SANTA MARIA , LOCALIZADA NO BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "001049",
      "data": "25/03/2024 10:08:57",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t867\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE LIMPEZA VIÁRIA, ROÇO E CAPINAGEM , NA RUA 6 DE JANEIRO, LOCALIZADA NO BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "001050",
      "data": "25/03/2024 10:09:47",
      "autor": "francisco-costa",
      "tipo": "IND\n\t\t\t\t\t\t868\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL DE MOSSORÓ QUE PROVIDENCIE O SERVIÇO DE CONCLUSÃO DE PAVIMENTAÇÃO ASFÁLTICA E LIMPEZA VIÁRIA, NA RUA SIZENANDO LUCENA, LOCALIZADA NO BAIRRO PLANALTO 13 DE MAIO, CEP 59.633-250."
    },
    {
      "protocolo": "001051",
      "data": "25/03/2024 10:11:43",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t869\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA HERMANO MOTA, BAIRRO BOA VISTA ."
    },
    {
      "protocolo": "001052",
      "data": "25/03/2024 10:12:42",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t870\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR LIMPEZA NA RUA SOROCABA, BAIRRO CIDADE ALTA."
    },
    {
      "protocolo": "001053",
      "data": "25/03/2024 10:14:24",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t871\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR O CALÇAMENTO DA RUA DONA ISAURA ROSADO, BAIRRO ABOLIÇÃO."
    },
    {
      "protocolo": "001054",
      "data": "25/03/2024 10:15:12",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t872\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR LIMPEZA NA RUA NILZA PIRES DE ALMEIDA, BAIRRO BOM JESUS."
    },
    {
      "protocolo": "001055",
      "data": "25/03/2024 10:16:03",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t873\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR QUEBRA MOLAS NA RUA PAULO DE ALBUQUERQUE, BAIRRO BOA VISTA ."
    },
    {
      "protocolo": "001056",
      "data": "25/03/2024 10:17:36",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t874\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA CESAR CAMPOS, BAIRRO BOA VISTA."
    },
    {
      "protocolo": "001057",
      "data": "25/03/2024 10:18:38",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t875\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA AMARO CAVALCANTE, BAIRRO BOM JARDIM."
    },
    {
      "protocolo": "001058",
      "data": "25/03/2024 10:19:25",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t876\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A OPERAÇÃO TAPA BURACO NA RUA NEIDE PAULA COM A VICENTE FERNANDES, BAIRRO NOVA BETÂNIA"
    },
    {
      "protocolo": "001059",
      "data": "25/03/2024 10:20:34",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t877\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR IMPLANTAÇÃO DE SEMÁFORO NO CRUZAMENTO DAS RUAS AFONSO PENA COM JUVENAL LAMARTINE, BAIRRO BOM JARDIM."
    },
    {
      "protocolo": "001060",
      "data": "25/03/2024 10:21:25",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t878\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR LIMPEZA NA RUA CÉLIA MARIA BARROSO, BAIRRO ABOLIÇÃO 3."
    },
    {
      "protocolo": "001061",
      "data": "25/03/2024 10:22:40",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t879\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA FERRARI, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "001062",
      "data": "25/03/2024 10:23:36",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t880\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA MARIA ANA DA CONCEIÇÃO, BAIRRO BOM PASTOR."
    },
    {
      "protocolo": "001063",
      "data": "25/03/2024 10:25:23",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t881\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA SÃO MATHEUS, BAIRRO SANTA DELMIRA."
    },
    {
      "protocolo": "001064",
      "data": "25/03/2024 10:26:29",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t882\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA AV JOSÉ L DE LIMA, AO LADO DO SEST SENAT, BAIRRO VINGT ROSADO."
    },
    {
      "protocolo": "001065",
      "data": "25/03/2024 10:27:12",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t883\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA FORD, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "001066",
      "data": "25/03/2024 10:28:31",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t884\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Manoel Amâncio Rebouças, no Bairro Alto Sumaré."
    },
    {
      "protocolo": "001067",
      "data": "25/03/2024 10:30:12",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t885\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Sabino Leite, no Bairro Vingt Rosado."
    },
    {
      "protocolo": "001068",
      "data": "25/03/2024 10:31:21",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t886\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Capitão Luiz Firmino, no Bairro Belo Horizonte."
    },
    {
      "protocolo": "001069",
      "data": "25/03/2024 10:32:43",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t887\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Armando Duarte, no Bairro Vingt- Rosado."
    },
    {
      "protocolo": "001070",
      "data": "25/03/2024 10:33:31",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t888\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Silvanira Gonçalves da Silva, no Bairro Redenção."
    },
    {
      "protocolo": "001071",
      "data": "25/03/2024 10:34:34",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t889\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Santina Maria de Souza, no Bairro Abolição V."
    },
    {
      "protocolo": "001072",
      "data": "25/03/2024 10:35:25",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t890\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Rua Francisco Gomes da Silva, no Bairro Abolição IV."
    },
    {
      "protocolo": "001073",
      "data": "25/03/2024 10:36:16",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t891\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Jose Egberto Fernandes, no Bairro Abolição V."
    },
    {
      "protocolo": "001074",
      "data": "26/03/2024 09:33:03",
      "autor": "Raério Cabeção",
      "tipo": "PDL\n\t\t\t\t\t\t061\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Concede título de cidadão mossoroense ao Senhor José Alexandre da Silva Filho."
    },
    {
      "protocolo": "001075",
      "data": "26/03/2024 09:36:24",
      "autor": "Genilson Alves",
      "tipo": "REQ\n\t\t\t\t\t\t070\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER REGIME DE URGÊNCIA ESPECIAL PARA  O PROJETO DE LEI ORDINÁRIA DO EXECUTIVO PLOE N° 97/2024 E PLOE N° 98/2024"
    },
    {
      "protocolo": "001076",
      "data": "26/03/2024 09:36:48",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t892\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de instalação de um ponto de ônibus, na comunidade de Oiticicas, zona rural."
    },
    {
      "protocolo": "001077",
      "data": "26/03/2024 09:42:34",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t893\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de reforma da Escola Municipal Francisco Ferreira Souto, na comunidade Favela."
    },
    {
      "protocolo": "001078",
      "data": "26/03/2024 09:44:00",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t894\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de recuperação da pavimentação na Rua Paulo de Albuquerque, bairro Boa Vista."
    },
    {
      "protocolo": "001079",
      "data": "26/03/2024 09:45:30",
      "autor": "Raério Cabeção",
      "tipo": "IND\n\t\t\t\t\t\t895\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie serviço de recuperação da pavimentação na Rua Eduardo Sabóia, Integração."
    },
    {
      "protocolo": "001080",
      "data": "26/03/2024 09:45:30",
      "autor": "isaac-filgueira",
      "tipo": "SUBEM\n\t\t\t\t\t\t001\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "SUBEMENDA MODIFICATIVA À EMENDA MODIFICATIVA Nº 02/2024 AO PROJETO DE LEI ORDINÁRIA SUBSTITUTIVO Nº 01/2024."
    },
    {
      "protocolo": "001081",
      "data": "26/03/2024 09:48:00",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t896\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR REPARO NA PAVIMENTAÇÃO A PARALELEPÍPEDO E LIMPEZA DA RUA TRAVESSA DOM HÉLDER CÂMARA, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "001082",
      "data": "26/03/2024 09:49:14",
      "autor": "isaac-filgueira",
      "tipo": "IND\n\t\t\t\t\t\t897\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR REPARO NA PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA JOÃO DAMÁZIO, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "001083",
      "data": "26/03/2024 09:51:46",
      "autor": "tony-fernandes",
      "tipo": "-",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA AV. FRANCISCO DE ASSIS FONTES, ALTO DO SUMARÉ (CIDADE JARDIM), CEP 59634-080."
    },
    {
      "protocolo": "001084",
      "data": "26/03/2024 09:51:46",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t898\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA AV. FRANCISCO DE ASSIS FONTES, ALTO DO SUMARÉ (CIDADE JARDIM), CEP 59634-080."
    },
    {
      "protocolo": "001085",
      "data": "26/03/2024 09:54:08",
      "autor": "tony-fernandes",
      "tipo": "-",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA QUINCAS DE CRAVO, ABOLIÇÃO, CEP 59612-590."
    },
    {
      "protocolo": "001086",
      "data": "26/03/2024 09:54:08",
      "autor": "tony-fernandes",
      "tipo": "-",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA QUINCAS DE CRAVO, ABOLIÇÃO, CEP 59612-590."
    },
    {
      "protocolo": "001087",
      "data": "26/03/2024 09:54:09",
      "autor": "tony-fernandes",
      "tipo": "-",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA QUINCAS DE CRAVO, ABOLIÇÃO, CEP 59612-590."
    },
    {
      "protocolo": "001088",
      "data": "26/03/2024 09:54:09",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t899\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA (TAPA-BURACO) DA RUA QUINCAS DE CRAVO, ABOLIÇÃO, CEP 59612-590."
    },
    {
      "protocolo": "001089",
      "data": "26/03/2024 09:55:13",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t900\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A COMPLETA PAVIMENTAÇÃO ASFÁLTICA DA RUA MARIA NUNES DA SILVA, SANTA DELMIRA, CEP 59615-580."
    },
    {
      "protocolo": "001090",
      "data": "26/03/2024 09:56:25",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t901\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A COMPLETA PAVIMENTAÇÃO ASFÁLTICA DA RUA RAMIRO VASCONCELOS DOS SANTOS, ABOLIÇÃO, CEP 59612-640."
    },
    {
      "protocolo": "001091",
      "data": "26/03/2024 09:57:24",
      "autor": "tony-fernandes",
      "tipo": "IND\n\t\t\t\t\t\t902\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A COMPLETA PAVIMENTAÇÃO EM PARALELEPÍPEDO DA RUA SÁBINO MACIEL JÚNIOR, DOM JAIME CÂMARA, CEP 59628-394."
    },
    {
      "protocolo": "001092",
      "data": "26/03/2024 09:58:55",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t903\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "SUBSTITUIÇÃO DE LÂMPADAS QUEIMADAS EM POSTE DE ILUMINAÇÃO PÚBLICA LOCALIZADO NA RUA HILÁRIO QUEIROZ, MONSENHOR AMÉRICO -MOSSORÓ/RN"
    },
    {
      "protocolo": "001093",
      "data": "26/03/2024 09:59:47",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t904\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA RUA HILÁRIO QUEIRÓS, MONSENHOR AMÉRICO, MOSSORÓ/RN"
    },
    {
      "protocolo": "001094",
      "data": "26/03/2024 10:00:57",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t905\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "A REALIZAÇÃO DA OPERAÇÃO TAPA BURACO NA AVENIDA ABEL COELHO, ABOLIÇÃO III, MOSSORÓ/RN."
    },
    {
      "protocolo": "001095",
      "data": "26/03/2024 10:01:56",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t906\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "A CONSTRUÇÃO DO CALÇAMENTO DA RUA MANOEL BATISTA NETO, PLANALTO 13 DE MAIO, MOSSORÓ/RN"
    },
    {
      "protocolo": "001096",
      "data": "26/03/2024 10:03:10",
      "autor": "pablo-aires",
      "tipo": "IND\n\t\t\t\t\t\t907\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "A CONSTRUÇÃO DO CALÇAMENTO DA RUA ANTÔNIO JOSÉ DE LIMA, VINGT ROSADO, MOSSORÓ/RN."
    },
    {
      "protocolo": "001097",
      "data": "26/03/2024 10:04:29",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t908\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DA ESTRADA VICINAL DA COMUNIDADE DO SITIO EMA, LOCALIZADO NA ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "001098",
      "data": "26/03/2024 10:05:21",
      "autor": "paulo-igo",
      "tipo": "REQ\n\t\t\t\t\t\t071\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUER A SECRETÁRIA MUNICIPAL DE ADMINISTRAÇÃO DE MOSSORÓ QUE ENCAMINHE PARA ESTA CASA LEGISLATIVA INFORMAÇÕES SOBRE A APLICAÇÃO DOS RECURSOS DO CONVÊNIO OGU 2020, ENCAMINHADO VIA MINISTÉRIO DAS CIDADES EM BENEFÍCIO À MOSSORÓ."
    },
    {
      "protocolo": "001099",
      "data": "26/03/2024 10:05:32",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t909\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DO CANAL DE ÁGUAS RESIDUAIS NA RUA JOÃO CORDEIRO COM CRUZAMENTO DA JERÔNIMO ROSADO DE SOUZA."
    },
    {
      "protocolo": "001100",
      "data": "26/03/2024 10:06:23",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t910\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, O EXMO, SR, PREFEITO QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A MANUTENÇÃO COMO LIMPEZA DE LIXO E ENTULHO NA RUA FRANCISCO PASCOAL, SANTO ANTÔNIO."
    },
    {
      "protocolo": "001101",
      "data": "26/03/2024 10:07:26",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t911\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXMO. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A SINALIZAÇÃO HORIZONTAL, COMO AS FAIXAS DE PEDESTRES, NA RUA DELFIM MOREIRA, BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "001102",
      "data": "26/03/2024 10:08:16",
      "autor": "Zé Peixeiro",
      "tipo": "IND\n\t\t\t\t\t\t912\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, A EXMO. SR. PREFEITO, QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR O SISTEMA DE DRENAGEM DE ÁGUA RESIDUAL NA RUA VIVALDO DANTAS DE FARIAS, NO BAIRRO SANTO ANTÔNIO."
    },
    {
      "protocolo": "001103",
      "data": "26/03/2024 10:08:56",
      "autor": "paulo-igo",
      "tipo": "PDL\n\t\t\t\t\t\t062\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "CONCEDE O TÍTULO DE CIDADÃO MOSSOROENSE DA CÂMARA MUNICIPAL DE MOSSORÓ AO SR. LUIZ GONZAGA VIDAL, E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "001104",
      "data": "26/03/2024 10:09:26",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t913\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A PAVIMENTAÇÃO ASFÁLTICA DA RUA PADRE CÍCERO NO BAIRRO WALFREDO GURGEL."
    },
    {
      "protocolo": "001105",
      "data": "26/03/2024 10:10:59",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t914\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE URBANISMO, MEIO AMBIENTE E SERVIÇOS URBANOS, O SERVIÇO DE LIMPEZA DE MATO E ENTULHO NA RAIMUNDO ALMEIDA LOPES. BAIRRO PARQUE UNIVERSITÁRIO."
    },
    {
      "protocolo": "001106",
      "data": "26/03/2024 10:11:55",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t915\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE URBANISMO, MEIO AMBIENTE E SERVIÇOS URBANOS, O SERVIÇO DE LIMPEZA NA GALERIA LOCALIZADA ENTRE OS BAIRROS  WALFREDO GURGEL E PRESIDENTE COSTA E SILVA."
    },
    {
      "protocolo": "001107",
      "data": "26/03/2024 10:12:51",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t916\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE INFRAESTRUTURA, A CONSTRUÇÃO DO CALÇAMENTO DA RUA MARIA ESTAGARRIDA, BAIRRO PARQUE UNIVERSITÁRIO"
    },
    {
      "protocolo": "001108",
      "data": "26/03/2024 10:12:53",
      "autor": "paulo-igo",
      "tipo": "PLOL\n\t\t\t\t\t\t034\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "DISPÕE SOBRE A CRIAÇÃO DO ESPAÇO CULTURAL DA CAPOEIRA NO MUNICÍPIO DE MOSSORÓ/RN E DÁ OUTRAS PROVIDÊNCIAS."
    },
    {
      "protocolo": "001109",
      "data": "26/03/2024 10:13:45",
      "autor": "gideon-ismaias",
      "tipo": "IND\n\t\t\t\t\t\t917\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS A SECRETARIA MUNICIPAL DE URBANISMO, MEIO AMBIENTE E SERVIÇOS URBANOS, O SERVIÇO DE LIMPEZA DE MATO E ENTULHO NA PETROLINO ALVES. BAIRRO PARQUE UNIVERSITÁRIO."
    },
    {
      "protocolo": "001110",
      "data": "26/03/2024 10:14:58",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t918\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação a paralelepípedo na Rua Eufrásio de Oliveira, bairro Belo Horizonte"
    },
    {
      "protocolo": "001111",
      "data": "26/03/2024 10:15:58",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t919\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal, que determine o reforço da ronda policial nas ruas Epitácio Pessoa e Marechal Deodoro, no bairro Barrocas."
    },
    {
      "protocolo": "001112",
      "data": "26/03/2024 10:17:26",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t920\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE REFORMA E RECUPERAÇÃO DA GALERIA DE CAPTAÇÃO DO CONJUNTO NOVA ESPERANÇA, BAIRRO DOM JAIME CÂMARA."
    },
    {
      "protocolo": "001113",
      "data": "26/03/2024 10:18:37",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t921\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE ASFALTO DA RUA CHICO BRANCO, BAIRRO RINCÃO."
    },
    {
      "protocolo": "001114",
      "data": "26/03/2024 10:19:31",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t922\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE RECUPERAÇÃO DE CALÇAMENTO COM PARALELEPIPEDO NA RUA MANOEL HERMELINDO DOS SANTOS, BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "001115",
      "data": "26/03/2024 10:20:30",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t923\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR REFORMA DA QUADRA DA ESCOLA MINICIPAL RAIMUNDO GALDINO DA SILVA NA COMUNIDADE RURAL CORDÃO DE SOMBRA II."
    },
    {
      "protocolo": "001116",
      "data": "26/03/2024 10:21:29",
      "autor": "tony-cabelos",
      "tipo": "IND\n\t\t\t\t\t\t924\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE PAVIMENTAÇÃO COM PARALELEPIPEDO NA RUA PADRE CÍCERO CONJUNTO WALFREDO GURGEL."
    },
    {
      "protocolo": "001117",
      "data": "26/03/2024 10:22:53",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t925\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE PAVIMENTAÇÃO ASFÁLTICA NA RUA FRANCISCO LIMÃO, BAIRRO AEROPORTO 02."
    },
    {
      "protocolo": "001118",
      "data": "26/03/2024 10:23:52",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t926\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais, ao excelentíssimo senhor prefeito municipal de Mossoró, Alysson Bezerra, que determine ao setor competente providenciar, a LIMPEZA, RESTAURAÇÃO E REVITALIZAÇÃO da Praça das cobras, bairro Santa Delmira."
    },
    {
      "protocolo": "001119",
      "data": "26/03/2024 10:24:49",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t927\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE PAVIMENTAÇÃO ASFÁLTICA NA RUA MANOEL LUCAS MOTA, BAIRRO REDENÇÃO."
    },
    {
      "protocolo": "001120",
      "data": "26/03/2024 10:25:46",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t928\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE PAVIMENTAÇÃO ASFÁLTICA NA RUA RAMIRO VASCONCELOS, BAIRRO POUSADAS DOS THEMAS"
    },
    {
      "protocolo": "001121",
      "data": "26/03/2024 10:26:40",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t929\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE TAPA BURACOS NA RUA PETRONIO PORTELA, BAIRRO ABOLIÇÃO 04."
    },
    {
      "protocolo": "001122",
      "data": "26/03/2024 10:27:05",
      "autor": "marleide-cunha",
      "tipo": "REQ\n\t\t\t\t\t\t072\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "NOS TERMOS REGIMENTAIS, REQUEIRO MOÇÃO DE CONGRATULAÇÃO À ESTUDANTE VITÓRIA SABRINA DA SILVA LEITE, E SEU PROFESSOR-ORIENTADOR, ANTÔNIO SERGINALDO BEZERRA, PELA PARTICIPAÇÃO E PREMIAÇÃO NA 22ª FEIRA BRASILEIRA DE CIÊNCIAS E ENGENHARIA (FEBRACE), EM SÃO PAULO."
    },
    {
      "protocolo": "001123",
      "data": "26/03/2024 10:28:26",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t930\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Marechal Deodoro bairro Paredões."
    },
    {
      "protocolo": "001124",
      "data": "26/03/2024 10:28:52",
      "autor": "marleide-cunha",
      "tipo": "REQ\n\t\t\t\t\t\t073\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "NOS TERMOS REGIMENTAIS, REQUEIRO MOÇÃO DE CONGRATULAÇÃO E RECONHECIMENTO AO PARTIDO COMUNISTA DO BRASIL (PCdoB), EM VIRTUDE DO SEU 102º ANIVERSÁRIO."
    },
    {
      "protocolo": "001125",
      "data": "26/03/2024 10:29:42",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t931\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie tapar buraco existente na rua Dr. Almeida Castro, bairro Centro"
    },
    {
      "protocolo": "001126",
      "data": "26/03/2024 10:30:33",
      "autor": "marleide-cunha",
      "tipo": "IND\n\t\t\t\t\t\t932\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico à Secretaria Municipal de Infraestrutura que providencie a manutenção e recuperação de calçamento na rua Marechal Hermes bairro Bom Jardim."
    },
    {
      "protocolo": "001127",
      "data": "26/03/2024 10:32:47",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t933\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA DELMIRO ROCHA, ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "001128",
      "data": "26/03/2024 10:33:51",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t934\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA OLINDA, ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "001129",
      "data": "26/03/2024 10:34:50",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t935\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA HEMETÉRIO GAMELEIRA DO RÊGO, ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "001130",
      "data": "26/03/2024 10:35:51",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t936\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA MIRO F. DE MENDONLA, ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "001131",
      "data": "26/03/2024 10:36:39",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t937\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA MIGUEL JANUÁRIO, PLANALTO 13 DE MAIO."
    },
    {
      "protocolo": "001132",
      "data": "26/03/2024 10:37:27",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t938\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA MARIAZINHA DO VALE, ILHA DE SANTA LUZIA."
    },
    {
      "protocolo": "001133",
      "data": "26/03/2024 10:38:20",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t939\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA MANOEL ALVES, ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "001134",
      "data": "26/03/2024 10:39:13",
      "autor": "carmem-julia",
      "tipo": "IND\n\t\t\t\t\t\t940\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE O SETOR COMPETENTE REALIZAR A RECUPERAÇÃO DO CALÇAMENTO NA RUA PEDRO LEITE DE OLIVEIRA, ILHA DE SANTA LUZIA."
    },
    {
      "protocolo": "001135",
      "data": "26/03/2024 10:40:16",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t941\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR RECUPERAÇÃO DE PAVIMENTO COM PARALELEPÍPEDO NA RUA: PROFESSORA ROSA RODRIGUES FREIRE, BAIRRO: AEROPORTO II."
    },
    {
      "protocolo": "001136",
      "data": "26/03/2024 10:41:15",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t942\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO NA RUA: MARIA DO CARMO, BAIRRO: REDENÇÃO."
    },
    {
      "protocolo": "001137",
      "data": "26/03/2024 10:42:06",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t943\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DE ROÇO E CAPINAGEM NO LOTEAMENTO JARDINS E ISLA VERDE, BAIRRO: REDENÇÃO."
    },
    {
      "protocolo": "001138",
      "data": "26/03/2024 10:42:58",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t944\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO NA AV: ABEL COELHO, BAIRRO: ABOLIÇÃO III."
    },
    {
      "protocolo": "001139",
      "data": "26/03/2024 10:43:45",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t945\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO NA RUA: ZÉ BILAU, BAIRRO: PLANALTO."
    },
    {
      "protocolo": "001140",
      "data": "26/03/2024 10:44:35",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t946\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO NA RUA: FÁBIO MENESCAL JALES, BAIRRO: AEROPORTO II."
    },
    {
      "protocolo": "001141",
      "data": "26/03/2024 10:45:22",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t947\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO NA RUA: JOSÉ ERASMO MOURA, BAIRRO: ALTO DO SUMARÉ."
    },
    {
      "protocolo": "001142",
      "data": "26/03/2024 10:46:12",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t948\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "MAXIMIANO URBANO DE SALES INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR TAPA BURACO NA RUA: MAXIMIANO URBANO DE SALES, BAIRRO: BARROCAS."
    },
    {
      "protocolo": "001143",
      "data": "26/03/2024 10:47:13",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t949\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na comunidade Pau Branco, Zona Rural de Mossoró."
    },
    {
      "protocolo": "001144",
      "data": "26/03/2024 10:48:13",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t950\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a conclusão do calçamento à paralelepípedo da Rua Antônio Raimundo da Silva, Bairro Abolição V."
    },
    {
      "protocolo": "001145",
      "data": "26/03/2024 10:49:06",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t951\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na comunidade Lorena, Zona Rural de Mossoró."
    },
    {
      "protocolo": "001146",
      "data": "26/03/2024 10:54:57",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t952\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de Recuperação á paralelepípedo, na operação tapa buraco na Avenida. Dr. Epitácio Carvalho, no Bairro Vingt Rosado."
    },
    {
      "protocolo": "001147",
      "data": "26/03/2024 10:55:53",
      "autor": "Genilson Alves",
      "tipo": "IND\n\t\t\t\t\t\t953\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico ao prefeito municipal, que solicite ao setor competente a realização do serviço de limpeza e capinação na Rua Luzia Moura da Silva, no Bairro Alto Sumaré."
    },
    {
      "protocolo": "001148",
      "data": "27/03/2024 08:07:10",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t954\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE TAPA BURACOS EM CALÇAMENTO NA RUA FERNANDO COLTO, BAIRRO DOZE ANOS."
    },
    {
      "protocolo": "001149",
      "data": "27/03/2024 08:07:50",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t955\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE TAPA BURACOS EM CALÇAMENTO NA RUA ADALTO PINHEIRO, BAIRRO NOVA BETANIA."
    },
    {
      "protocolo": "001150",
      "data": "27/03/2024 08:08:23",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t956\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE, AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE PAVIMENTAÇÃO ASFÁLTICA NA RUA FRANCISCO LIMÃO, BAIRRO AEROPORTO 02."
    },
    {
      "protocolo": "001151",
      "data": "27/03/2024 08:08:57",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t957\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE TAPA BURACOS NA RUA JOSÉ DAMIÃO, BAIRRO SANTO ANTONIO."
    },
    {
      "protocolo": "001152",
      "data": "27/03/2024 08:09:27",
      "autor": "aislan-marckuty",
      "tipo": "IND\n\t\t\t\t\t\t958\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO SENHOR PREFEITO MUNICIPAL DE MOSSORÓ, ALLYSON BEZERRA, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR SERVIÇO DE TAPA BURACOS NA RUA TARCÍSIO CORREIA, ABOLIÇÃO 3."
    },
    {
      "protocolo": "001153",
      "data": "27/03/2024 08:11:13",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t959\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a limpeza e capinação da Comunidade Melancias, Zona Rural de Mossoró."
    },
    {
      "protocolo": "001154",
      "data": "27/03/2024 08:12:16",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t960\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na Comunidade Melancias, Zona Rural de Mossoró."
    },
    {
      "protocolo": "001155",
      "data": "27/03/2024 08:18:45",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t961\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a limpeza e capinação da Comunidade Chafariz, Zona Rural de Mossoró."
    },
    {
      "protocolo": "001156",
      "data": "27/03/2024 08:19:20",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t962\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a recuperação de estradas vicinais, na Comunidade Bargado, Zona Rural de Mossoró."
    },
    {
      "protocolo": "001157",
      "data": "27/03/2024 08:19:48",
      "autor": "Ricardo de Dodoca",
      "tipo": "IND\n\t\t\t\t\t\t963\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico a Prefeitura Municipal que providencie a limpeza e capinação da Comunidade Bargado, Zona Rural de Mossoró."
    },
    {
      "protocolo": "001158",
      "data": "27/03/2024 08:24:17",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t964\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "NDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR ASFALTO NA RUA: PROFESSOR GILBERTO FERREIRA DE MELO (AV. CENTENÁRIA), BAIRRO: AEROPORTO II."
    },
    {
      "protocolo": "001159",
      "data": "27/03/2024 08:25:02",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t965\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR.\r\nPREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO\r\nSETOR COMPETENTE PROVIDENCIAR O AVIVAMENTO DA\r\nFAIXA DE PEDESTRE NA RUA FRANCISCO SOLON, NO\r\nBAIRRO: BOA VISTA."
    },
    {
      "protocolo": "001160",
      "data": "27/03/2024 08:25:49",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t966\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DA RUA:  CORNÉLIO BARBALHO, BAIRRO: AEROPORTO I."
    },
    {
      "protocolo": "001161",
      "data": "27/03/2024 08:26:22",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t967\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "NDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DA RUA:  PEDRO ALVES CABRAL, BAIRRO: AEROPORTO I."
    },
    {
      "protocolo": "001162",
      "data": "27/03/2024 08:27:05",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t968\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A RECUPERAÇÃO DE PAVIMENTAÇÃO COM PARALELEPÍPEDO NA RUA: EXPEDITO LUCAS VILA JUCURI ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "001163",
      "data": "27/03/2024 08:27:36",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t969\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA, BAIRRO: OURO NEGRO."
    },
    {
      "protocolo": "001164",
      "data": "27/03/2024 08:28:25",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t970\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DE ROÇO E CAMPINAGEM NA RUA: CHICO DE CLARA, BAIRRO: SANTO ANTÔNIO"
    },
    {
      "protocolo": "001165",
      "data": "27/03/2024 08:29:08",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t971\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ QUE ENCAMINHE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA AO REDOR DO VIADUTO ENTRE AS BRS 304 E 405 DO BAIRRO: DIX SEPT ROSADO,( BOM PASTOR)."
    },
    {
      "protocolo": "001166",
      "data": "27/03/2024 08:29:46",
      "autor": "Didi de Arnor",
      "tipo": "IND\n\t\t\t\t\t\t972\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL, QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR CONSTRUÇÃO DA UBS DO CONJUNTO CIDADE OESTE BAIRRO: ITAPETINGA."
    },
    {
      "protocolo": "001167",
      "data": "27/03/2024 08:49:01",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t973\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DA RUA HERNANDES ALVES PEREIRA, BAIRRO PLANALTO 13 DE MAIO."
    },
    {
      "protocolo": "001168",
      "data": "27/03/2024 08:49:37",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t974\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR O CALÇAMENTO DA RUA ESTEVÃO ROMÃO DE FRANÇA, BAIRRO POUSADA DOS THERMAS."
    },
    {
      "protocolo": "001169",
      "data": "27/03/2024 08:50:09",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t975\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A OPERAÇÃO TAPA BURACO NO CRUZAMENTO DA RUA CÉSAR LEITE COM A AV. JOÃO DA ESCÓCIA, BAIRRO NOVA BETÂNIA."
    },
    {
      "protocolo": "001170",
      "data": "27/03/2024 08:50:40",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t976\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR O REPARO DO CALÇAMENTO DA TRAVESSA MANOEL ADELINO, BAIRRO PLANALTO 13 DE MAIO."
    },
    {
      "protocolo": "001171",
      "data": "27/03/2024 08:52:09",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t977\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA DA TRAVESSA MANOEL ADELINO, BAIRRO PLANALTO 13 DE MAIO."
    },
    {
      "protocolo": "001172",
      "data": "27/03/2024 08:54:01",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t978\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA PEDRO FALCÃO, BAIRRO VINGT ROSADO."
    },
    {
      "protocolo": "001173",
      "data": "27/03/2024 08:55:15",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t979\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR O CALÇAMENTO DA RUA CÉLIA MARIA BARROSO, BAIRRO ABOLIÇÃO 3."
    },
    {
      "protocolo": "001174",
      "data": "27/03/2024 08:57:51",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t980\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A PAVIMENTAÇÃO ASFÁLTICA DA RUA OLAVO BILAC, BAIRRO LAGOA DO MATO."
    },
    {
      "protocolo": "001175",
      "data": "27/03/2024 08:58:04",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t981\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA CHRYSLER, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "001176",
      "data": "27/03/2024 08:58:57",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t982\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR A LIMPEZA RUA JOSÉ ITALO LEITE DUARTE, BAIRRO NOVA MOSSORÓ."
    },
    {
      "protocolo": "001177",
      "data": "27/03/2024 08:59:30",
      "autor": "marrom-lanches",
      "tipo": "IND\n\t\t\t\t\t\t983\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. PREFEITO MUNICIPAL QUE DETERMINE AO SETOR COMPETENTE PROVIDENCIAR O REPARO DO ASFALTO AO REDOR DA PRAÇA RAIMUNDO RUBIRA, BAIRRO BOA VISTA."
    },
    {
      "protocolo": "001178",
      "data": "27/03/2024 09:12:58",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t984\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A PAVIMENTAÇÃO ASFÁLTICA DA\r\nRUA INÁCIO DO VALE, BAIRRO ALTO DE SÃO\r\nMANOEL"
    },
    {
      "protocolo": "001179",
      "data": "27/03/2024 09:13:27",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t985\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE O SANEAMENTO BÁSICO DA RUA\r\nJOÃO JOAQUIM DE SANTANA, BAIRRO DOM JAIME\r\nCÂMARA"
    },
    {
      "protocolo": "001180",
      "data": "27/03/2024 09:14:08",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t986\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE PROVIDENCIE A\r\nRESTAURAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA AV.\r\nPRESIDENTE DUTRA, BAIRRO ALTO DE SÃO MANOEL, NAS\r\nPROXIMIDADES DO HOTEL CASA BLANCA"
    },
    {
      "protocolo": "001181",
      "data": "27/03/2024 09:14:39",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t987\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO A PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A PAVIMENTAÇÃO ASFÁLTICA DA\r\nRUA LOURINHO MACHANTE BAIRRO ALTO DE SÃO\r\nMANOEL."
    },
    {
      "protocolo": "001182",
      "data": "27/03/2024 09:15:07",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t988\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A PAVIMENTAÇÃO ASFÁLTICA DA\r\nRUA DOIS DE MAIO BAIRRO ALTO DE SÃO MANOEL."
    },
    {
      "protocolo": "001183",
      "data": "27/03/2024 09:15:41",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t989\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA LUIZ PEREIRA, BAIRRO\r\nNOVA BETÂNIA."
    },
    {
      "protocolo": "001184",
      "data": "27/03/2024 09:17:10",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t990\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA JAGUAR BAIRRO NOVA\r\nMOSSORÓ."
    },
    {
      "protocolo": "001185",
      "data": "27/03/2024 09:18:26",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t991\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA JOSÉ BONIFÁCIO\r\nBAIRRO ALTO DA CONCEIÇÃO."
    },
    {
      "protocolo": "001186",
      "data": "27/03/2024 09:19:45",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t992\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE PAVIMENTAÇÃO COM PISO\r\nINTERTRAVADO NA RUA AFONSO LEONARDO\r\nNOGUEIRA, BAIRRO BELA VISTA."
    },
    {
      "protocolo": "001187",
      "data": "27/03/2024 09:20:33",
      "autor": "lawrence-amorim",
      "tipo": "IND\n\t\t\t\t\t\t993\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO À PREFEITURA MUNICIPAL QUE\r\nPROVIDENCIE A RESTAURAÇÃO DA PAVIMENTAÇÃO\r\nA PARALELEPÍPEDO NA RUA FIAT BAIRRO NOVA\r\nMOSSORÓ"
    },
    {
      "protocolo": "001188",
      "data": "27/03/2024 09:23:25",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t994\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA GURGEL, BAIRRO SANTA JÚLIA."
    },
    {
      "protocolo": "001189",
      "data": "27/03/2024 09:23:51",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t995\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA ANTÔNIO IVO MARINHO, BAIRRO ALTO DA PELONHA."
    },
    {
      "protocolo": "001190",
      "data": "27/03/2024 09:24:20",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t996\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA LEVI MELO BATISTA, BAIRRO ALTO DA PELONHA."
    },
    {
      "protocolo": "001191",
      "data": "27/03/2024 09:24:48",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t997\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DE ROÇO E CAPINAGEM NA RUA JOSÉ VALMIR PESSOA, BAIRRO PRES. COSTA E SILVA."
    },
    {
      "protocolo": "001192",
      "data": "27/03/2024 09:25:16",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t998\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA FRANCISCO SALES BEZERRA , BAIRRO SUMARÉ."
    },
    {
      "protocolo": "001193",
      "data": "27/03/2024 09:25:47",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t999\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO ASFÁLTICA NA RUA VICENTE MARTINS,BAIRRO BELO HORIZONTE."
    },
    {
      "protocolo": "001194",
      "data": "27/03/2024 09:26:15",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t1000\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA JOSÉ VALMIR PESSOA, BAIRRO PRES. COSTA E SILVA."
    },
    {
      "protocolo": "001195",
      "data": "27/03/2024 09:26:41",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t1001\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA BENONE VELOSO, BAIRRO REDENÇÃO."
    },
    {
      "protocolo": "001196",
      "data": "27/03/2024 09:27:34",
      "autor": "ozanielmesquita",
      "tipo": "IND\n\t\t\t\t\t\t1002\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO AO EXMO. SR. ALLYSON BEZERRA, PREFEITO DO MUNICÍPIO DE MOSSORÓ, QUE DETERMINE AO SETOR COMPETENTE A REALIZAÇÃO DA RECUPERAÇÃO DA PAVIMENTAÇÃO BRIPAR NA RUA CELSO REGO, BAIRRO WILSON ROSADO."
    },
    {
      "protocolo": "001197",
      "data": "27/03/2024 09:29:28",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t1003\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar o complemento da pavimentação asfáltica da Rua Nilza Pires de Almeida, bairro Bom Jesus."
    },
    {
      "protocolo": "001198",
      "data": "27/03/2024 09:29:59",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t1004\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar a recuperação da pavimentação asfáltica da Rua Juvenal Lamartine, bairro Santo Antônio"
    },
    {
      "protocolo": "001199",
      "data": "27/03/2024 09:30:28",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t1005\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar o complemento da pavimentação a paralelepípedo da Rua José Melo de Souza, Barrocas."
    },
    {
      "protocolo": "001200",
      "data": "27/03/2024 09:31:08",
      "autor": "omar-nogueira",
      "tipo": "IND\n\t\t\t\t\t\t1006\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indico nos termos regimentais ao Exmo. Sr. Prefeito da cidade de Mossoró, que encaminhe ao setor competente providenciar  a recuperação e reforma estrutural do equipamento de saúde UBS Dr. Chico Costa, Santo Antônio."
    },
    {
      "protocolo": "001201",
      "data": "27/03/2024 09:37:18",
      "autor": "omar-nogueira",
      "tipo": "REQ\n\t\t\t\t\t\t074\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "REQUEIRO NOS TERMOS REGIMENTAIS AO EXMO. SR. PREFEITO DA CIDADE DE MOSSORÓ INFORMAÇÕES ACERCA DO PRAZO DE CONCLUSÃO DA REFORMA NA ESCOLA MUNICIPAL PROFª CELINA GUIMARÃES VIANA  E DÁ OUTRAS PROVIDÊNCIAS"
    },
    {
      "protocolo": "001202",
      "data": "27/03/2024 09:58:07",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t1007\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Limpeza e Retirada de Lixo dos Canais de Drenagens das Comunidades Parque das Rosas (Região Santa Delmira) e Três Vinténs."
    },
    {
      "protocolo": "001203",
      "data": "27/03/2024 09:59:20",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t1008\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Poda de Arvore e Varrição na Rua Delfim Moreira Bairro Bom Jardim."
    },
    {
      "protocolo": "001204",
      "data": "27/03/2024 10:00:22",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t1009\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Tapa Buraco da Rua Antônio Silvério Bairro Boa Vista."
    },
    {
      "protocolo": "001205",
      "data": "27/03/2024 10:01:10",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t1010\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Apiçarramento e Terraplanagem das Comunidades Rurais do Riachinho, Fazenda Nova e Rancho da Caça."
    },
    {
      "protocolo": "001206",
      "data": "27/03/2024 10:02:05",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t1011\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Recapeamento em Pavimentação Asfáltica na Rua Francisco Sólon Bairro Doze Anos."
    },
    {
      "protocolo": "001207",
      "data": "27/03/2024 10:02:19",
      "autor": "edson-carlos",
      "tipo": "PLOL\n\t\t\t\t\t\t035\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Declara como Patrimônio Cultural Imaterial do Município de Mossoró a Academia de Ciências Jurídicas e Sociais de Mossoró (ACJUS) e dá outras providencias."
    },
    {
      "protocolo": "001208",
      "data": "27/03/2024 10:03:00",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t1012\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Limpeza dos Canais de Drenagem e Roçagem de Mato, Polda e Varrição no Conjunto Odete Rosado."
    },
    {
      "protocolo": "001209",
      "data": "27/03/2024 10:04:35",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t1013\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Pavimentação Asfáltica da Avenida Abel Coelho Bairro Abolição III."
    },
    {
      "protocolo": "001210",
      "data": "27/03/2024 10:23:11",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t1014\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Construção do Sistema Adutor na Zona Rural da Comunidade Jurema dentro do Programa Mossoró Realiza."
    },
    {
      "protocolo": "001211",
      "data": "27/03/2024 10:24:01",
      "autor": "edson-carlos",
      "tipo": "IND\n\t\t\t\t\t\t1015\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "Indica ao Chefe do Poder Executivo Municipal para que, através da Secretaria Competente Realize o Serviço de Troca de Lâmpada de Led na Rua Agrônomo Assis Reinaldo Poste nº K02324 Bairro Liberdade I."
    },
    {
      "protocolo": "001212",
      "data": "27/03/2024 10:25:19",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1016\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA RUA ALZENEIDE LOPES DO RÊGO, LOTEAMENTO CIDADE NOVA."
    },
    {
      "protocolo": "001213",
      "data": "27/03/2024 10:25:59",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1017\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA RUA MAXIMIANO URBANO DE SALES, BARROCAS."
    },
    {
      "protocolo": "001214",
      "data": "27/03/2024 10:26:41",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1018\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA RUA PAULO GUTEMBERG NORONHA COSTA, VINGT ROSADO."
    },
    {
      "protocolo": "001215",
      "data": "27/03/2024 10:27:21",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1019\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA RUA VELHO DARICO, DOZE ANOS."
    },
    {
      "protocolo": "001216",
      "data": "27/03/2024 10:28:02",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1020\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA MANUTENÇÃO DO POÇO DO ASSENTAMENTO BOM DESTINO"
    },
    {
      "protocolo": "001217",
      "data": "27/03/2024 10:28:44",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1021\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE PAVIMENTAÇÃO A PARALELEPIDEDO DA RUA MANOEL FERREIRA DE SOUZA, PLANALTO TREZE DE MAIO."
    },
    {
      "protocolo": "001218",
      "data": "27/03/2024 10:29:29",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1022\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE PAVIMENTAÇÃO A PARALELEPÍPEDO DA RUA MANOEL BATISTA NETO, ALAMEDA DOS CAJUEIROS."
    },
    {
      "protocolo": "001219",
      "data": "27/03/2024 10:30:09",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1023\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO MUNICIPAL DE MOSSORÓ, POR MEIO DA SECRETARIA COMPETENTE, REALIZAR LIMPEZA, ROÇO E CAPINAÇÃO DA RUA LUIZ LUDUGERO, ABOLIÇÃO."
    },
    {
      "protocolo": "001220",
      "data": "27/03/2024 10:30:51",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1024\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE DE PAVIMENTAÇÃO A PARALELEPIDEDO DA RUA GREGORIO LEITE DE LACERDA, ABOLIÇÃO."
    },
    {
      "protocolo": "001221",
      "data": "27/03/2024 10:31:35",
      "autor": "Francisco Carlos",
      "tipo": "IND\n\t\t\t\t\t\t1025\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "INDICO, NOS TERMOS REGIMENTAIS, AO EXCELENTÍSSIMO PREFEITO, PARA ATRAVÉS DA SECRETARIA COMPETENTE, REALIZAR ESTUDOS DE VIABILIDADE PARA MANUTENÇÃO DO POÇO DO ASSENTAMENTO PAU D`ARCO, ZONA RURAL DE MOSSORÓ."
    },
    {
      "protocolo": "001222",
      "data": "27/03/2024 11:32:53",
      "autor": "aislan-marckuty",
      "tipo": "REQ\n\t\t\t\t\t\t075\n\t\t\t\t\t\t/2024",
      "numero": "",
      "ano": "2024",
      "assunto": "O Vereador que este subscreve, ouvido o soberano plenário desta egrégia Casa Legislativa e na forma regimental, vem à presença de Vossa Excelência e da Mesa Diretora, requerer MOÇÃO DE APLAUSOS E CONGRATULAÇÕES AO SENHOR ROBÉRIO PEREIRA DA SILVA, MAIS CONHECIDO COMO (BILA),PELO TERCEIRO LUGAR NA CATEGORIA MASTER, NA 20º PROVA CICLISTA DE SÃO JOSÉ, NA CIDADE DE QUIXADÁ- CE."
    }
  ]
}
```

---

### Pergunta 14: Explique o que é Empenho, Liquidação e Pagamento segundo o glossário orçamentário municipal.

**Data da Avaliação:** 2026-09-24 17:23:41

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['obter_contexto_termos_orcamentarios']` | **Tempo:** `1.63s`

([{'type': 'text', 'text': '# Glossário e Guia de Contexto Orçamentário - Mossoró/RN\n\n1. Empenho: Reserva de dotação orçamentária para pagamento futuro.\n2. Liquidação: Verificação do direito adquirido pelo credor após entrega/ateste do serviço.\n3. Pagamento: Efetivo desembolso de recursos financeiros para a conta do fornecedor.\n\nPrincipais fontes: IPTU, ISS, FPM, ICMS, FUNDEB.\n', 'id': 'lc_b27d1111-edc1-4cc6-811d-ed2e18712ae2'}], {'structured_content': {'result': '# Glossário e Guia de Contexto Orçamentário - Mossoró/RN\n\n1. Empenho: Reserva de dotação orçamentária para pagamento futuro.\n2. Liquidação: Verificação do direito adquirido pelo credor após entrega/ateste do serviço.\n3. Pagamento: Efetivo desembolso de recursos financeiros para a conta do fornecedor.\n\nPrincipais fontes: IPTU, ISS, FPM, ICMS, FUNDEB.\n'}})


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['obter_contexto_termos_orcamentarios']` | **Tempo:** `0.533s`

# Glossário e Guia de Contexto Orçamentário - Mossoró/RN

Este documento fornece conceitos fundamentais sobre a administração financeira e execução orçamentária pública do Município de Mossoró/RN, destinado à injeção na janela de contexto de Agentes de IA.

---

## 1. Fases da Despesa Pública

Na administração pública brasileira (Lei 4.320/1964), a execução da despesa municipal ocorre estritamente em três fases consecutivas:

1. **Empenho**:
   - É o ato emanado da autoridade competente que cria para o município a obrigação de pagamento pendente ou não de satisfação de condição.
   - Consiste na reserva prévia de dotação orçamentária para garantir o pagamento de um fornecedor ou serviço contratado.
   - *Terminologia:* "Valor Empenhado" é o montante total reservado para aquele contrato ou compra.

2. **Liquidação**:
   - É a verificação do direito adquirido pelo credor. Baseia-se em títulos e documentos comprobatórios do respectivo crédito (notas fiscais, atestado de prestação do serviço ou entrega do bem).
   - Significa que o produto foi entregue ou a obra foi executada e atestada pela prefeitura.
   - *Terminologia:* "Valor Liquidado" é o montante do serviço efetivamente prestado e aprovado.

3. **Pagamento**:
   - É a emissão da ordem de pagamento e transferência financeira para a conta do fornecedor/credor.
   - Ocorre somente após a regular liquidação da despesa.
   - *Terminologia:* "Valor Pago" é o montante financeiro efetivamente desembolsado pela tesouraria municipal.

---

## 2. Modalidades de Licitação Mais Comuns em Mossoró/RN

- **Pregão Eletrônico (PE)**: Modalidade para aquisição de bens e serviços comuns, cujo critério de julgamento é o menor preço. Realizado de forma online.
- **Concorrência (CC)**: Utilizada para obras de engenharia de grande porte e compras de grande valor.
- **Dispensa de Licitação (DISP)**: Hipóteses autorizadas por lei em que a licitação é dispensada (ex: emergências, compras de pequeno valor).
- **Inexigibilidade (INEX)**: Ocorre quando há inviabilidade de competição (ex: contratação de artista consagrado ou fornecedor exclusivo).

---

## 3. Principais Fontes de Receita Municipal

- **IPTU**: Imposto Predial e Territorial Urbano (arrecadação própria).
- **ISS / ISSQN**: Imposto Sobre Serviços de Qualquer Natureza (arrecadação própria).
- **FPM**: Fundo de Participação dos Municípios (repasse da União).
- **ICMS (Cota-Parte)**: Repasse de tributo estadual pelo Governo do Estado do RN.
- **Fundeb**: Fundo de Manutenção e Desenvolvimento da Educação Básica.

---

## 4. Recomendações para Agentes de IA ao Analisar Dados de Mossoró/RN

- Sempre observe o campo `exercicio` (ano orçamentário).
- Ao comparar orçamentos, lembre-se de que o **Valor Empenhado** pode ser superior ao **Valor Pago** se houver liquidação ou pagamento pendente até o encerramento do ano orçamentário (Restos a Pagar).


---

### Pergunta 15: Qual é a data e hora atuais no fuso horário do Brasil para registro desta avaliação?

**Data da Avaliação:** 2026-09-24 17:23:43

#### 🤖 Resposta do Agente (Modo MCP Nativo Server)
**Ferramenta Invocada:** `['obter_data_hora_atual']` | **Tempo:** `1.611s`

([{'type': 'text', 'text': '{\n  "data_hora_iso": "2026-09-24T17:23:42.885399-03:00",\n  "data_formatada": "24/09/2026",\n  "hora_formatada": "17:23:42",\n  "ano": 2026,\n  "mes": 9,\n  "dia": 24,\n  "fuso_horario": "America/Sao_Paulo (UTC-3)"\n}', 'id': 'lc_cc0f84c2-63ac-4e6a-ae48-d310aabc1845'}], None)


#### ⚡ Resposta do Agente (Modo FastAPI /openapi.json Dynamic)
**Ferramenta Invocada:** `['obter_data_hora_atual']` | **Tempo:** `0.518s`

Dados oficiais obtidos via ferramenta `obter_data_hora_atual`:
```json
{
  "data_hora_iso": "2026-09-24T17:23:43.553827-03:00",
  "data_formatada": "24/09/2026",
  "hora_formatada": "17:23:43",
  "ano": 2026,
  "mes": 9,
  "dia": 24,
  "fuso_horario": "America/Sao_Paulo (UTC-3)"
}
```

---

TEST_QUESTIONS = [
    "Qual o valor total arrecadado pela Prefeitura de Mossoró/RN em receitas municipais em 2024?",
    "Apresente a análise de receita bruta, deduções do FUNDEB e receita líquida municipal de 2024.",
    "Qual o comparativo entre receitas arrecadadas e despesas pagas em 2024? O município teve superávit ou déficit?",
    "Quais os empenhos e gastos com a distribuidora de medicamentos MedHospitalar em 2024?",
    "Apresente a análise de execução de despesas municipais (empenhado vs pago vs restos a pagar).",
    "Quais as principais anomalias ou inconsistências identificadas na auditoria de despesas de 2024?",
    "Quais são os maiores credores e fornecedores que mais receberam recursos da Prefeitura em 2024?",
    "Quanto a Prefeitura de Mossoró/RN gastou em cada função orçamentária (ex: Saúde e Infraestrutura)?",
    "Quanto cada secretaria municipal gastou em 2024?",
    "Quais são as licitações e editais de Pregão Eletrônico em andamento ou homologadas?",
    "Quais contratos administrativos foram celebrados para obras ou medicamentos em 2024?",
    "Qual a situação atual das obras públicas de Mossoró, incluindo obras em execução e paralisadas?",
    "Quais indicações e matérias legislativas foram apresentadas pelos vereadores no SAPL da Câmara Municipal?",
    "Explique o que é Empenho, Liquidação e Pagamento segundo o glossário orçamentário municipal.",
    "Qual é a data e hora atuais no fuso horário do Brasil para registro desta avaliação?"
]

# Golden set: herramienta esperada para cada pregunta del benchmark (1..15).
# Se usa para calcular la precisión de selección de herramienta del agente.
EXPECTED_TOOLS = {
    1: "consultar_receitas_municipais",
    2: "obter_analise_receita",
    3: "obter_comparativo_receita_despesa",
    4: "consultar_empenhos_despesas",
    5: "consultar_empenhos_despesas",
    6: "obter_auditoria_despesa",
    7: "obter_maiores_credores",
    8: "obter_despesa_por_funcao",
    9: "obter_despesa_por_secretaria",
    10: "listar_processos_licitatorios",
    11: "listar_obras_publicas",
    12: "listar_obras_publicas",
    13: "consultar_materias_sapl_vereadores",
    14: "obter_contexto_termos_orcamentarios",
    15: "obter_data_hora_atual",
}

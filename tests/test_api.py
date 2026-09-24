import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

EXPECTED_OPERATION_IDS = [
    "consultar_receitas_municipais",
    "consultar_receita_detalhada",
    "obter_analise_receita",
    "obter_comparativo_receita_despesa",
    "consultar_empenhos_despesas",
    "obter_analise_despesa",
    "obter_auditoria_despesa",
    "obter_maiores_credores",
    "obter_despesa_por_funcao",
    "obter_despesa_por_secretaria",
    "listar_processos_licitatorios",
    "listar_contratos_municipais",
    "listar_obras_publicas",
    "consultar_materias_sapl_vereadores",
    "obter_contexto_termos_orcamentarios",
    "obter_data_hora_atual",
]

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "online"
    assert data["versao"] == "2.0.0"

def test_openapi_schema_contains_all_operation_ids():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    paths = schema.get("paths", {})

    operation_ids = []
    for path, methods in paths.items():
        for method, details in methods.items():
            if isinstance(details, dict) and "operationId" in details:
                operation_ids.append(details["operationId"])

    for op_id in EXPECTED_OPERATION_IDS:
        assert op_id in operation_ids, f"Operation ID '{op_id}' não encontrado no schema OpenAPI!"

def test_consultar_receitas():
    response = client.get("/receitas/consultar?exercicio=2024&mes=1")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_consultar_receita_detalhada():
    response = client.get("/receitas/detalhada?periodo_inicial=01/2024&periodo_final=03/2024")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "codigo_receita" in data[0]

def test_obter_analise_receita():
    response = client.get("/receitas/analise?periodo_inicial=01/2024&periodo_final=12/2024")
    assert response.status_code == 200
    data = response.json()
    assert "receita_bruta_total" in data
    assert "receita_liquida_total" in data

def test_obter_comparativo_receita_despesa():
    response = client.get("/receitas/comparativo-despesa?periodo_inicial=01/2024&periodo_final=12/2024")
    assert response.status_code == 200
    data = response.json()
    assert "saldo_do_periodo" in data
    assert "situacao" in data

def test_consultar_empenhos():
    response = client.get("/despesas/empenhos?exercicio=2024&credor_nome=Med")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_obter_analise_despesa():
    response = client.get("/despesas/analise?periodo_inicial=01/2024&periodo_final=12/2024")
    assert response.status_code == 200
    data = response.json()
    assert "total_empenhado" in data
    assert "por_secretaria" in data

def test_obter_auditoria_despesa():
    response = client.get("/despesas/auditoria?periodo_inicial=01/2024&periodo_final=12/2024")
    assert response.status_code == 200
    data = response.json()
    assert "anomalias_encontradas" in data
    assert "maiores_credores" in data

def test_obter_maiores_credores():
    response = client.get("/despesas/maiores-credores?periodo_inicial=01/2024&periodo_final=12/2024&quantidade=5")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) <= 5

def test_obter_despesa_por_funcao():
    response = client.get("/despesas/por-funcao?periodo_inicial=01/2024&periodo_final=12/2024")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_obter_despesa_por_secretaria():
    response = client.get("/despesas/por-secretaria?periodo_inicial=01/2024&periodo_final=12/2024")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_listar_licitacoes():
    response = client.get("/licitacoes/listar?exercicio=2024&modalidade=Pregão")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_listar_contratos():
    response = client.get("/contratos/listar?periodo_inicial=01/2024&periodo_final=12/2024")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert "numero_contrato" in data[0]

def test_listar_obras():
    response = client.get("/obras/listar?status=Em%20execução")
    assert response.status_code == 200
    data = response.json()
    assert "obras" in data
    assert "resumo" in data

def test_consultar_sapl():
    response = client.get("/sapl/indicacoes-vereadores?periodo_inicial=01/03/2024&periodo_final=31/03/2024&tipo_materia=IND")
    assert response.status_code == 200
    data = response.json()
    assert "materias" in data
    assert "por_vereador" in data

def test_obter_contexto_termos_orcamentarios():
    response = client.get("/contexto/termos-orcamentarios")
    assert response.status_code == 200
    assert "text/markdown" in response.headers["content-type"]
    assert "Empenho" in response.text

def test_obter_data_hora_atual():
    response = client.get("/utils/data-hora-atual")
    assert response.status_code == 200
    data = response.json()
    assert "data_hora_iso" in data
    assert "fuso_horario" in data

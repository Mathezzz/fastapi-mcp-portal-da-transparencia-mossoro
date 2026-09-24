import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "online"
    assert "especificacao_openapi_llm" in data

def test_openapi_schema_contains_operation_ids():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    paths = schema.get("paths", {})

    # Coletar todos os operationIds definidos no OpenAPI
    operation_ids = []
    for path, methods in paths.items():
        for method, details in methods.items():
            if isinstance(details, dict) and "operationId" in details:
                operation_ids.append(details["operationId"])

    expected_operation_ids = [
        "consultar_receitas_municipais",
        "consultar_empenhos_despesas",
        "listar_processos_licitatorios",
        "obter_contexto_termos_orcamentarios"
    ]

    for op_id in expected_operation_ids:
        assert op_id in operation_ids, f"Operation ID '{op_id}' não encontrado no schema OpenAPI!"

def test_consultar_receitas():
    response = client.get("/receitas/consultar?exercicio=2024&mes=1")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    item = data[0]
    assert "fonte_receita" in item
    assert "valor_arrecadado" in item
    assert item["exercicio"] == 2024

def test_consultar_empenhos():
    response = client.get("/despesas/empenhos?exercicio=2024&credor_nome=Med")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    item = data[0]
    assert "numero_empenho" in item
    assert "credor_nome" in item
    assert "valor_empenhado" in item

def test_listar_licitacoes():
    response = client.get("/licitacoes/listar?exercicio=2024&modalidade=Pregão")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    item = data[0]
    assert "numero_processo" in item
    assert "modalidade" in item
    assert "objeto" in item

def test_obter_contexto_termos_orcamentarios():
    response = client.get("/contexto/termos-orcamentarios")
    assert response.status_code == 200
    assert "text/markdown" in response.headers["content-type"]
    assert "Empenho" in response.text
    assert "Liquidação" in response.text
    assert "Pagamento" in response.text

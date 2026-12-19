"""
Testes unitários para o Servidor MCP Nativo.
"""
import pytest
from mcp_server.server import mcp

@pytest.mark.asyncio
async def test_mcp_list_tools():
    tools = await mcp.list_tools()
    tool_names = [t.name for t in tools]

    expected_tools = [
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
        "obter_data_hora_atual"
    ]

    for expected in expected_tools:
        assert expected in tool_names, f"Tool '{expected}' não encontrada na listagem do Servidor MCP!"

@pytest.mark.asyncio
async def test_mcp_list_resources():
    resources = await mcp.list_resources()
    resource_uris = [str(r.uri) for r in resources]
    assert "contexto://termos-orcamentarios" in resource_uris

@pytest.mark.asyncio
async def test_mcp_call_tool_consultar_receitas():
    result = await mcp.call_tool("consultar_receitas_municipais", arguments={"exercicio": 2024, "mes": 1})
    assert result is not None
    assert not getattr(result, "is_error", False)
    assert getattr(result, "content", None)

@pytest.mark.asyncio
async def test_mcp_call_tool_obter_auditoria_despesa():
    result = await mcp.call_tool("obter_auditoria_despesa", arguments={"periodo_inicial": "01/2024", "periodo_final": "12/2024"})
    assert result is not None

@pytest.mark.asyncio
async def test_mcp_call_tool_listar_obras():
    result = await mcp.call_tool("listar_obras_publicas", arguments={"status": "Em execução"})
    assert result is not None

@pytest.mark.asyncio
async def test_mcp_call_tool_sapl():
    result = await mcp.call_tool("consultar_materias_sapl_vereadores", arguments={"periodo_inicial": "01/03/2024", "periodo_final": "31/03/2024"})
    assert result is not None

from typing import Optional
from datetime import datetime
from zoneinfo import ZoneInfo
import os
import sys

# Garantir que a raiz do repositório esteja no PYTHONPATH ao executar via stdio
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from mcp.server.mcpserver import MCPServer

from mcp_server.services.portal_client import PortalClient
from mcp_server.services.obras_client import ObrasClient
from mcp_server.services.sapl_client import SaplClient

# Instǽncia principal do Servidor MCP usando o SDK oficial (MCP v2)
mcp = MCPServer("PortalTransparenciaMossoro")

portal_client = PortalClient()
obras_client = ObrasClient()
sapl_client = SaplClient()

# -----------------------------------------------------------------------------
# 1. MCP RESOURCES (Recursos Nativa do Protocolo MCP)
# -----------------------------------------------------------------------------

TEXTO_GLOSSARIO_ORCAMENTARIO = """# Glossário e Guia de Contexto Orçamentário - Mossoró/RN

1. Empenho: Reserva de dotação orçamentária para pagamento futuro.
2. Liquidação: Verificação do direito adquirido pelo credor após entrega/ateste do serviço.
3. Pagamento: Efetivo desembolso de recursos financeiros para a conta do fornecedor.

Principais fontes: IPTU, ISS, FPM, ICMS, FUNDEB.
"""

@mcp.resource("contexto://termos-orcamentarios")
def obter_recurso_termos_orcamentarios() -> str:
    """Recurso MCP que disponibiliza o glossário orçamentário oficial de Mossoró/RN."""
    return TEXTO_GLOSSARIO_ORCAMENTARIO

# -----------------------------------------------------------------------------
# 2. MCP TOOLS (Ferramentas Nativas do Protocolo MCP)
# -----------------------------------------------------------------------------

@mcp.tool()
async def consultar_receitas_municipais(
    exercicio: int,
    mes: Optional[int] = None,
    categoria: Optional[str] = None
) -> dict:
    """Consulta dados de arrecadação e receitas da Prefeitura de Mossoró/RN por ano, mês e categoria econômica."""
    receitas = await portal_client.fetch_receitas(exercicio=exercicio, mes=mes, categoria=categoria)
    return {"receitas": receitas}

@mcp.tool()
async def consultar_receita_detalhada(
    periodo_inicial: str,
    periodo_final: str,
    codigo_unidade: Optional[str] = None
) -> dict:
    """Consulta receita detalhada por código tributário com demonstrativo mensal de arrecadação."""
    itens = await portal_client.fetch_receita_detalhada(periodo_inicial, periodo_final, codigo_unidade)
    return {"receitas_detalhadas": itens}

@mcp.tool()
async def obter_analise_receita(
    periodo_inicial: str,
    periodo_final: str,
    codigo_unidade: Optional[str] = None
) -> dict:
    """Retorna relatório analítico de receita bruta, deduções legais (FUNDEB) e receita líquida municipal."""
    return await portal_client.fetch_receita_analise(periodo_inicial, periodo_final, codigo_unidade)

@mcp.tool()
async def obter_comparativo_receita_despesa(
    periodo_inicial: str,
    periodo_final: str,
    codigo_unidade: Optional[str] = None
) -> dict:
    """Compara receita arrecadada e despesa paga apurando o superávit ou déficit financeiro do período."""
    return await portal_client.fetch_comparativo_receita_despesa(periodo_inicial, periodo_final, codigo_unidade)

@mcp.tool()
async def consultar_empenhos_despesas(
    exercicio: int,
    credor_nome: Optional[str] = None,
    orgao: Optional[str] = None
) -> dict:
    """Consulta dados de empenhos, fornecedores e execução de despesas públicas em Mossoró/RN."""
    empenhos = await portal_client.fetch_empenhos(exercicio=exercicio, credor_nome=credor_nome, orgao=orgao)
    return {"empenhos": empenhos}

@mcp.tool()
async def obter_analise_despesa(
    periodo_inicial: str,
    periodo_final: str,
    codigo_unidade: Optional[str] = None
) -> dict:
    """Retorna relatório analítico de execução de despesas (Empenhado vs Liquidado vs Pago vs Restos a Pagar)."""
    return await portal_client.fetch_despesa_analise(periodo_inicial, periodo_final, codigo_unidade)

@mcp.tool()
async def obter_auditoria_despesa(
    periodo_inicial: str,
    periodo_final: str,
    codigo_unidade: Optional[str] = None
) -> dict:
    """Auditoria completa da despesa municipal identificando anomalias e pendências de liquidação/pagamento."""
    return await portal_client.fetch_despesa_auditoria(periodo_inicial, periodo_final, codigo_unidade)

@mcp.tool()
async def obter_maiores_credores(
    periodo_inicial: str,
    periodo_final: str,
    codigo_unidade: Optional[str] = None,
    quantidade: int = 10
) -> dict:
    """Retorna o ranking dos maiores credores e fornecedores por valor pago no período."""
    credores = await portal_client.fetch_maiores_credores(periodo_inicial, periodo_final, codigo_unidade, quantidade)
    return {"maiores_credores": credores}

@mcp.tool()
async def obter_despesa_por_funcao(
    periodo_inicial: str,
    periodo_final: str,
    codigo_unidade: Optional[str] = None
) -> dict:
    """Agrupa e soma as despesas municipais por função orçamentária (Saúde, Educação, Infraestrutura)."""
    grupos = await portal_client.fetch_despesa_por_funcao(periodo_inicial, periodo_final, codigo_unidade)
    return {"por_funcao": grupos}

@mcp.tool()
async def obter_despesa_por_secretaria(
    periodo_inicial: str,
    periodo_final: str,
    codigo_unidade: Optional[str] = None
) -> dict:
    """Agrupa e soma as despesas municipais por secretaria ou unidade gestora."""
    grupos = await portal_client.fetch_despesa_por_secretaria(periodo_inicial, periodo_final, codigo_unidade)
    return {"por_secretaria": grupos}

@mcp.tool()
async def listar_processos_licitatorios(
    exercicio: int,
    modalidade: Optional[str] = None,
    status: Optional[str] = None
) -> dict:
    """Lista processos licitatórios, editais e compras públicas da Prefeitura de Mossoró/RN."""
    licitacoes = await portal_client.fetch_licitacoes(exercicio=exercicio, modalidade=modalidade, status=status)
    return {"licitacoes": licitacoes}

@mcp.tool()
async def listar_contratos_municipais(
    periodo_inicial: str,
    periodo_final: str,
    codigo_unidade: Optional[str] = None,
    credor_nome: Optional[str] = None
) -> dict:
    """Consulta contratos administrativos, vigências, valores globais e aditivos celebrados pela prefeitura."""
    contratos = await portal_client.fetch_contratos(periodo_inicial, periodo_final, codigo_unidade, credor_nome)
    return {"contratos": contratos}

@mcp.tool()
async def listar_obras_publicas(
    status: Optional[str] = None,
    disponibilizacao: Optional[str] = None,
    termo: Optional[str] = None
) -> dict:
    """Consulta obras públicas municipais, status (Em execução, Concluída, Paralisada) e execução financeira."""
    return await obras_client.fetch_obras(status=status, disponibilizacao=disponibilizacao, termo=termo)

@mcp.tool()
async def consultar_materias_sapl_vereadores(
    periodo_inicial: str,
    periodo_final: str,
    tipo_materia: str = "TODOS"
) -> dict:
    """Consulta matérias legislativas (indicações, requerimentos, projetos) dos vereadores no SAPL da Câmara."""
    return await sapl_client.fetch_indicacoes_vereadores(periodo_inicial, periodo_final, tipo_materia)

@mcp.tool()
def obter_contexto_termos_orcamentarios() -> str:
    """Retorna um texto explicativo em Markdown contendo o glossário e normas orçamentárias de Mossoró/RN."""
    return TEXTO_GLOSSARIO_ORCAMENTARIO

@mcp.tool()
def obter_data_hora_atual() -> dict:
    """Retorna a data e hora atuais no fuso horário oficial do Brasil (America/Sao_Paulo, UTC-3)."""
    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))
    return {
        "data_hora_iso": agora.isoformat(),
        "data_formatada": agora.strftime("%d/%m/%Y"),
        "hora_formatada": agora.strftime("%H:%M:%S"),
        "ano": agora.year,
        "mes": agora.month,
        "dia": agora.day,
        "fuso_horario": "America/Sao_Paulo (UTC-3)"
    }

if __name__ == "__main__":
    # Inicializa o servidor MCP nativo via stdio
    mcp.run("stdio")

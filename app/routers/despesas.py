from typing import List, Optional
from fastapi import APIRouter, Query

from app.schemas.despesas_schema import (
    EmpenhoItemSchema,
    DespesaAnaliseSchema,
    DespesaAuditoriaSchema,
    MaiorCredorSchema,
    GrupoValorSchema,
)
from app.services.portal_client import PortalClient

router = APIRouter(prefix="/despesas", tags=["Despesas Municipais"])
portal_client = PortalClient()

@router.get(
    "/empenhos",
    response_model=List[EmpenhoItemSchema],
    operation_id="consultar_empenhos_despesas",
    summary="Consulta dados de empenhos, fornecedores e execução de despesas públicas da Prefeitura de Mossoró/RN"
)
async def consultar_empenhos(
    exercicio: int = Query(..., description="Ano do exercício orçamentário para consulta da despesa (ex: 2024)."),
    credor_nome: Optional[str] = Query(None, description="Nome ou Razão Social do fornecedor / credor para filtragem."),
    orgao: Optional[str] = Query(None, description="Nome ou parte da secretaria / órgão público contratante.")
) -> List[EmpenhoItemSchema]:
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta para listar empenhos específicos, fornecedores contratados, notas fiscais e valores empenhados/pagos.
    """
    return await portal_client.fetch_empenhos(exercicio=exercicio, credor_nome=credor_nome, orgao=orgao)

@router.get(
    "/analise",
    response_model=DespesaAnaliseSchema,
    operation_id="obter_analise_despesa",
    summary="Retorna relatório analítico de execução de despesas (Empenhado vs Liquidado vs Pago vs Restos a Pagar)"
)
async def obter_analise_despesa(
    periodo_inicial: str = Query(..., description="Mês e ano inicial no formato MM/AAAA (ex: 01/2024)."),
    periodo_final: str = Query(..., description="Mês e ano final no formato MM/AAAA (ex: 12/2024)."),
    codigo_unidade: Optional[str] = Query(None, description="Código do órgão ou None para todas.")
) -> DespesaAnaliseSchema:
    """
    **Uso do Agente de IA:**
    Chame para perguntas sobre quanto a prefeitura gastou no total, volume empenhado vs pago,
    restos a pagar ou visão resumida por área/secretaria.
    """
    return await portal_client.fetch_despesa_analise(periodo_inicial=periodo_inicial, periodo_final=periodo_final, codigo_unidade=codigo_unidade)

@router.get(
    "/auditoria",
    response_model=DespesaAuditoriaSchema,
    operation_id="obter_auditoria_despesa",
    summary="Auditoria completa da despesa municipal identificando anomalias, pendências de liquidação e maiores credores"
)
async def obter_auditoria_despesa(
    periodo_inicial: str = Query(..., description="Mês e ano inicial no formato MM/AAAA (ex: 01/2024)."),
    periodo_final: str = Query(..., description="Mês e ano final no formato MM/AAAA (ex: 12/2024)."),
    codigo_unidade: Optional[str] = Query(None, description="Código da unidade orçamentária ou None para todas.")
) -> DespesaAuditoriaSchema:
    """
    **Uso do Agente de IA:**
    Use quando perguntarem sobre auditoria, inconsistências, empenhos sem pagamento, pagamentos pendentes
    ou conferência analítica da execução orçamentária.
    """
    return await portal_client.fetch_despesa_auditoria(periodo_inicial=periodo_inicial, periodo_final=periodo_final, codigo_unidade=codigo_unidade)

@router.get(
    "/maiores-credores",
    response_model=List[MaiorCredorSchema],
    operation_id="obter_maiores_credores",
    summary="Retorna o ranking dos maiores credores e fornecedores por valor pago no período"
)
async def obter_maiores_credores(
    periodo_inicial: str = Query(..., description="Mês e ano inicial no formato MM/AAAA (ex: 01/2024)."),
    periodo_final: str = Query(..., description="Mês e ano final no formato MM/AAAA (ex: 12/2024)."),
    codigo_unidade: Optional[str] = Query(None, description="Código da unidade gestora ou None."),
    quantidade: int = Query(10, ge=1, le=50, description="Quantidade de fornecedores no ranking (default: 10).")
) -> List[MaiorCredorSchema]:
    """
    **Uso do Agente de IA:**
    Use para perguntas sobre quais empresas ou fornecedores mais receberam recursos da Prefeitura de Mossoró/RN.
    """
    return await portal_client.fetch_maiores_credores(periodo_inicial=periodo_inicial, periodo_final=periodo_final, codigo_unidade=codigo_unidade, quantidade=quantidade)

@router.get(
    "/por-funcao",
    response_model=List[GrupoValorSchema],
    operation_id="obter_despesa_por_funcao",
    summary="Agrupa e soma as despesas municipais por função orçamentária (Saúde, Educação, Infraestrutura, etc.)"
)
async def obter_despesa_por_funcao(
    periodo_inicial: str = Query(..., description="Mês e ano inicial no formato MM/AAAA (ex: 01/2024)."),
    periodo_final: str = Query(..., description="Mês e ano final no formato MM/AAAA (ex: 12/2024)."),
    codigo_unidade: Optional[str] = Query(None, description="Código do órgão ou None.")
) -> List[GrupoValorSchema]:
    """
    **Uso do Agente de IA:**
    Use para responder quanto foi gasto em áreas específicas como Saúde, Educação, Urbanismo ou Assistência Social.
    """
    return await portal_client.fetch_despesa_por_funcao(periodo_inicial=periodo_inicial, periodo_final=periodo_final, codigo_unidade=codigo_unidade)

@router.get(
    "/por-secretaria",
    response_model=List[GrupoValorSchema],
    operation_id="obter_despesa_por_secretaria",
    summary="Agrupa e soma as despesas municipais por secretaria ou unidade gestora"
)
async def obter_despesa_por_secretaria(
    periodo_inicial: str = Query(..., description="Mês e ano inicial no formato MM/AAAA (ex: 01/2024)."),
    periodo_final: str = Query(..., description="Mês e ano final no formato MM/AAAA (ex: 12/2024)."),
    codigo_unidade: Optional[str] = Query(None, description="Código do órgão ou None.")
) -> List[GrupoValorSchema]:
    """
    **Uso do Agente de IA:**
    Use para responder quanto cada secretaria municipal executou e pagou no período.
    """
    return await portal_client.fetch_despesa_por_secretaria(periodo_inicial=periodo_inicial, periodo_final=periodo_final, codigo_unidade=codigo_unidade)

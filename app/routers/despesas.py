from typing import List, Optional
from fastapi import APIRouter, Query
from app.schemas.despesas_schema import EmpenhoItemSchema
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
    credor_nome: Optional[str] = Query(None, description="Nome ou Razão Social do fornecedor / credor da prefeitura para filtragem (ex: Construtora, Hospitalar, Med)."),
    orgao: Optional[str] = Query(None, description="Nome ou parte da secretaria / órgão público contratante (ex: Secretaria Municipal de Saúde, Infraestrutura).")
) -> List[EmpenhoItemSchema]:
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta sempre que o usuário perguntar sobre gastos públicos, pagamentos a fornecedores,
    despesas empenhadas, credores contratados, valores liquidados ou execução financeira de secretarias da Prefeitura de Mossoró/RN.

    Retorna uma lista estruturada contendo o número do empenho, fornecedor (credor), órgão contratante, histórico do gasto, e valores empenhado, liquidado e pago.
    """
    return await portal_client.fetch_empenhos(exercicio=exercicio, credor_nome=credor_nome, orgao=orgao)

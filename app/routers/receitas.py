from typing import List, Optional
from fastapi import APIRouter, Query
from app.schemas.receitas_schema import ReceitaItemSchema
from app.services.portal_client import PortalClient

router = APIRouter(prefix="/receitas", tags=["Receitas Municipais"])
portal_client = PortalClient()

@router.get(
    "/consultar",
    response_model=List[ReceitaItemSchema],
    operation_id="consultar_receitas_municipais",
    summary="Consulta dados de arrecadação e receitas do município de Mossoró/RN"
)
async def consultar_receitas(
    exercicio: int = Query(..., description="Ano do exercício orçamentário para consulta (ex: 2024)."),
    mes: Optional[int] = Query(None, ge=1, le=12, description="Mês específico de arrecadação (1 a 12)."),
    categoria: Optional[str] = Query(None, description="Filtro por nome da receita ou categoria econômica (ex: IPTU, ISS, FPM, Receitas Correntes).")
) -> List[ReceitaItemSchema]:
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta sempre que o usuário solicitar dados orçamentários sobre entradas financeiras,
    arrecadação de impostos, repasses estaduais/federais recebidos ou receitas totais da Prefeitura de Mossoró/RN.

    Retorna uma lista de objetos detalhando a fonte da receita, categoria econômica, valor orçado/previsto e o valor efetivamente arrecadado em Reais.
    """
    return await portal_client.fetch_receitas(exercicio=exercicio, mes=mes, categoria=categoria)

from typing import Optional
from fastapi import APIRouter, Query

from app.schemas.obras_schema import ObrasResponseSchema
from app.services.obras_client import ObrasClient

router = APIRouter(prefix="/obras", tags=["Obras Públicas"])
obras_client = ObrasClient()

@router.get(
    "/listar",
    response_model=ObrasResponseSchema,
    operation_id="listar_obras_publicas",
    summary="Consulta obras públicas municipais, status (Em execução, Concluída, Paralisada) e execução financeira"
)
async def listar_obras(
    status: Optional[str] = Query(None, description="Filtro por status da obra (ex: Em execução, Concluída, Paralisada)."),
    disponibilizacao: Optional[str] = Query(None, description="Filtro por status de disponibilização (ex: ATIVO)."),
    termo: Optional[str] = Query(None, description="Busca por palavra-chave no objeto, bairro ou contratada.")
) -> ObrasResponseSchema:
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta sempre que o usuário perguntar sobre obras públicas em Mossoró/RN,
    construções de UBS/escolas, reformas de infraestrutura, obras paralisadas, valores contratados vs pagos e empresas executoras.
    """
    return await obras_client.fetch_obras(status=status, disponibilizacao=disponibilizacao, termo=termo)

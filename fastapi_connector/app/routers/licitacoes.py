from typing import List, Optional
from fastapi import APIRouter, Query
from app.schemas.licitacoes_schema import LicitacaoItemSchema
from app.services.portal_client import PortalClient

router = APIRouter(prefix="/licitacoes", tags=["Licitações e Contratos"])
portal_client = PortalClient()

@router.get(
    "/listar",
    response_model=List[LicitacaoItemSchema],
    operation_id="listar_processos_licitatorios",
    summary="Lista processos licitatórios, editais e compras públicas da Prefeitura de Mossoró/RN"
)
async def listar_licitacoes(
    exercicio: int = Query(..., description="Ano do exercício do processo licitatório (ex: 2024)."),
    modalidade: Optional[str] = Query(None, description="Modalidade da licitação (ex: Pregão Eletrônico, Concorrência, Dispensa de Licitação)."),
    status: Optional[str] = Query(None, description="Status ou situação do processo (ex: Em Andamento, Homologada, Cancelada, Deserta).")
) -> List[LicitacaoItemSchema]:
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta quando o usuário solicitar informações sobre licitações, editais de compras,
    concorrências públicas, dispensas de licitação ou processos de compra no município de Mossoró/RN.

    Retorna uma lista contendo o número do processo, modalidade, descrição do objeto, status, data de abertura e links para o edital.
    """
    return await portal_client.fetch_licitacoes(exercicio=exercicio, modalidade=modalidade, status=status)

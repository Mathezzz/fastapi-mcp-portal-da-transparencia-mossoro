from typing import List, Optional
from fastapi import APIRouter, Query

from app.schemas.contratos_schema import ContratoItemSchema
from app.services.portal_client import PortalClient

router = APIRouter(prefix="/contratos", tags=["Contratos Administrativos"])
portal_client = PortalClient()

@router.get(
    "/listar",
    response_model=List[ContratoItemSchema],
    operation_id="listar_contratos_municipais",
    summary="Consulta contratos administrativos, vigências, valores globais e aditivos celebrados pela prefeitura"
)
async def listar_contratos(
    periodo_inicial: str = Query(..., description="Período inicial no formato MM/AAAA ou DD/MM/AAAA (ex: 01/2024)."),
    periodo_final: str = Query(..., description="Período final no formato MM/AAAA ou DD/MM/AAAA (ex: 12/2024)."),
    codigo_unidade: Optional[str] = Query(None, description="Código da unidade contratante ou None."),
    credor_nome: Optional[str] = Query(None, description="Filtro opcional pelo nome/razão social da empresa contratada.")
) -> List[ContratoItemSchema]:
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta para responder perguntas sobre contratos firmados pela Prefeitura de Mossoró/RN,
    vigências de contratos, empresas contratadas, valores globais e aditivos.
    """
    return await portal_client.fetch_contratos(periodo_inicial=periodo_inicial, periodo_final=periodo_final, codigo_unidade=codigo_unidade, credor_nome=credor_nome)

from fastapi import APIRouter, Query

from app.schemas.sapl_schema import SaplResponseSchema
from app.services.sapl_client import SaplClient

router = APIRouter(prefix="/sapl", tags=["Câmara Municipal / SAPL"])
sapl_client = SaplClient()

@router.get(
    "/indicacoes-vereadores",
    response_model=SaplResponseSchema,
    operation_id="consultar_materias_sapl_vereadores",
    summary="Consulta matérias legislativas (indicações, requerimentos, projetos) dos vereadores no SAPL da Câmara Municipal"
)
async def consultar_indicacoes_vereadores(
    periodo_inicial: str = Query(..., description="Data inicial no formato DD/MM/AAAA (ex: 01/03/2024)."),
    periodo_final: str = Query(..., description="Data final no formato DD/MM/AAAA (ex: 31/03/2024)."),
    tipo_materia: str = Query("TODOS", description="Tipo da matéria para filtro (ex: IND - Indicação, REQ - Requerimento, PL - Projeto de Lei, TODOS).")
) -> SaplResponseSchema:
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta para responder a perguntas sobre a atuação dos vereadores de Mossoró/RN,
    indicações de obras/serviços públicos, requerimentos de audiências, projetos de lei apresentados e produção legislativa municipal.
    """
    return await sapl_client.fetch_indicacoes_vereadores(periodo_inicial=periodo_inicial, periodo_final=periodo_final, tipo_materia=tipo_materia)

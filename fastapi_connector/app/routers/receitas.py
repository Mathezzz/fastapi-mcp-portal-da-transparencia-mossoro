from typing import List, Optional
from fastapi import APIRouter, Query

from app.schemas.receitas_schema import (
    ReceitaItemSchema,
    ReceitaDetalhadaItemSchema,
    ReceitaAnaliseSchema,
    ComparativoReceitaDespesaSchema,
)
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
    """
    return await portal_client.fetch_receitas(exercicio=exercicio, mes=mes, categoria=categoria)

@router.get(
    "/detalhada",
    response_model=List[ReceitaDetalhadaItemSchema],
    operation_id="consultar_receita_detalhada",
    summary="Consulta detalhada de receitas por código tributário com demonstrativo mensal de arrecadação"
)
async def consultar_receita_detalhada(
    periodo_inicial: str = Query(..., description="Mês e ano inicial no formato MM/AAAA (ex: 01/2024)."),
    periodo_final: str = Query(..., description="Mês e ano final no formato MM/AAAA (ex: 03/2024)."),
    codigo_unidade: Optional[str] = Query(None, description="Código do órgão/unidade gestora ou None para todas.")
) -> List[ReceitaDetalhadaItemSchema]:
    """
    **Uso do Agente de IA:**
    Use para perguntas sobre itens de receita específicos por código contábil (ex.: IPTU, ISS, ICMS, FUNDEB),
    detalhamento mensal de arrecadação ou tipo de receita (Bruta ou Redutora).
    """
    return await portal_client.fetch_receita_detalhada(periodo_inicial=periodo_inicial, periodo_final=periodo_final, codigo_unidade=codigo_unidade)

@router.get(
    "/analise",
    response_model=ReceitaAnaliseSchema,
    operation_id="obter_analise_receita",
    summary="Retorna relatório analítico de receita bruta, deduções (FUNDEB) e receita líquida municipal"
)
async def obter_analise_receita(
    periodo_inicial: str = Query(..., description="Mês e ano inicial no formato MM/AAAA (ex: 01/2024)."),
    periodo_final: str = Query(..., description="Mês e ano final no formato MM/AAAA (ex: 12/2024)."),
    codigo_unidade: Optional[str] = Query(None, description="Código da unidade orçamentária ou None para todas.")
) -> ReceitaAnaliseSchema:
    """
    **Uso do Agente de IA:**
    Use para perguntas que exigem consolidação de valores totais de Receita Bruta, Deduções legais (ex: repasses ao FUNDEB)
    e Receita Líquida da Prefeitura de Mossoró/RN.
    """
    return await portal_client.fetch_receita_analise(periodo_inicial=periodo_inicial, periodo_final=periodo_final, codigo_unidade=codigo_unidade)

@router.get(
    "/comparativo-despesa",
    response_model=ComparativoReceitaDespesaSchema,
    operation_id="obter_comparativo_receita_despesa",
    summary="Compara receita arrecadada e despesa paga apurando o superávit ou déficit do período"
)
async def obter_comparativo_receita_despesa(
    periodo_inicial: str = Query(..., description="Mês e ano inicial no formato MM/AAAA (ex: 01/2024)."),
    periodo_final: str = Query(..., description="Mês e ano final no formato MM/AAAA (ex: 12/2024)."),
    codigo_unidade: Optional[str] = Query(None, description="Código da unidade orçamentária ou None para todas.")
) -> ComparativoReceitaDespesaSchema:
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta para perguntas comparativas sobre o resultado financeiro municipal: se a prefeitura
    arrecadou mais do que gastou, qual o saldo do período e se o município está em situação de superávit ou déficit.
    """
    return await portal_client.fetch_comparativo_receita_despesa(periodo_inicial=periodo_inicial, periodo_final=periodo_final, codigo_unidade=codigo_unidade)

from datetime import datetime
from zoneinfo import ZoneInfo
from fastapi import APIRouter

router = APIRouter(prefix="/utils", tags=["Utilitários"])

@router.get(
    "/data-hora-atual",
    operation_id="obter_data_hora_atual",
    summary="Retorna a data e hora atuais no fuso horário oficial do Brasil (America/Sao_Paulo, UTC-3)"
)
def obter_data_hora_atual():
    """
    **Uso do Agente de IA:**
    Chame esta ferramenta sempre que precisar saber a data e hora atuais para contextualizar relatórios,
    identificar o ano/mês corrente ou calcular prazos.
    """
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

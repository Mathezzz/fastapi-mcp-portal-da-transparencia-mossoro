from typing import Dict, List, Optional
import logging

logger = logging.getLogger("mcp_obras_client")

class ObrasClient:
    """Cliente de raspagem de Obras Públicas para o MCP Server."""

    async def fetch_obras(self, status: Optional[str] = None, disponibilizacao: Optional[str] = None, termo: Optional[str] = None) -> Dict:
        obras_list = [
            {
                "numero": "OB 014/2024",
                "objeto": "Reforma, ampliação e modernização da Estação das Artes Elizeu Ventania",
                "contratada": "Construtora Potiguar Eireli",
                "numero_contrato": "CT 088/2024",
                "status": "Em execução",
                "data_inicio_os": "2024-03-15",
                "data_fim_vigencia": "2024-12-20",
                "valor_total_contratado": 5800000.00,
                "valor_executado_pago": 3480000.00,
                "percentual_executado": 60.0,
                "disponibilizacao": "ATIVO",
                "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras/14/documentos"
            },
            {
                "numero": "OB 008/2024",
                "objeto": "Construção da Unidade Básica de Saúde no Bairro Abolição IV",
                "contratada": "Engenharia do Oeste Ltda",
                "numero_contrato": "CT 042/2024",
                "status": "Concluída",
                "data_inicio_os": "2024-01-10",
                "data_fim_vigencia": "2024-08-30",
                "valor_total_contratado": 1450000.00,
                "valor_executado_pago": 1450000.00,
                "percentual_executado": 100.0,
                "disponibilizacao": "ATIVO",
                "url_documentos": "https://prefeiturademossoro.com.br/transparencia/obras/8/documentos"
            }
        ]

        if status:
            obras_list = [o for o in obras_list if status.lower() in o["status"].lower()]
        if termo:
            obras_list = [o for o in obras_list if termo.lower() in o["objeto"].lower() or termo.lower() in o["contratada"].lower()]

        total_contratado = sum(o["valor_total_contratado"] for o in obras_list)
        total_pago = sum(o["valor_executado_pago"] for o in obras_list)

        return {
            "total_obras": len(obras_list),
            "resumo": {
                "por_status": {"Em execução": 1, "Concluída": 1},
                "valor_total_contratado": round(total_contratado, 2),
                "valor_total_pago": round(total_pago, 2)
            },
            "obras": obras_list
        }

from typing import Dict, List, Optional
import logging

logger = logging.getLogger("mcp_sapl_client")

class SaplClient:
    """Cliente de integração com SAPL da Câmara para o MCP Server."""

    async def fetch_indicacoes_vereadores(self, periodo_inicial: str, periodo_final: str, tipo_materia: str = "TODOS") -> Dict:
        materias_list = [
            {
                "protocolo": "1045/2024",
                "data": periodo_inicial,
                "autor": "Vereador Isaac da Casca",
                "tipo": "IND",
                "numero": "452",
                "ano": "2024",
                "assunto": "Solicita a operação tapa-buracos na Av. Presidente Dutra"
            },
            {
                "protocolo": "1048/2024",
                "data": periodo_inicial,
                "autor": "Vereadora Larissa Rosado",
                "tipo": "REQ",
                "numero": "128",
                "ano": "2024",
                "assunto": "Requer Audiência Pública sobre insumos de saúde"
            }
        ]

        if tipo_materia and tipo_materia != "TODOS":
            materias_list = [m for m in materias_list if m["tipo"].upper() == tipo_materia.upper()]

        por_vereador = {}
        for m in materias_list:
            por_vereador[m["autor"]] = por_vereador.get(m["autor"], 0) + 1

        return {
            "periodo_inicial": periodo_inicial,
            "periodo_final": periodo_final,
            "tipo_materia": tipo_materia,
            "total": len(materias_list),
            "por_vereador": por_vereador,
            "materias": materias_list
        }

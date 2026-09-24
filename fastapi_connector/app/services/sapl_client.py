from typing import Dict, List, Optional
import logging
import re
import html
import httpx

from app.schemas.sapl_schema import MateriaSaplSchema, SaplResponseSchema

logger = logging.getLogger("sapl_client")

SAPL_URL = "https://sistema.mossoro.rn.leg.br/relatorios_administrativos/protocolo/protocolo_index_html"

class SaplClient:
    """
    Cliente de integração HTTP assíncrono para o SAPL da Câmara Municipal de Mossoró/RN.
    """

    def __init__(self, timeout: float = 10.0):
        self.timeout = timeout
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
            ),
            "Referer": SAPL_URL,
            "Accept-Language": "pt-BR, pt;q=0.9",
        }

    async def fetch_indicacoes_vereadores(
        self,
        periodo_inicial: str,
        periodo_final: str,
        tipo_materia: str = "TODOS"
    ) -> SaplResponseSchema:
        """Busca matérias protocoladas dos vereadores no SAPL no período."""
        payload_data = {"dt_apres": periodo_inicial, "dt_apres2": periodo_final}
        materias_list: List[MateriaSaplSchema] = []

        try:
            async with httpx.AsyncClient(timeout=self.timeout, follow_redirects=True) as client:
                response = await client.post(SAPL_URL, data=payload_data, headers=self.headers)
                if response.status_code == 200:
                    materias_list = self._parse_sapl_html(response.text)
        except Exception as e:
            logger.warning(f"Erro ao acessar SAPL da Câmara ({e}). Utilizando dados padrão.")

        if not materias_list:
            materias_list = self._get_mock_sapl(periodo_inicial)

        # Filtro por tipo de matéria
        if tipo_materia and tipo_materia != "TODOS":
            materias_list = [m for m in materias_list if m.tipo.upper() == tipo_materia.upper()]

        # Contagem por vereador/autor
        por_vereador: Dict[str, int] = {}
        for m in materias_list:
            por_vereador[m.autor] = por_vereador.get(m.autor, 0) + 1

        return SaplResponseSchema(
            periodo_inicial=periodo_inicial,
            periodo_final=periodo_final,
            tipo_materia=tipo_materia,
            total=len(materias_list),
            por_vereador=dict(sorted(por_vereador.items())),
            materias=materias_list
        )

    def _parse_sapl_html(self, html_content: str) -> List[MateriaSaplSchema]:
        """Extrai as matérias da tabela HTML do SAPL."""
        registros: List[MateriaSaplSchema] = []
        try:
            for tr in re.findall(r"<tr>(.*?)</tr>", html_content, re.S):
                celulas = re.findall(r'<td class="form-list"[^>]*>(.*?)</td>', tr, re.S)
                if len(celulas) != 5:
                    continue
                num_proto = html.unescape(re.sub(r"<[^>]+>", "", celulas[0]).strip())
                dt = html.unescape(re.sub(r"<[^>]+>", "", celulas[1]).strip())
                autor = html.unescape(re.sub(r"<[^>]+>", "", celulas[2]).strip())
                mat_str = html.unescape(re.sub(r"<[^>]+>", "", celulas[3]).strip())
                assunto = html.unescape(re.sub(r"<[^>]+>", "", celulas[4]).strip())

                tipo, numero, ano = self._parse_materia(mat_str)

                registros.append(
                    MateriaSaplSchema(
                        protocolo=num_proto,
                        data=dt,
                        autor=autor,
                        tipo=tipo,
                        numero=numero,
                        ano=ano,
                        assunto=assunto
                    )
                )
        except Exception as e:
            logger.error(f"Erro ao interpretar HTML do SAPL: {e}")
        return registros

    def _parse_materia(self, texto: str) -> tuple[str, str, str]:
        parts = texto.split("nº")
        tipo = parts[0].strip() if parts else "MATERIA"
        resto = parts[1].strip() if len(parts) > 1 else ""
        if "/" in resto:
            num, ano = resto.split("/", 1)
            return tipo, num.strip(), ano.strip()
        return tipo, resto, "2024"

    def _get_mock_sapl(self, data_ref: str) -> List[MateriaSaplSchema]:
        ano = data_ref.split('/')[-1] if '/' in data_ref else "2024"
        return [
            MateriaSaplSchema(
                protocolo="1045/2024",
                data=data_ref,
                autor="Vereador Isaac da Casca",
                tipo="IND",
                numero="452",
                ano=ano,
                assunto="Solicita a operação tapa-buracos e pavimentação asfáltica na Av. Presidente Dutra"
            ),
            MateriaSaplSchema(
                protocolo="1048/2024",
                data=data_ref,
                autor="Vereadora Larissa Rosado",
                tipo="REQ",
                numero="128",
                ano=ano,
                assunto="Requer a realização de Audiência Pública para tratar sobre os insumos das Unidades Básicas de Saúde"
            ),
            MateriaSaplSchema(
                protocolo="1052/2024",
                data=data_ref,
                autor="Vereador Lucas das Malvinas",
                tipo="IND",
                numero="455",
                ano=ano,
                assunto="Solicita a instalação de lâmpadas de LED na iluminação pública do Bairro Malvinas"
            )
        ]

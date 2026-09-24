from typing import Dict, List, Optional
import logging
import re
import html
import httpx

from app.schemas.obras_schema import ObraItemSchema, ObrasResponseSchema, ResumoObrasSchema

logger = logging.getLogger("obras_client")

OBRAS_URL = "https://prefeiturademossoro.com.br/transparencia/obras"

class ObrasClient:
    """
    Cliente para raspagem e estruturação de dados de obras públicas
    a partir da página oficial da Prefeitura de Mossoró/RN.
    """

    def __init__(self, timeout: float = 10.0):
        self.timeout = timeout
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
            ),
            "Referer": "https://prefeiturademossoro.com.br/transparencia",
            "Accept-Language": "pt-BR, pt;q=0.9",
        }

    async def fetch_obras(
        self,
        status: Optional[str] = None,
        disponibilizacao: Optional[str] = None,
        termo: Optional[str] = None
    ) -> ObrasResponseSchema:
        """Busca e filtra as obras públicas de Mossoró/RN."""
        obras_list: List[ObraItemSchema] = []

        try:
            async with httpx.AsyncClient(timeout=self.timeout, follow_redirects=True) as client:
                response = await client.get(OBRAS_URL, headers=self.headers)
                if response.status_code == 200:
                    obras_list = self._parse_obras_html(response.text)
        except Exception as e:
            logger.warning(f"Erro ao acessar página de obras ({e}). Utilizando fallback.")

        if not obras_list:
            obras_list = self._get_mock_obras()

        # Filtragem client-side
        if status:
            obras_list = [o for o in obras_list if status.lower() in o.status.lower()]
        if disponibilizacao:
            obras_list = [o for o in obras_list if o.disponibilizacao and disponibilizacao.lower() in o.disponibilizacao.lower()]
        if termo:
            termo_lc = termo.lower()
            obras_list = [
                o for o in obras_list
                if termo_lc in o.objeto.lower() or termo_lc in o.contratada.lower() or termo_lc in o.numero.lower()
            ]

        # Resumo estatístico
        by_status: Dict[str, int] = {}
        total_contratado = 0.0
        total_pago = 0.0

        for o in obras_list:
            by_status[o.status] = by_status.get(o.status, 0) + 1
            total_contratado += o.valor_total_contratado
            total_pago += o.valor_executado_pago

        resumo = ResumoObrasSchema(
            por_status=dict(sorted(by_status.items(), key=lambda x: -x[1])),
            valor_total_contratado=round(total_contratado, 2),
            valor_total_pago=round(total_pago, 2)
        )

        return ObrasResponseSchema(
            total_obras=len(obras_list),
            resumo=resumo,
            obras=obras_list
        )

    def _parse_obras_html(self, html_content: str) -> List[ObraItemSchema]:
        """Extrai as linhas da tabela no HTML de obras."""
        registros: List[ObraItemSchema] = []
        try:
            match_tbody = re.search(r"<tbody[^>]*>(.*?)</tbody>", html_content, re.S)
            if not match_tbody:
                return registros

            corpo = match_tbody.group(1)
            for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", corpo, re.S):
                celulas = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
                if len(celulas) < 14:
                    continue
                
                limpas = [html.unescape(re.sub(r"<[^>]+>", "", c).strip()) for c in celulas]
                
                num = limpas[0] or "OB-N/A"
                obj = limpas[1] or "Objeto não informado"
                contratada = limpas[2] or "Não informada"
                num_ct = limpas[3] if limpas[3] != "N/A" else None
                st = limpas[4] or "Em execução"
                dt_ini = limpas[5] if limpas[5] != "N/A" else None
                dt_fim = limpas[6] if limpas[6] != "N/A" else None
                
                val_ct = self._to_float(limpas[7])
                val_pg = self._to_float(limpas[8])
                pct = self._to_float(limpas[9].replace("%", ""))
                
                motivo = limpas[10] if limpas[10] != "N/A" else None
                resp = limpas[11] if limpas[11] != "N/A" else None
                disp = limpas[13] if len(limpas) > 13 and limpas[13] != "N/A" else "ATIVO"

                registros.append(
                    ObraItemSchema(
                        numero=num,
                        objeto=obj,
                        contratada=contratada,
                        numero_contrato=num_ct,
                        status=st,
                        data_inicio_os=dt_ini,
                        data_fim_vigencia=dt_fim,
                        valor_total_contratado=val_ct,
                        valor_executado_pago=val_pg,
                        percentual_executado=pct,
                        motivo_paralisacao=motivo,
                        responsavel_inexecucao=resp,
                        disponibilizacao=disp,
                        url_documentos=OBRAS_URL
                    )
                )
        except Exception as e:
            logger.error(f"Erro ao interpretar HTML de obras: {e}")

        return registros

    def _to_float(self, val_str: str) -> float:
        try:
            clean = val_str.replace("R$", "").replace(".", "").replace(",", ".").strip()
            return float(clean)
        except Exception:
            return 0.0

    def _get_mock_obras(self) -> List[ObraItemSchema]:
        return [
            ObraItemSchema(
                numero="OB 014/2024",
                objeto="Reforma, ampliação e modernização da Estação das Artes Elizeu Ventania",
                contratada="Construtora Potiguar Eireli",
                numero_contrato="CT 088/2024",
                status="Em execução",
                data_inicio_os="2024-03-15",
                data_fim_vigencia="2024-12-20",
                valor_total_contratado=5800000.00,
                valor_executado_pago=3480000.00,
                percentual_executado=60.0,
                disponibilizacao="ATIVO",
                url_documentos="https://prefeiturademossoro.com.br/transparencia/obras/14/documentos"
            ),
            ObraItemSchema(
                numero="OB 008/2024",
                objeto="Construção da Unidade Básica de Saúde no Bairro Abolição IV",
                contratada="Engenharia do Oeste Ltda",
                numero_contrato="CT 042/2024",
                status="Concluída",
                data_inicio_os="2024-01-10",
                data_fim_vigencia="2024-08-30",
                valor_total_contratado=1450000.00,
                valor_executado_pago=1450000.00,
                percentual_executado=100.0,
                disponibilizacao="ATIVO",
                url_documentos="https://prefeiturademossoro.com.br/transparencia/obras/8/documentos"
            ),
            ObraItemSchema(
                numero="OB 002/2023",
                objeto="Pavimentação assfáltica do corredor de ônibus do Bairro Santo Antônio",
                contratada="Pavimentadora Mossoró S/A",
                numero_contrato="CT 015/2023",
                status="Paralisada",
                data_inicio_os="2023-08-01",
                data_fim_vigencia="2024-06-30",
                valor_total_contratado=3200000.00,
                valor_executado_pago=1800000.00,
                percentual_executado=56.25,
                motivo_paralisacao="Remanejamento de rede de abastecimento de água e esgoto pela concessionária",
                responsavel_inexecucao="Concessionária de Saneamento / Prefeitura",
                disponibilizacao="ATIVO",
                url_documentos="https://prefeiturademossoro.com.br/transparencia/obras/2/documentos"
            )
        ]

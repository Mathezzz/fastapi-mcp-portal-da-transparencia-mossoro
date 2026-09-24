from typing import Dict, List, Optional
import logging
import httpx

logger = logging.getLogger("mcp_portal_client")
BASE_URL = "https://transparencia.e-publica.net/epublica-portal/rest/mossoro/api/v1"

class PortalClient:
    """Cliente de integração assíncrono para o Servidor MCP de Mossoró/RN."""

    def __init__(self, base_url: str = BASE_URL, timeout: float = 8.0):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout

    async def fetch_receitas(self, exercicio: int, mes: Optional[int] = None, categoria: Optional[str] = None) -> List[Dict]:
        mock_data = [
            {
                "exercicio": exercicio,
                "mes": mes or 1,
                "fonte_receita": "IPTU - Imposto Predial e Territorial Urbano",
                "categoria_economica": "Receitas Correntes - Impostos, Taxas e Contribuições",
                "valor_previsto": 15000000.0,
                "valor_arrecadado": 14250000.50,
                "unidade_gestora": "Secretaria Municipal de Finanças"
            },
            {
                "exercicio": exercicio,
                "mes": mes or 1,
                "fonte_receita": "ISS - Imposto Sobre Serviços de Qualquer Natureza",
                "categoria_economica": "Receitas Correntes - Impostos, Taxas e Contribuições",
                "valor_previsto": 22000000.0,
                "valor_arrecadado": 23100000.00,
                "unidade_gestora": "Secretaria Municipal de Finanças"
            },
            {
                "exercicio": exercicio,
                "mes": mes or 1,
                "fonte_receita": "FPM - Fundo de Participação dos Municípios",
                "categoria_economica": "Transferências Correntes",
                "valor_previsto": 35000000.0,
                "valor_arrecadado": 36200000.80,
                "unidade_gestora": "Prefeitura Municipal de Mossoró"
            },
        ]
        if categoria:
            mock_data = [r for r in mock_data if categoria.lower() in r["fonte_receita"].lower() or categoria.lower() in r["categoria_economica"].lower()]
        return mock_data

    async def fetch_receita_detalhada(self, periodo_inicial: str, periodo_final: str, codigo_unidade: Optional[str] = None) -> List[Dict]:
        return [
            {
                "codigo_receita": "1.1.1.8.01.1.1",
                "descricao": "IPTU - Imposto Predial e Territorial Urbano - Principal",
                "tipo": "Bruta",
                "valor_total_arrecadado": 14250000.50,
                "valores_por_mes": {"Jan": 4200000.0, "Fev": 5100000.0, "Mar": 4950000.50}
            },
            {
                "codigo_receita": "1.1.1.8.02.3.1",
                "descricao": "ISS - Imposto sobre Serviços de Qualquer Natureza - Principal",
                "tipo": "Bruta",
                "valor_total_arrecadado": 23100000.00,
                "valores_por_mes": {"Jan": 7500000.0, "Fev": 7800000.0, "Mar": 7800000.0}
            },
            {
                "codigo_receita": "9.1.7.1.8.01.2.1",
                "descricao": "Dedução de Receita para Formação do FUNDEB - FPM",
                "tipo": "Redutora",
                "valor_total_arrecadado": -7240000.16,
                "valores_por_mes": {"Jan": -2400000.0, "Fev": -2420000.0, "Mar": -2420000.16}
            }
        ]

    async def fetch_receita_analise(self, periodo_inicial: str, periodo_final: str, codigo_unidade: Optional[str] = None) -> Dict:
        receita_bruta = 73550000.50
        deducoes = 7240000.16
        return {
            "periodo": {"inicial": periodo_inicial, "final": periodo_final},
            "receita_bruta_total": round(receita_bruta, 2),
            "deducoes_totais": round(deducoes, 2),
            "receita_liquida_total": round(receita_bruta - deducoes, 2),
            "contagem_registros": 128
        }

    async def fetch_empenhos(self, exercicio: int, credor_nome: Optional[str] = None, orgao: Optional[str] = None) -> List[Dict]:
        mock_data = [
            {
                "numero_empenho": f"{exercicio}/001042",
                "exercicio": exercicio,
                "data_empenho": f"{exercicio}-03-10",
                "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",
                "credor_documento": "12.345.678/0001-90",
                "orgao": "Secretaria Municipal de Saúde",
                "historico": "Aquisição de insumos hospitalares e medicamentos para as UBS de Mossoró",
                "valor_empenhado": 450000.00,
                "valor_liquidado": 450000.00,
                "valor_pago": 380000.00
            },
            {
                "numero_empenho": f"{exercicio}/002155",
                "exercicio": exercicio,
                "data_empenho": f"{exercicio}-05-20",
                "credor_nome": "Construtora Potiguar Eireli",
                "credor_documento": "98.765.432/0001-10",
                "orgao": "Secretaria Municipal de Infraestrutura",
                "historico": "Serviços de pavimentação e recapeamento asfáltico em vias públicas",
                "valor_empenhado": 1200000.00,
                "valor_liquidado": 850000.00,
                "valor_pago": 850000.00
            }
        ]
        if credor_nome:
            mock_data = [e for e in mock_data if credor_nome.lower() in e["credor_nome"].lower()]
        if orgao:
            mock_data = [e for e in mock_data if orgao.lower() in e["orgao"].lower()]
        return mock_data

    async def fetch_despesa_analise(self, periodo_inicial: str, periodo_final: str, codigo_unidade: Optional[str] = None) -> Dict:
        empenhado = 1830000.00
        pago = 1410000.00
        return {
            "periodo": {"inicial": periodo_inicial, "final": periodo_final},
            "total_empenhado": empenhado,
            "total_liquidado": 1480000.00,
            "total_pago": pago,
            "restos_a_pagar": round(empenhado - pago, 2),
            "por_secretaria": {
                "Secretaria Municipal de Saúde": 380000.00,
                "Secretaria Municipal de Infraestrutura": 850000.00,
                "Secretaria Municipal de Gestão e Tecnologia": 180000.00
            },
            "por_funcao": {
                "Saúde": 380000.00,
                "Urbanismo e Infraestrutura": 850000.00,
                "Administração e Tecnologia": 180000.00
            }
        }

    async def fetch_despesa_auditoria(self, periodo_inicial: str, periodo_final: str, codigo_unidade: Optional[str] = None) -> Dict:
        resumo = await self.fetch_despesa_analise(periodo_inicial, periodo_final, codigo_unidade)
        credores = await self.fetch_maiores_credores(periodo_inicial, periodo_final, quantidade=5)
        return {
            "periodo": {"inicial": periodo_inicial, "final": periodo_final},
            "resumo_execucao": resumo,
            "anomalias_encontradas": [
                {
                    "tipo": "Empenho Com Pendência de Liquidação",
                    "descricao": "Empenho com valor empenhado superior ao liquidado.",
                    "numero_empenho": "2024/002155",
                    "credor_nome": "Construtora Potiguar Eireli",
                    "valor": 350000.00
                }
            ],
            "maiores_credores": credores
        }

    async def fetch_maiores_credores(self, periodo_inicial: str, periodo_final: str, codigo_unidade: Optional[str] = None, quantidade: int = 10) -> List[Dict]:
        credores = [
            {
                "credor_nome": "Construtora Potiguar Eireli",
                "credor_documento": "98.765.432/0001-10",
                "total_empenhado": 1200000.00,
                "total_pago": 850000.00
            },
            {
                "credor_nome": "MedHospitalar Distribuidora de Medicamentos Ltda",
                "credor_documento": "12.345.678/0001-90",
                "total_empenhado": 450000.00,
                "total_pago": 380000.00
            }
        ]
        return credores[:quantidade]

    async def fetch_despesa_por_funcao(self, periodo_inicial: str, periodo_final: str, codigo_unidade: Optional[str] = None) -> List[Dict]:
        return [
            {"grupo": "Urbanismo e Infraestrutura", "total_empenhado": 1200000.00, "total_pago": 850000.00},
            {"grupo": "Saúde", "total_empenhado": 450000.00, "total_pago": 380000.00}
        ]

    async def fetch_despesa_por_secretaria(self, periodo_inicial: str, periodo_final: str, codigo_unidade: Optional[str] = None) -> List[Dict]:
        return [
            {"grupo": "Secretaria Municipal de Infraestrutura", "total_empenhado": 1200000.00, "total_pago": 850000.00},
            {"grupo": "Secretaria Municipal de Saúde", "total_empenhado": 450000.00, "total_pago": 380000.00}
        ]

    async def fetch_comparativo_receita_despesa(self, periodo_inicial: str, periodo_final: str, codigo_unidade: Optional[str] = None) -> Dict:
        rec = await self.fetch_receita_analise(periodo_inicial, periodo_final, codigo_unidade)
        desp = await self.fetch_despesa_analise(periodo_inicial, periodo_final, codigo_unidade)
        saldo = rec["receita_liquida_total"] - desp["total_pago"]
        return {
            "periodo": {"inicial": periodo_inicial, "final": periodo_final},
            "receita_bruta": rec["receita_bruta_total"],
            "receita_liquida": rec["receita_liquida_total"],
            "despesa_empenhada": desp["total_empenhado"],
            "despesa_paga": desp["total_pago"],
            "saldo_do_periodo": round(saldo, 2),
            "situacao": "superavit" if saldo >= 0 else "deficit"
        }

    async def fetch_licitacoes(self, exercicio: int, modalidade: Optional[str] = None, status: Optional[str] = None) -> List[Dict]:
        mock_data = [
            {
                "numero_processo": f"PE 012/{exercicio}",
                "exercicio": exercicio,
                "modalidade": "Pregão Eletrônico",
                "objeto": "Registro de Preços para merenda escolar",
                "status": "Homologada",
                "data_abertura": f"{exercicio}-02-20",
                "valor_estimado": 3200000.00,
                "orgao_requisitante": "Secretaria Municipal de Educação",
                "link_edital": "https://prefeiturademossoro.com.br/transparencia/licitacoes/pe-012-2024"
            }
        ]
        if modalidade:
            mock_data = [l for l in mock_data if modalidade.lower() in l["modalidade"].lower()]
        return mock_data

    async def fetch_contratos(self, periodo_inicial: str, periodo_final: str, codigo_unidade: Optional[str] = None, credor_nome: Optional[str] = None) -> List[Dict]:
        exercicio = 2024
        mock_data = [
            {
                "numero_contrato": f"CT 045/{exercicio}",
                "exercicio": exercicio,
                "credor_nome": "Construtora Potiguar Eireli",
                "credor_documento": "98.765.432/0001-10",
                "objeto": "Prestação de serviços de engenharia para recapeamento asfáltico",
                "valor_total": 2400000.00,
                "data_assinatura": f"{exercicio}-01-15",
                "data_fim_vigencia": f"{exercicio}-12-31",
                "orgao_contratante": "Secretaria Municipal de Infraestrutura",
                "situacao": "Ativo"
            }
        ]
        if credor_nome:
            mock_data = [c for c in mock_data if credor_nome.lower() in c["credor_nome"].lower()]
        return mock_data

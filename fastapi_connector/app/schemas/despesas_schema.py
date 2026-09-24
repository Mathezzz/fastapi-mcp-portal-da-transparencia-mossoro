from typing import Dict, List, Optional
from pydantic import BaseModel, Field

class EmpenhoItemSchema(BaseModel):
    numero_empenho: str = Field(..., description="Número identificador do empenho orçamentário (ex: 2024/000123)")
    exercicio: int = Field(..., description="Ano de exercício orçamentário da despesa")
    data_empenho: Optional[str] = Field(None, description="Data de emissão do empenho (Formato: YYYY-MM-DD)")
    credor_nome: str = Field(..., description="Nome ou Razão Social do fornecedor / credor contratado")
    credor_documento: Optional[str] = Field(None, description="CPF ou CNPJ (mascarado ou formatado) do credor")
    orgao: str = Field(..., description="Secretaria ou órgão municipal responsável pela contratação (ex: Secretaria Municipal de Saúde)")
    historico: Optional[str] = Field(None, description="Descrição resumida do objeto ou finalidade da despesa empenhada")
    valor_empenhado: float = Field(..., description="Valor total empenhado (reservado) em Reais (R$)")
    valor_liquidado: float = Field(0.0, description="Valor que já foi liquidado (serviço/produto entregue e atestado) em Reais (R$)")
    valor_pago: float = Field(0.0, description="Valor efetivamente pago ao credor em Reais (R$)")

class MaiorCredorSchema(BaseModel):
    credor_nome: str = Field(..., description="Nome ou Razão Social do credor/fornecedor")
    credor_documento: Optional[str] = Field(None, description="CPF ou CNPJ do credor")
    total_empenhado: float = Field(..., description="Total empenhado para este credor em Reais (R$)")
    total_pago: float = Field(..., description="Total efetivamente pago a este credor em Reais (R$)")

class DespesaAnaliseSchema(BaseModel):
    periodo: Dict[str, str] = Field(..., description="Período consultado (inicial e final em MM/AAAA)")
    total_empenhado: float = Field(..., description="Total geral empenhado no período em Reais (R$)")
    total_liquidado: float = Field(..., description="Total geral liquidado no período em Reais (R$)")
    total_pago: float = Field(..., description="Total geral pago no período em Reais (R$)")
    restos_a_pagar: float = Field(..., description="Saldo pendente de pagamento (Empenhado - Pago) em Reais (R$)")
    por_secretaria: Dict[str, float] = Field(default_factory=dict, description="Soma de gastos pagos agrupados por secretaria")
    por_funcao: Dict[str, float] = Field(default_factory=dict, description="Soma de gastos pagos agrupados por função orçamentária")

class AnomaliaDespesaSchema(BaseModel):
    tipo: str = Field(..., description="Categoria da anomalia identificada (ex: Pagamento Sem Liquidação, Empenho Sem Pagamento, Empenho Duplicado)")
    descricao: str = Field(..., description="Detalhamento da incoerência encontrada para auditoria")
    numero_empenho: Optional[str] = Field(None, description="Empenho associado à anomalia")
    credor_nome: Optional[str] = Field(None, description="Credor associado à anomalia")
    valor: float = Field(0.0, description="Valor financeiro sob auditoria")

class DespesaAuditoriaSchema(BaseModel):
    periodo: Dict[str, str] = Field(..., description="Período auditado (MM/AAAA)")
    resumo_execucao: DespesaAnaliseSchema = Field(..., description="Resumo da execução orçamentária")
    anomalias_encontradas: List[AnomaliaDespesaSchema] = Field(default_factory=list, description="Lista de inconsistências ou pontos de ateno na auditoria")
    maiores_credores: List[MaiorCredorSchema] = Field(default_factory=list, description="Top credores/fornecedores no período")

class GrupoValorSchema(BaseModel):
    grupo: str = Field(..., description="Nome do grupo ou categoria (função ou secretaria)")
    total_empenhado: float = Field(..., description="Total empenhado em Reais (R$)")
    total_pago: float = Field(..., description="Total pago em Reais (R$)")

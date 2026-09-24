from typing import Optional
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

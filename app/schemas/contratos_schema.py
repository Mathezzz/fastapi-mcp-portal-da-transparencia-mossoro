from typing import Optional
from pydantic import BaseModel, Field

class ContratoItemSchema(BaseModel):
    numero_contrato: str = Field(..., description="Número identificador do contrato (ex: CT 089/2024)")
    exercicio: int = Field(..., description="Ano de assinatura ou vigência do contrato")
    credor_nome: str = Field(..., description="Razão Social ou Nome do contratado / fornecedor")
    credor_documento: Optional[str] = Field(None, description="CNPJ ou CPF do contratado")
    objeto: str = Field(..., description="Descrição detalhada do objeto contratual")
    valor_total: float = Field(..., description="Valor total contratado em Reais (R$)")
    data_assinatura: Optional[str] = Field(None, description="Data de assinatura do contrato (YYYY-MM-DD)")
    data_fim_vigencia: Optional[str] = Field(None, description="Data de término da vigência do contrato (YYYY-MM-DD)")
    orgao_contratante: Optional[str] = Field(None, description="Secretaria ou órgão municipal contratante")
    situacao: str = Field("Ativo", description="Situação do contrato (ex: Ativo, Encerrado, Rescindido)")

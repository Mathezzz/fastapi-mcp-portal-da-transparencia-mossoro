from typing import Optional
from pydantic import BaseModel, Field

class LicitacaoItemSchema(BaseModel):
    numero_processo: str = Field(..., description="Número identificador do processo licitatório (ex: PL 045/2024)")
    exercicio: int = Field(..., description="Ano do exercício da licitação")
    modalidade: str = Field(..., description="Modalidade da licitação (ex: Pregão Eletrônico, Concorrência, Dispensa, Inexigibilidade)")
    objeto: str = Field(..., description="Descrição completa do objeto da licitação ou contratação")
    status: str = Field(..., description="Status atual do processo licitatório (ex: Em Andamento, Homologada, Deserta, Cancelada)")
    data_abertura: Optional[str] = Field(None, description="Data da sessão pública de abertura das propostas (Formato: YYYY-MM-DD)")
    valor_estimado: float = Field(0.0, description="Valor total estimado do processo licitatório em Reais (R$)")
    orgao_requisitante: Optional[str] = Field(None, description="Secretaria ou órgão municipal demandante")
    link_edital: Optional[str] = Field(None, description="URL direta para download do edital ou documentação oficial")

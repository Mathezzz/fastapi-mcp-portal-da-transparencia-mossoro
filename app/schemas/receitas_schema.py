from typing import Optional
from pydantic import BaseModel, Field

class ReceitaItemSchema(BaseModel):
    exercicio: int = Field(..., description="Ano de exercício orçamentário da receita (ex: 2024)")
    mes: Optional[int] = Field(None, description="Mês de apuração/arrecadação (1 a 12)")
    fonte_receita: str = Field(..., description="Nome da fonte, classificação ou natureza da receita (ex: IPTU, ISS, FPM)")
    categoria_economica: Optional[str] = Field(None, description="Categoria econômica da receita (ex: Receitas Correntes, Receitas de Capitais)")
    valor_previsto: float = Field(0.0, description="Valor orçado/previsto para a receita em Reais (R$)")
    valor_arrecadado: float = Field(..., description="Valor total efetivamente arrecadado no período em Reais (R$)")
    unidade_gestora: Optional[str] = Field("Prefeitura Municipal de Mossoró", description="Órgão ou unidade gestora responsável")

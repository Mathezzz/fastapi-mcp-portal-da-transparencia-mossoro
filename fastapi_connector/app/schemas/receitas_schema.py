from typing import Dict, List, Optional
from pydantic import BaseModel, Field

class ReceitaItemSchema(BaseModel):
    exercicio: int = Field(..., description="Ano de exercício orçamentário da receita (ex: 2024)")
    mes: Optional[int] = Field(None, description="Mês de apuração/arrecadação (1 a 12)")
    fonte_receita: str = Field(..., description="Nome da fonte, classificação ou natureza da receita (ex: IPTU, ISS, FPM)")
    categoria_economica: Optional[str] = Field(None, description="Categoria econômica da receita (ex: Receitas Correntes, Receitas de Capitais)")
    valor_previsto: float = Field(0.0, description="Valor orçado/previsto para a receita em Reais (R$)")
    valor_arrecadado: float = Field(..., description="Valor total efetivamente arrecadado no período em Reais (R$)")
    unidade_gestora: Optional[str] = Field("Prefeitura Municipal de Mossoró", description="Órgão ou unidade gestora responsável")

class ReceitaDetalhadaItemSchema(BaseModel):
    codigo_receita: str = Field(..., description="Código oficial da receita orçamentária (ex: 1.1.1.8.01.1.1)")
    descricao: str = Field(..., description="Descrição resumida do tributo ou transferência (ex: IPTU - Principal)")
    tipo: str = Field("Bruta", description="Tipo da receita: Bruta ou Redutora/Dedução")
    valor_total_arrecadado: float = Field(..., description="Valor total arrecadado no período em Reais (R$)")
    valores_por_mes: Dict[str, float] = Field(default_factory=dict, description="Demonstrativo de arrecadação mês a mês")

class ReceitaAnaliseSchema(BaseModel):
    periodo: Dict[str, str] = Field(..., description="Período consultado (inicial e final em MM/AAAA)")
    receita_bruta_total: float = Field(..., description="Soma total das receitas brutas arrecadadas em Reais (R$)")
    deducoes_totais: float = Field(..., description="Soma total das deduções constitucionais/legais (ex: FUNDEB) em Reais (R$)")
    receita_liquida_total: float = Field(..., description="Receita líquida total (Bruta - Deduções) em Reais (R$)")
    contagem_registros: int = Field(..., description="Quantidade total de registros processados")

class ComparativoReceitaDespesaSchema(BaseModel):
    periodo: Dict[str, str] = Field(..., description="Período analisado (inicial e final em MM/AAAA)")
    receita_bruta: float = Field(..., description="Total da receita bruta arrecadada em Reais (R$)")
    receita_liquida: float = Field(..., description="Total da receita líquida arrecadada em Reais (R$)")
    despesa_empenhada: float = Field(..., description="Total da despesa empenhada em Reais (R$)")
    despesa_paga: float = Field(..., description="Total da despesa efetivamente paga em Reais (R$)")
    saldo_do_periodo: float = Field(..., description="Saldo financeiro do período (Receita Líquida - Despesa Paga) em Reais (R$)")
    situacao: str = Field(..., description="Resultado financeiro: superavit ou deficit")

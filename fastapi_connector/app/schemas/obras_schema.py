from typing import Dict, List, Optional
from pydantic import BaseModel, Field

class ObraItemSchema(BaseModel):
    numero: str = Field(..., description="Número identificador da obra pública (ex: OB 014/2024)")
    objeto: str = Field(..., description="Descrição detalhada do projeto ou intervenção de engenharia")
    contratada: str = Field(..., description="Empresa ou consórcio de engenharia responsável pela execução")
    numero_contrato: Optional[str] = Field(None, description="Número do contrato administrativo correspondente")
    status: str = Field(..., description="Situação atual da obra (ex: Em execução, Concluída, Paralisada)")
    data_inicio_os: Optional[str] = Field(None, description="Data da Ordem de Serviço / início da obra")
    data_fim_vigencia: Optional[str] = Field(None, description="Data prevista para término da vigência")
    valor_total_contratado: float = Field(0.0, description="Valor global contratado em Reais (R$)")
    valor_executado_pago: float = Field(0.0, description="Valor efetivamente medido e pago em Reais (R$)")
    percentual_executado: float = Field(0.0, description="Percentual físico/financeiro concluído da obra (%)")
    motivo_paralisacao: Optional[str] = Field(None, description="Justificativa técnica em caso de paralisação da obra")
    responsavel_inexecucao: Optional[str] = Field(None, description="Ente responsável pela eventual paralisação (Empresa ou Prefeitura)")
    disponibilizacao: Optional[str] = Field("ATIVO", description="Status de disponibilização pública dos dados")
    url_documentos: Optional[str] = Field(None, description="Link para acesso aos documentos oficiais da obra")

class ResumoObrasSchema(BaseModel):
    por_status: Dict[str, int] = Field(default_factory=dict, description="Quantidade de obras por status (Em execução, Concluída, etc.)")
    valor_total_contratado: float = Field(0.0, description="Soma de todos os contratos de obras em Reais (R$)")
    valor_total_pago: float = Field(0.0, description="Soma de todos os pagamentos efetuados em Reais (R$)")

class ObrasResponseSchema(BaseModel):
    total_obras: int = Field(..., description="Quantidade total de obras retornadas após filtros")
    resumo: ResumoObrasSchema = Field(..., description="Resumo quantitativo e financeiro das obras")
    obras: List[ObraItemSchema] = Field(default_factory=list, description="Lista completa de obras públicas")

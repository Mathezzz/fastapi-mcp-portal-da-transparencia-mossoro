from typing import Dict, List, Optional
from pydantic import BaseModel, Field

class MateriaSaplSchema(BaseModel):
    protocolo: str = Field(..., description="Número de protocolo no SAPL da Câmara Municipal")
    data: str = Field(..., description="Data de apresentação da matéria (DD/MM/AAAA)")
    autor: str = Field(..., description="Nome do vereador ou autor da proposição legislativa")
    tipo: str = Field(..., description="Tipo da matéria (ex: IND - Indicação, REQ - Requerimento, PL - Projeto de Lei)")
    numero: str = Field(..., description="Número oficial da matéria legislativa")
    ano: str = Field(..., description="Ano da proposição")
    assunto: str = Field(..., description="Ementa ou resumo do assunto da matéria")

class SaplResponseSchema(BaseModel):
    periodo_inicial: str = Field(..., description="Data inicial consultada (DD/MM/AAAA)")
    periodo_final: str = Field(..., description="Data final consultada (DD/MM/AAAA)")
    tipo_materia: str = Field(..., description="Filtro de tipo aplicado (ex: IND, REQ, TODOS)")
    total: int = Field(..., description="Quantidade total de matérias encontradas no período")
    por_vereador: Dict[str, int] = Field(default_factory=dict, description="Quantidade de matérias apresentadas por vereador/autor")
    materias: List[MateriaSaplSchema] = Field(default_factory=list, description="Lista detalhada das matérias protocoladas")

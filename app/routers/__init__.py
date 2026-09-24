from .receitas import router as receitas_router
from .despesas import router as despesas_router
from .licitacoes import router as licitacoes_router
from .contratos import router as contratos_router
from .obras import router as obras_router
from .sapl import router as sapl_router
from .contexto import router as contexto_router
from .utils import router as utils_router

__all__ = [
    "receitas_router",
    "despesas_router",
    "licitacoes_router",
    "contratos_router",
    "obras_router",
    "sapl_router",
    "contexto_router",
    "utils_router",
]

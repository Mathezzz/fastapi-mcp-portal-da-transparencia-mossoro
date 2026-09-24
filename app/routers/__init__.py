from .receitas import router as receitas_router
from .despesas import router as despesas_router
from .licitacoes import router as licitacoes_router
from .contexto import router as contexto_router

__all__ = ["receitas_router", "despesas_router", "licitacoes_router", "contexto_router"]

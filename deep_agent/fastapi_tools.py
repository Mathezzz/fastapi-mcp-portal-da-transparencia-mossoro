from typing import List
from langchain_core.tools import BaseTool
from deep_agent.openapi_parser import load_fastapi_openapi_tools

async def get_fastapi_tools(base_url: str = "http://localhost:8000") -> List[BaseTool]:
    """
    Carrega as ferramentas do FastAPI estritamente requisitando e descobrindo a especificação /openapi.json em runtime.
    """
    return await load_fastapi_openapi_tools(base_url=base_url)

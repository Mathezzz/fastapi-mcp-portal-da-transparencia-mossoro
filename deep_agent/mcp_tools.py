from pathlib import Path
from typing import List

from langchain_core.tools import BaseTool
from langchain.mcp import MCPAdapter

# Caminho para a raiz do repositório
REPO_ROOT = str(Path(__file__).resolve().parent.parent)
MCP_SERVER_SCRIPT = str(Path(REPO_ROOT) / "mcp_server" / "server.py")


async def get_mcp_tools() -> List[BaseTool]:
    """
    Inicializa la conexión MCP Client vía stdio con el mcp_server/server.py y
    descubre dinámicamente todas las herramientas usando `langchain.mcp.MCPAdapter`.

    El server.py ya inserta la raíz del repo en sys.path, por lo que el
    subproceso stdio funciona sin variables de entorno extra.
    """
    async with MCPAdapter(Path(MCP_SERVER_SCRIPT)) as adapter:
        tools = await adapter.list_tools()
        return tools

# client.py

import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio


server_params = StdioServerParameters(
    command=r"C:\Users\ander\python\fastapi-mcp-portal-da-transparencia-mossoro\.venv\Scripts\python.exe",
    args=[
        r"C:\Users\ander\python\fastapi-mcp-portal-da-transparencia-mossoro\mcp_server\server.py"
    ],
)


async def main():

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            print("Inicializando...")
            await session.initialize()

            print("\n=== TOOLS ===")

            tools = await session.list_tools()

            for tool in tools.tools:
                print(f"\nNome: {tool.name}")
                print(f"Descrição: {tool.description}")
                print("Schema:")
                print(tool.input_schema)

            print("\n=== RESOURCES ===")

            resources = await session.list_resources()

            for resource in resources.resources:
                print(f"\nURI: {resource.uri}")
                print(f"Nome: {resource.name}")
                print(f"Descrição: {resource.description}")


if __name__ == "__main__":
    asyncio.run(main())


async def main():

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # 1. Inicializa a comunicação
            await session.initialize()

            # 2. Descobre as TOOLS
            tools = await session.list_tools()

            print("\n=== TOOLS ===")

            for tool in tools.tools:
                print("\nNome:", tool.name)
                print("Descrição:", tool.description)
                print("Schema:")
                print(tool.input_schema)

            # 3. Descobre RESOURCES
            resources = await session.list_resources()

            print("\n=== RESOURCES ===")

            for resource in resources.resources:
                print("\nURI:", resource.uri)
                print("Nome:", resource.name)
                print("Descrição:", resource.description)

            # 4. Executa sua tool
            resultado = await session.call_tool(
                "consultar_receitas_municipais",
                arguments={
                    "exercicio": 2025,
                    "mes": 6,
                    "categoria": "Receitas Correntes",
                },
            )

            print("\n=== RESULTADO DA TOOL ===")
            print(resultado)


if __name__ == "__main__":
    asyncio.run(main())
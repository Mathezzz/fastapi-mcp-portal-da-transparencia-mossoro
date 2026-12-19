from typing import Any, Callable, Dict, List, Optional
import httpx
from langchain_core.tools import StructuredTool
from pydantic import create_model, Field

async def fetch_openapi_spec(openapi_url: str = "http://localhost:8000/openapi.json") -> Dict[str, Any]:
    """Realiza requisição HTTP GET para obter a especificação OpenAPI JSON em tempo de execução."""
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(openapi_url)
        response.raise_for_status()
        return response.json()

def build_tool_from_operation(
    base_url: str,
    path: str,
    method: str,
    operation_spec: Dict[str, Any]
) -> StructuredTool:
    """Cria uma StructuredTool do LangChain dinamicamente a partir de um operationId da especificação OpenAPI."""
    op_id = operation_spec.get("operationId", f"{method}_{path.replace('/', '_')}")
    summary = operation_spec.get("summary", "")
    description = operation_spec.get("description", summary or f"Executa requisição {method.upper()} para {path}")
    
    # Extrair parâmetros de query do schema OpenAPI
    params_spec = operation_spec.get("parameters", [])
    fields: Dict[str, Any] = {}
    
    for param in params_spec:
        param_name = param.get("name")
        param_desc = param.get("description", "")
        param_required = param.get("required", False)
        schema_type = param.get("schema", {}).get("type", "string")

        # Mapeamento simples de tipos Pydantic
        if schema_type == "integer":
            py_type = int if param_required else Optional[int]
        elif schema_type == "number":
            py_type = float if param_required else Optional[float]
        elif schema_type == "boolean":
            py_type = bool if param_required else Optional[bool]
        else:
            py_type = str if param_required else Optional[str]

        default_val = ... if param_required else None
        fields[param_name] = (py_type, Field(default=default_val, description=param_desc))

    # Criar modelo Pydantic dinâmico de entrada
    args_schema_model = create_model(f"{op_id}_ArgsSchema", **fields)

    target_url = f"{base_url.rstrip('/')}{path}"
    http_method = method.lower()

    async def dynamic_tool_func(**kwargs) -> Any:
        # Filtrar parâmetros nulos
        query_params = {k: v for k, v in kwargs.items() if v is not None}
        async with httpx.AsyncClient(timeout=15.0) as client:
            if http_method == "get":
                res = await client.get(target_url, params=query_params)
            else:
                res = await client.post(target_url, json=query_params)
            
            res.raise_for_status()
            content_type = res.headers.get("content-type", "")
            if "json" in content_type:
                return res.json()
            return res.text

    return StructuredTool.from_function(
        coroutine=dynamic_tool_func,
        name=op_id,
        description=description,
        args_schema=args_schema_model
    )

async def load_fastapi_openapi_tools(base_url: str = "http://localhost:8000") -> List[StructuredTool]:
    """
    Descoberta 100% dinâmica: solicita o /openapi.json ao servidor FastAPI e constrói a lista de ferramentas LangChain.
    """
    openapi_url = f"{base_url.rstrip('/')}/openapi.json"
    spec = await fetch_openapi_spec(openapi_url)
    
    tools: List[StructuredTool] = []
    paths = spec.get("paths", {})

    for path, methods in paths.items():
        for method, operation_spec in methods.items():
            if method.lower() in ["get", "post"]:
                tool = build_tool_from_operation(
                    base_url=base_url,
                    path=path,
                    method=method,
                    operation_spec=operation_spec
                )
                tools.append(tool)
                
    return tools

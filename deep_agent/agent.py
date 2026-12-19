from typing import Any, Dict, List, Optional
import json
import logging
import time

from langchain_core.tools import BaseTool
from langchain_core.messages import AIMessage, ToolMessage

logger = logging.getLogger("deep_agent")

SYSTEM_PROMPT = """Eres el agente oficial del Portal de Transparencia de Mossoró/RN.
Tu tarea es responder la consulta del ciudadano ÚNICAMENTE usando las herramientas disponibles
(receitas, despesas, obras, licitações, contratos, SAPL, glosario, fecha/hora).

Reglas:
- Antes de responder, decide qué herramienta responde exactamente la consulta.
- Invoca UNA sola herramienta con los argumentos correctos. No inventes argumentos ni datos.
- No uses la herramienta `task` ni subagentes: responde tú mismo.
- Cuando tengas el resultado de la herramienta, redacta la respuesta final en español,
  citando la herramienta usada y resumiendo los datos obtenidos.
- Si ninguna herramienta cubre la consulta, indícalo honestamente.
"""


class DeepAgent:
    """
    Deep Agent basado en la stack de LangChain / Deep Agents (create_deep_agent).

    Recibe un conjunto de herramientas descubiertas dinámicamente (sea vía MCP Client
    o vía OpenAPI JSON) y ejecuta el ciclo de razonamiento, selección de herramienta,
    llamada y síntesis de la respuesta con un modelo de chat (LLM).

    Si la capa LLM no está disponible (LLM_ENABLED=false, falta API key o error de API),
    cae automáticamente al rutero determinístico por keywords (fallback sin LLM).
    """

    def __init__(self, tools: List[BaseTool], mode_name: str = "Unknown", model=None):
        self.tools = tools
        self.mode_name = mode_name
        self.model = model
        self.tool_map: Dict[str, BaseTool] = {t.name: t for t in tools}

    # ------------------------------------------------------------------ #
    #  Rutero por keywords (fallback sin LLM)
    # ------------------------------------------------------------------ #
    def _keyword_route(self, query_lc: str) -> Optional[str]:
        if " glosario" in query_lc or "gloss" in query_lc or "glosario" in query_lc or "termo" in query_lc or "concepto" in query_lc:
            return "obter_contexto_termos_orcamentarios"

        if "receita" in query_lc or "arrecad" in query_lc or "iptu" in query_lc or "iss" in query_lc:
            if "detalhad" in query_lc:
                return "consultar_receita_detalhada"
            if "analise" in query_lc or "bruta" in query_lc or "deduc" in query_lc:
                return "obter_analise_receita"
            if "comparat" in query_lc or "saldo" in query_lc or "superavit" in query_lc or "deficit" in query_lc:
                return "obter_comparativo_receita_despesa"
            return "consultar_receitas_municipais"

        if "funcion" in query_lc or "funcion" in query_lc or "función" in query_lc:
            return "obter_despesa_por_funcao"

        if "secretaria" in query_lc:
            return "obter_despesa_por_secretaria"

        if "despesa" in query_lc or "empenho" in query_lc or "credor" in query_lc or "fornecedor" in query_lc:
            if "auditor" in query_lc or "anomalia" in query_lc or "inconsist" in query_lc:
                return "obter_auditoria_despesa"
            if "mayor" in query_lc or "mayores" in query_lc or "ranking" in query_lc:
                return "obter_maiores_credores"
            if "analise" in query_lc or "resumen" in query_lc:
                return "obter_analise_despesa"
            return "consultar_empenhos_despesas"

        if "obra" in query_lc or "construc" in query_lc or "paraliz" in query_lc or "paralis" in query_lc:
            return "listar_obras_publicas"

        if "licitac" in query_lc or "edital" in query_lc or "pregao" in query_lc or "pregão" in query_lc:
            return "listar_processos_licitatorios"

        if "contrato" in query_lc or "vigencia" in query_lc:
            return "listar_contratos_municipais"

        if "vereador" in query_lc or "sapl" in query_lc or "indicac" in query_lc or "leyes" in query_lc or "matéria" in query_lc:
            return "consultar_materias_sapl_vereadores"

        if "fecha" in query_lc or "hora" in query_lc or "actual" in query_lc or "hoy" in query_lc:
            return "obter_data_hora_atual"

        return None

    async def _run_keyword(self, user_query: str) -> Dict[str, Any]:
        start_time = time.time()
        invoked_tools: List[str] = []
        query_lc = user_query.lower()

        selected_tool_name = self._keyword_route(query_lc)
        tool_output = None
        if selected_tool_name and selected_tool_name in self.tool_map:
            tool = self.tool_map[selected_tool_name]
            invoked_tools.append(selected_tool_name)

            args: Dict[str, Any] = {}
            if "exercicio" in tool.args:
                args["exercicio"] = 2024
            if "periodo_inicial" in tool.args:
                args["periodo_inicial"] = "01/03/2024" if "sapl" in selected_tool_name else "01/2024"
            if "periodo_final" in tool.args:
                args["periodo_final"] = "31/03/2024" if "sapl" in selected_tool_name else "12/2024"
            if "status" in tool.args and "obra" in selected_tool_name:
                args["status"] = "Em execução"

            try:
                if tool.coroutine:
                    tool_output = await tool.coroutine(**args)
                else:
                    tool_output = tool.invoke(args)
            except Exception as e:
                tool_output = f"Error en la ejecución de la herramienta: {e}"

        elapsed = round(time.time() - start_time, 3)
        final_answer = self._format_response(user_query, selected_tool_name, tool_output)

        return {
            "query": user_query,
            "mode": self.mode_name,
            "route": "keyword",
            "invoked_tools": invoked_tools,
            "execution_time_sec": elapsed,
            "response": final_answer,
            "raw_output": tool_output,
            "tokens_in": None,
            "tokens_out": None,
            "llm_calls": 0,
            "tool_calls": invoked_tools,
            "error": None,
        }

    async def _run_llm(self, user_query: str) -> Dict[str, Any]:
        from deepagents import create_deep_agent
        from deepagents.backends import StateBackend
        from deepagents.middleware import FilesystemMiddleware
        from deepagents.profiles.harness import HarnessProfile, register_harness_profile
        from deep_agent.llm_config import model_spec_keys

        start_time = time.time()

        # Excluir la herramienta `task` (subagentes) para mantener un único ciclo
        # llm->tool por consulta y costes deterministas. Si la clave no resuelve
        # (proveedor/modelo no coinciden), `task` permanece como fallback.
        try:
            provider, identifier = model_spec_keys(self.model)
            if provider and identifier:
                key = f"{provider}:{identifier}"
                register_harness_profile(
                    key,
                    HarnessProfile(excluded_tools=["task"]),
                )
        except Exception:
            pass

        middleware = [
            FilesystemMiddleware(
                backend=StateBackend(),
                tools=["ls", "read_file", "glob", "grep"],
            )
        ]

        agent = create_deep_agent(
            model=self.model,
            tools=self.tools,
            system_prompt=SYSTEM_PROMPT,
            middleware=middleware,
            name=f"deep_agent_{self.mode_name.replace(' ', '_')}",
        )

        thread_id = f"{self.mode_name.replace(' ', '_')}-{int(time.time() * 1000)}"
        result = await agent.ainvoke(
            {"messages": [{"role": "user", "content": user_query}]},
            config={"configurable": {"thread_id": thread_id}},
        )

        messages = result.get("messages", []) if isinstance(result, dict) else []
        invoked_tools: List[str] = []
        tool_calls: List[str] = []
        llm_calls = 0
        tokens_in = 0
        tokens_out = 0

        for msg in messages:
            if isinstance(msg, AIMessage):
                llm_calls += 1
                um = getattr(msg, "usage_metadata", None) or {}
                tokens_in += int(um.get("input_tokens") or 0)
                tokens_out += int(um.get("output_tokens") or 0)
                if getattr(msg, "tool_calls", None):
                    for tc in msg.tool_calls:
                        name = getattr(tc, "name", None)
                        if name:
                            tool_calls.append(name)
            elif isinstance(msg, ToolMessage):
                name = getattr(msg, "name", None)
                if name and name not in invoked_tools:
                    invoked_tools.append(name)

        if not invoked_tools:
            invoked_tools = list(dict.fromkeys(tool_calls))

        elapsed = round(time.time() - start_time, 3)
        final_answer = self._extract_final_answer(messages) or "Sin respuesta final del modelo."

        return {
            "query": user_query,
            "mode": self.mode_name,
            "route": "llm",
            "invoked_tools": invoked_tools,
            "execution_time_sec": elapsed,
            "response": final_answer,
            "raw_output": result,
            "tokens_in": tokens_in,
            "tokens_out": tokens_out,
            "llm_calls": llm_calls,
            "tool_calls": tool_calls,
            "error": None,
        }

    def _extract_final_answer(self, messages: List[Any]) -> Optional[str]:
        for msg in reversed(messages):
            if isinstance(msg, AIMessage) and not getattr(msg, "tool_calls", None):
                content = msg.content
                if isinstance(content, str) and content.strip():
                    return content.strip()
                if content:
                    return str(content)
        return None

    async def run(self, user_query: str) -> Dict[str, Any]:
        llm_enabled = _llm_enabled()
        if llm_enabled and self.model is not None:
            try:
                return await self._run_llm(user_query)
            except Exception as e:
                logger.warning("Ruta LLM falló (%s); usando fallback por keywords.", e)
                fallback = await self._run_keyword(user_query)
                return {**fallback, "error": f"LLM falló: {type(e).__name__}: {e}"}
        return await self._run_keyword(user_query)

    def _format_response(self, query: str, tool_name: Optional[str], output: Any) -> str:
        if not tool_name or output is None:
            return f"No fue posible localizar datos suficientes para responder la consulta '{query}'."

        if isinstance(output, str):
            return output

        if isinstance(output, dict) or isinstance(output, list):
            res_json = json.dumps(output, ensure_ascii=False, indent=2)
            return f"Datos oficiales obtenidos vía herramienta `{tool_name}`:\n```json\n{res_json}\n```"

        return str(output)


def _llm_enabled() -> bool:
    import os

    return os.getenv("LLM_ENABLED", "true").strip().lower() in ("1", "true", "yes", "on")

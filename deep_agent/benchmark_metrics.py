"""Métricas del benchmark comparativo MCP vs FastAPI.

- reporte de contexto de herramientas (schema -> chars -> tokens)
- juez LLM (LLM-as-judge) para calidad de respuesta
- agregados (precisión, latencia, tokens)
"""

from __future__ import annotations

import json
import statistics
from typing import Any, Dict, List, Optional
from langchain_core.tools import BaseTool


def _tool_schema_json(tool: BaseTool) -> str:
    """Serializa el schema JSON del tool (igual a lo que llega al modelo)."""
    try:
        schema = tool.tool_call_schema.model_dump_json()
        return schema
    except Exception:
        try:
            from langchain_core.utils.function_calling import format_tool_to_openai_function

            return json.dumps(format_tool_to_openai_function(tool), ensure_ascii=False)
        except Exception:
            return json.dumps({"name": tool.name, "description": getattr(tool, "description", ""), "args": {}})


def estimate_tokens(text: str, model=None) -> int:
    """Estima tokens: usa get_num_tokens_from_string si está disponible; sino chars/4."""
    if model is not None:
        try:
            return model.get_num_tokens_from_string(text)
        except Exception:
            pass
    return max(1, round(len(text) / 4))


def tool_context_report(tools: List[BaseTool], model=None) -> Dict[str, Any]:
    """Mide el contexto que las herramientas consumen del prompt del modelo."""
    total_chars = 0
    schemas = []
    for t in tools:
        s = _tool_schema_json(t)
        schemas.append({"name": t.name, "schema": s, "chars": len(s)})
        total_chars += len(s)
    joined = "\n".join(sh["schema"] for sh in schemas)
    return {
        "tool_count": len(tools),
        "total_chars": total_chars,
        "estimated_tokens": estimate_tokens(joined, model),
        "per_tool": sorted(schemas, key=lambda x: -x["chars"]),
    }


def accuracy_mark(expected: str, invoked: List[str]) -> bool:
    """True si la primera herramienta invocada coincide con la esperada."""
    return bool(invoked) and invoked[0] == expected


def aggregate_results(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Agrega resultados de ambos modos por pregunta (dicts con las respuestas)."""
    mcp_times = [r["tempo_mcp"] for r in results]
    fastapi_times = [r["tempo_fastapi"] for r in results]

    def _stats(series: List[float]) -> Dict[str, float]:
        series = [float(s) for s in series if s is not None]
        if not series:
            return {"avg": 0.0, "p95": 0.0, "min": 0.0, "max": 0.0}
        series_sorted = sorted(series)
        p95 = series_sorted[min(len(series_sorted) - 1, round(len(series_sorted) * 0.95) - 1)]
        return {
            "avg": round(statistics.mean(series), 3),
            "p95": round(p95, 3),
            "min": round(min(series), 3),
            "max": round(max(series), 3),
        }

    mcp_acc = sum(1 for r in results if r.get("acerto_mcp")) / len(results) if results else 0.0
    fastapi_acc = sum(1 for r in results if r.get("acerto_fastapi")) / len(results) if results else 0.0

    mcp_tokens_in = [int(r.get("tokens_in_mcp") or 0) for r in results]
    fastapi_tokens_in = [int(r.get("tokens_in_fastapi") or 0) for r in results]

    return {
        "n_questions": len(results),
        "latencia": {
            "mcp": _stats(mcp_times),
            "fastapi": _stats(fastapi_times),
        },
        "precision_seleccion": {
            "mcp": round(mcp_acc, 3),
            "fastapi": round(fastapi_acc, 3),
            "empate_tools": round(mcp_acc - fastapi_acc, 3),
        },
        "tokens_in_llm": {
            "mcp_total": sum(mcp_tokens_in),
            "fastapi_total": sum(fastapi_tokens_in),
        },
    }


# --------------------------------------------------------------------- #
#  LLM-as-judge
# --------------------------------------------------------------------- #

JUDGE_INSTRUCTION = """Eres un evaluador imparcial de respuestas de IA sobre el Portal de Transparencia de Mossoró/RN.

Compara la pregunta y las DOS respuestas (Modo A = MCP, Modo B = FastAPI). Ambas llamaron a la misma herramienta
de datos oficiales; evalúa cuál respuesta es más clara, completa y fiel a los datos, sin penalizar el formato JSON.
Responde SOLO en JSON con este formato exacto:
{{"nota_a": 1..5, "nota_b": 1..5, "observacion": "texto breve"}}

Sé estricto: 5 = excelente, 1 = pobre.
"""


def _build_judge_messages(question: str, answer_mcp: str, answer_fastapi: str) -> List[Dict[str, str]]:
    return [
        {"role": "system", "content": JUDGE_INSTRUCTION},
        {
            "role": "user",
            "content": (
                f"PREGUNTA: {question}\n\n"
                f"RESPUESTA A (MCP Nativo Server):\n{answer_mcp}\n\n"
                f"RESPUESTA B (FastAPI OpenAPI):\n{answer_fastapi}"
            ),
        },
    ]


def _extract_json_object(text: str) -> Optional[str]:
    """Extrae el primer objeto JSON balanceado por llaves, tolerando texto alrededor."""
    start = text.find("{")
    if start < 0:
        return None
    depth = 0
    in_str = False
    escape = False
    for i in range(start, len(text)):
        ch = text[i]
        if in_str:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[start : i + 1]
    return None


def _parse_judge_json(text: str) -> Optional[Dict[str, Any]]:
    text = text.strip().lstrip("\ufeff")
    # quitar fences ```json ... ```
    if "```" in text:
        lines = [ln for ln in text.splitlines() if not ln.strip().startswith("```")]
        text = "\n".join(lines).strip()
    candidates = [text]
    obj = _extract_json_object(text)
    if obj:
        candidates.insert(0, obj)
    for cand in candidates:
        try:
            return json.loads(cand)
        except Exception:
            continue
    return None


async def judge_with_llm(
    judge_model,
    question: str,
    answer_mcp: str,
    answer_fastapi: str,
) -> Dict[str, Any]:
    """Evalúa las dos respuestas con el modelo juez. Devuelve notas/observación."""
    # Dos intentos: el primero libre, el segundo pidiendo SOLO JSON si falló el parse.
    messages = _build_judge_messages(question, answer_mcp, answer_fastapi)
    last_content = ""
    for attempt in range(2):
        try:
            res = await judge_model.ainvoke(messages)
            content = res.content if hasattr(res, "content") else str(res)
            last_content = str(content)
            parsed = _parse_judge_json(last_content)
            if parsed is None and attempt == 0:
                messages = [
                    {"role": "system", "content": JUDGE_INSTRUCTION},
                    {
                        "role": "user",
                        "content": (
                            f"PREGUNTA: {question}\n\n"
                            f"RESPUESTA A (MCP Nativo Server):\n{answer_mcp}\n\n"
                            f"RESPUESTA B (FastAPI OpenAPI):\n{answer_fastapi}\n\n"
                            "IMPORTANTE: responde ÚNICAMENTE el JSON "
                            '{"nota_a": 1..5, "nota_b": 1..5, "observacion": "..."} '
                            "sin texto adicional ni bloques de código."
                        ),
                    },
                ]
                continue
            if parsed is None:
                return {"nota_mcp": None, "nota_fastapi": None,
                        "observacion": f"Respuesta no parseable: {last_content[:200]}"}
            nota_a = parsed.get("nota_a")
            nota_b = parsed.get("nota_b")
            return {
                "nota_mcp": _coerce_score(nota_a),
                "nota_fastapi": _coerce_score(nota_b),
                "observacion": str(parsed.get("observacion", "")).strip(),
            }
        except Exception as e:
            if attempt == 0:
                continue
            return {"nota_mcp": None, "nota_fastapi": None,
                    "observacion": f"Error del judge: {type(e).__name__}: {e}"}
    return {"nota_mcp": None, "nota_fastapi": None, "observacion": f"Respuesta no parseable: {last_content[:200]}"}


def _coerce_score(v: Any) -> Optional[float]:
    try:
        val = float(v)
        if val < 1:
            val = 1.0
        if val > 5:
            val = 5.0
        return round(val, 1)
    except Exception:
        return None


def judge_markdown_summary(judgments: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Resumen de notas del juez."""
    notas_mcp = [j["nota_mcp"] for j in judgments if j.get("nota_mcp") is not None]
    notas_fastapi = [j["nota_fastapi"] for j in judgments if j.get("nota_fastapi") is not None]
    out: Dict[str, Any] = {"count": len(judgments), "evaluados": len(notas_mcp)}
    if notas_mcp:
        out["media_mcp"] = round(statistics.mean(notas_mcp), 2)
        out["media_fastapi"] = round(statistics.mean(notas_fastapi), 2)
        out["ventaja_mcp"] = round(out["media_mcp"] - out["media_fastapi"], 2)
    else:
        out["media_mcp"] = None
        out["media_fastapi"] = None
        out["ventaja_mcp"] = None
    return out

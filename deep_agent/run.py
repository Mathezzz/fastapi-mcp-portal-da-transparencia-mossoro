"""CLI unico del Deep Agent: evalua una pregunta contra MCP y/o FastAPI.

Uso:
    python run.py --mode mcp --question 1
    python run.py --mode fastapi --prompt "Cual es el total de receitas?"
    python run.py --mode both --question 3

- --mode mcp      : ejecuta el deep agent con las tools descubiertas via MCP (stdio).
- --mode fastapi  : igual, pero con las tools descubiertas via OpenAPI (levanta el server si no esta).
- --mode both     : manda la misma pregunta a los DOS modos, consolida ambos resultados,
                    corre el LLM-as-judge automaticamente y escribe el doc Markdown.

Salida de --mode both: derivado_benchmark.md en la carpeta deep_agent.
"""

from __future__ import annotations

import argparse
import asyncio
import os
import subprocess
import sys
import time
from datetime import datetime
from zoneinfo import ZoneInfo

# Raiz del repo en sys.path (para imports absolutos deep_agent.*)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Consola Windows usa cp1252: reconvertimos a UTF-8 para no romper con emojis
# u otros caracteres Unicode que el LLM pueda devolver.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from deep_agent import llm_config  # noqa: E402
from deep_agent.agent import DeepAgent, _llm_enabled  # noqa: E402
from deep_agent.benchmark_metrics import (  # noqa: E402
    accuracy_mark,
    judge_with_llm,
    tool_context_report,
)
from deep_agent.test_questions import EXPECTED_TOOLS, TEST_QUESTIONS  # noqa: E402

FASTAPI_URL = "http://localhost:8000"

# Server FastAPI que este proceso pudo haber levantado (para detenerlo al salir).
_fastapi_proc: subprocess.Popen | None = None


# --------------------------------------------------------------------------- #
#  Server FastAPI (para modo fastapi/both)
# --------------------------------------------------------------------------- #
async def _http_get_ok(url: str) -> bool:
    import httpx

    try:
        async with httpx.AsyncClient(timeout=2.0) as client:
            res = await client.get(url)
            return res.status_code == 200
    except Exception:
        return False


async def ensure_fastapi_server_running() -> subprocess.Popen | None:
    """Levanta el server FastAPI en :8000 si no esta corriendo."""
    global _fastapi_proc

    if await _http_get_ok(f"{FASTAPI_URL}/"):
        print("[fastapi] Server ya esta corriendo en http://localhost:8000")
        return None

    if _fastapi_proc is not None and _fastapi_proc.poll() is None:
        print("[fastapi] Server FastAPI (lanzado por este proceso) sigue corriendo.")
        return _fastapi_proc

    print("[fastapi] Levantando server FastAPI en segundo plano...")
    cmd = ["uvicorn", "app.main:app", "--port", "8000"]
    cwd = os.path.abspath(os.path.join(BASE_DIR, "fastapi_connector"))
    proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    _fastapi_proc = proc
    for _ in range(12):
        await asyncio.sleep(1)
        if await _http_get_ok(f"{FASTAPI_URL}/"):
            print("[fastapi] Server iniciado correctamente.")
            return proc
    print("[fastapi] WARNING: no se confirmo que el server responda.")
    return proc


# --------------------------------------------------------------------------- #
#  Carga de tools
# --------------------------------------------------------------------------- #
async def load_tools(mode: str):
    if mode == "mcp":
        from deep_agent.mcp_tools import get_mcp_tools

        tools = await get_mcp_tools()
        print(f"[mcp] Tools descubiertas via MCP ({len(tools)}): {[t.name for t in tools]}")
        return tools

    from deep_agent.fastapi_tools import get_fastapi_tools

    await ensure_fastapi_server_running()
    tools = await get_fastapi_tools(base_url=FASTAPI_URL)
    print(f"[fastapi] Tools descubiertas via OpenAPI ({len(tools)}): {[t.name for t in tools]}")
    return tools


async def stop_server_if_spawned(proc: subprocess.Popen | None) -> None:
    """Termina el server FastAPI solo si este proceso lo levanto."""
    if proc:
        try:
            proc.terminate()
            await asyncio.sleep(0.5)
            if proc.poll() is None:
                proc.kill()
            print("[fastapi] Server FastAPI detenido.")
        except Exception:
            pass


# --------------------------------------------------------------------------- #
#  Modo simple: correr el agente en un solo modo
# --------------------------------------------------------------------------- #
async def run_agent(mode: str, prompt: str, model) -> dict:
    tools = await load_tools(mode)
    agent = DeepAgent(tools=tools, mode_name=f"{mode.upper()}", model=model)
    started = time.time()
    result = await agent.run(prompt)
    result["mode"] = mode
    result["elapsed_wall"] = round(time.time() - started, 3)
    return result


def print_result(r: dict) -> None:
    print("\n" + "=" * 72)
    print(f"MODELO      : {r.get('mode')}")
    print(f"ROUTE       : {r.get('route')}")
    print(f"TOOLS USADAS: {r.get('invoked_tools')}")
    print(f"TIEMPO      : {r.get('execution_time_sec')}s")
    if r.get("route") == "llm":
        print(f"LLM CALLS   : {r.get('llm_calls')} | tokens in/out: {r.get('tokens_in')}/{r.get('tokens_out')}")
    if r.get("error"):
        print(f"ERROR       : {r['error']}")
    print("-" * 72)
    print(r.get("response"))
    print("=" * 72 + "\n")


# --------------------------------------------------------------------------- #
#  Modo both: consolidar, juzgar y escribir el doc
# --------------------------------------------------------------------------- #
def _write_consolidated_report(
    prompt: str,
    cfg: dict,
    r_mcp: dict,
    r_fastapi: dict,
    judge: dict,
    ctx_mcp: dict,
    ctx_fastapi: dict,
    output_path: str,
) -> None:
    ts = datetime.now(ZoneInfo("America/Sao_Paulo")).strftime("%Y-%m-%d %H:%M:%S")

    expected = EXPECTED_TOOLS.get(1)  # solo cuando se usa la pregunta del golden set
    # Detectar si el prompt corresponde a una pregunta del golden set
    try:
        qidx = TEST_QUESTIONS.index(prompt) + 1
        expected = EXPECTED_TOOLS.get(qidx)
        prompt_id = qidx
    except ValueError:
        prompt_id = None

    acerto_mcp = accuracy_mark(expected, r_mcp["invoked_tools"]) if expected else None
    acerto_fastapi = accuracy_mark(expected, r_fastapi["invoked_tools"]) if expected else None

    lines = []
    lines.append("# Escala Comparativo Deep Agent: MCP Nativo vs FastAPI OpenAPI")
    lines.append("")
    lines.append(f"Reporte consolidado de evaluacion del Deep Agent (generado: {ts}).")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Configuracion")
    lines.append("")
    lines.append("| Campo | Valor |")
    lines.append("| :--- | :--- |")
    lines.append(f"| Proveedor | {cfg['agente']['provider']} |")
    lines.append(f"| Modelo agente | {cfg['agente']['model']} |")
    lines.append(f"| Base URL | {cfg['agente'].get('base_url') or '(default)'} |")
    lines.append(f"| Temperatura | {cfg['agente'].get('temperature') or 0} |")
    lines.append(f"| Max tokens | {cfg['agente'].get('max_tokens') or '(default)'} |")
    lines.append(f"| Judge habilitado | {cfg['juez']['enabled']} |")
    lines.append(f"| Modelo judge | {cfg['juez']['model']} |")
    lines.append(f"| LLM_ENABLED | {cfg['llm_enabled']} |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Custo de contexto de tools (prompt do modelo)")
    lines.append("")
    lines.append("| Modo | # Tools | Chars schema | Tokens estimados |")
    lines.append("| :--- | :--- | :--- | :--- |")
    lines.append(f"| MCP Nativo | {ctx_mcp['tool_count']} | {ctx_mcp['total_chars']} | {ctx_mcp['estimated_tokens']} |")
    lines.append(f"| FastAPI OpenAPI | {ctx_fastapi['tool_count']} | {ctx_fastapi['total_chars']} | {ctx_fastapi['estimated_tokens']} |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Detalle de la evaluacion")
    lines.append("")
    if prompt_id:
        lines.append(f"### Pregunta #{prompt_id} (golden set)")
    else:
        lines.append("### Pregunta")
    lines.append("")
    lines.append(f"> {prompt}")
    lines.append("")

    if expected:
        lines.append(f"**Tool esperada (golden set):** `{expected}`")
        lines.append(f"- Acierto MCP: {'SI' if acerto_mcp else 'NO'} (uso `{r_mcp['invoked_tools'] or 'ninguna'}`)")
        lines.append(f"- Acierto FastAPI: {'SI' if acerto_fastapi else 'NO'} (uso `{r_fastapi['invoked_tools'] or 'ninguna'}`)")
        lines.append("")

    lines.append("#### Respuesta del agente (Modo MCP Nativo Server)")
    lines.append("")
    lines.append(f"**Ruta:** `{r_mcp['route']}` | **Tools:** `{r_mcp['invoked_tools'] or 'ninguna'}` | **Tiempo:** `{r_mcp['execution_time_sec']}s`")
    if r_mcp.get("route") == "llm":
        lines.append(f"**LLM calls:** `{r_mcp['llm_calls']}` | **Tokens in/out:** `{r_mcp['tokens_in']}/{r_mcp['tokens_out']}`")
    lines.append("")
    lines.append(str(r_mcp["response"]))
    lines.append("")
    lines.append("#### Respuesta del agente (Modo FastAPI OpenAPI)")
    lines.append("")
    lines.append(f"**Ruta:** `{r_fastapi['route']}` | **Tools:** `{r_fastapi['invoked_tools'] or 'ninguna'}` | **Tiempo:** `{r_fastapi['execution_time_sec']}s`")
    if r_fastapi.get("route") == "llm":
        lines.append(f"**LLM calls:** `{r_fastapi['llm_calls']}` | **Tokens in/out:** `{r_fastapi['tokens_in']}/{r_fastapi['tokens_out']}`")
    lines.append("")
    lines.append(str(r_fastapi["response"]))
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Evaluaciones (evals)")
    lines.append("")

    if judge.get("nota_mcp") is not None:
        lines.append("| Metrica | MCP | FastAPI |")
        lines.append("| :--- | :--- | :--- |")
        lines.append(
            f"| Calidad del juez (1-5) | **{judge['nota_mcp']}** | **{judge['nota_fastapi']}** |"
        )
        lines.append("")
        lines.append(f"**Observacion del juez:** {judge['observacion']}")
        lines.append("")
        if judge["nota_mcp"] is not None and judge["nota_fastapi"] is not None:
            if judge["nota_mcp"] > judge["nota_fastapi"]:
                verdict = "MCP Nativo obtiene mejor calidad segun el juez."
            elif judge["nota_fastapi"] > judge["nota_mcp"]:
                verdict = "FastAPI OpenAPI obtiene mejor calidad segun el juez."
            else:
                verdict = "Empate de calidad segun el juez."
            lines.append(f"**Veredicto de calidad:** {verdict}")
    else:
        lines.append("_Judge no disponible_ (revisa la API key/configuracion del proveedor).")
        lines.append("")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"\n[ok] Reporte consolidado escrito en: {output_path}")


# --------------------------------------------------------------------------- #
#  Main
# --------------------------------------------------------------------------- #
def _parse_questions(spec: Optional[str]) -> List[int]:
    """Parsea --questions: 'all', '1-15', '1,3,7'. Devuelve lista de indices 1-based."""
    n_total = len(TEST_QUESTIONS)
    if not spec:
        return []
    spec = spec.strip().lower()
    if spec == "all":
        return list(range(1, n_total + 1))
    indices: List[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, _, b = part.partition("-")
            try:
                lo, hi = int(a), int(b)
            except ValueError:
                continue
            indices.extend(range(lo, hi + 1))
        else:
            try:
                indices.append(int(part))
            except ValueError:
                continue
    # limpiar y validar rango
    out: List[int] = []
    for i in indices:
        if 1 <= i <= n_total and i not in out:
            out.append(i)
    return sorted(out)


async def _amain(args: argparse.Namespace) -> int:
    llm_enabled = _llm_enabled()

    # Si LLM_ENABLED pero no hay credenciales, avisar (el agente caera a keywords).
    if llm_enabled:
        provider = llm_config.describe_config()["agente"]["provider"]
        if llm_config._get_api_key(provider) is None:
            print(
                f"[aviso] LLM_ENABLED=true pero sin LLM_API_KEY para '{provider}'. "
                "El agente usara el fallback por keywords. Configura un `.env` "
                "(ver `.env.example`) para usar el LLM."
            )

    model = None
    if llm_enabled:
        try:
            model = llm_config.build_chat_model()
            print(f"[llm] Modelo cargado: {llm_config.describe_config()['agente']['provider']}:"
                  f"{llm_config.describe_config()['agente']['model']}")
        except Exception as e:
            print(f"[aviso] No se pudo construir el modelo ({e}); fallback por keywords.")

    if args.mode == "both":
        questions = _parse_questions(args.questions)
        if not questions:
            questions = [(args.question or 1) if not args.prompt else None]
        if args.prompt:
            # prompt libre: un solo reporte
            questions = [None]

        print(f"[both] Ejecutando {len(questions)} pregunta(s) en ambos modos...\n")

        # El contexto de tools no cambia por pregunta: se calcula una vez.
        ctx_mcp = await _tool_ctx("mcp", model)
        ctx_fastapi = await _tool_ctx("fastapi", model)
        judge_model = None
        if llm_config.describe_config()["juez"]["enabled"]:
            try:
                judge_model = llm_config.build_judge_model()
            except Exception as e:
                print(f"[judge] No se pudo construir el modelo del judge ({e}).")

        for q in questions:
            prompt = args.prompt or TEST_QUESTIONS[q - 1]
            print(f"\n>>> [{q if q else '-'}] {prompt}\n")

            r_mcp = await run_agent("mcp", prompt, model)
            print_result(r_mcp)
            r_fastapi = await run_agent("fastapi", prompt, model)
            print_result(r_fastapi)

            judge = {"nota_mcp": None, "nota_fastapi": None, "observacion": "Judge no ejecutado"}
            if judge_model is not None:
                print("[judge] Evaluando ambas respuestas con LLM-as-judge...")
                judge = await judge_with_llm(judge_model, prompt, r_mcp["response"], r_fastapi["response"])
            else:
                print("[judge] JUDGE_ENABLED=false; se omite la evaluacion de calidad.")

            ts = datetime.now(ZoneInfo("America/Sao_Paulo")).strftime("%Y%m%d_%H%M%S")
            fname = f"benchmark_q{q}_{ts}.md" if q else f"benchmark_prompt_{ts}.md"
            output = os.path.join(os.path.dirname(os.path.abspath(__file__)), fname)
            _write_consolidated_report(prompt, llm_config.describe_config(), r_mcp, r_fastapi,
                                       judge, ctx_mcp, ctx_fastapi, output)
        await stop_server_if_spawned(_fastapi_proc)
        return 0

    prompt = args.prompt or TEST_QUESTIONS[(args.question or 1) - 1]
    print(f"\n>>> {args.mode.upper()} | Pregunta: {prompt}\n")
    r = await run_agent(args.mode, prompt, model)
    print_result(r)
    await stop_server_if_spawned(_fastapi_proc)
    return 0


async def _tool_ctx(mode: str, model) -> dict:
    tools = await load_tools(mode)
    return tool_context_report(tools, model)


def main() -> int:
    parser = argparse.ArgumentParser(description="Deep Agent: evalua una pregunta MCP vs FastAPI")
    parser.add_argument("--mode", choices=["mcp", "fastapi", "both"], default="mcp",
                        help="Modo de ejecucion (default: mcp)")
    parser.add_argument("--prompt", type=str, default=None,
                        help="Pregunta libre (si se omite, usa --question)")
    parser.add_argument("--question", type=int, default=1,
                        help="Numero de pregunta de TEST_QUESTIONS (1-15, default 1)")
    parser.add_argument("--questions", type=str, default=None,
                        help="Rango de preguntas: 'all', '1-15', '1,3,7' (default: solo --question)")
    parser.add_argument("--no-llm", action="store_true",
                        help="Fuerza el fallback por keywords (ignora LLM_ENABLED)")
    args = parser.parse_args()

    if args.no_llm:
        os.environ["LLM_ENABLED"] = "false"

    if args.mode != "both":
        if args.question is not None and not (1 <= args.question <= len(TEST_QUESTIONS)):
            parser.error(f"--question debe estar entre 1 y {len(TEST_QUESTIONS)}")
    if args.prompt and args.question != 1:
        print("[aviso] Se ignora --question cuando se usa --prompt.")
        args.question = None

    try:
        return asyncio.run(_amain(args))
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())

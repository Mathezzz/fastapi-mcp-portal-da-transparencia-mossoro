"""Fabrica la capa LLM del Deep Agent usando la stack de LangChain / Deep Agents.

Configuracion via variables de entorno (.env):

- LLM_PROVIDER: opencode | openrouter | openai | google_genai | ollama
- LLM_MODEL:    id de modelo del proveedor
- LLM_API_KEY:  key (opcional; si falta se usan las env nativas del proveedor)
- LLM_BASE_URL: base URL personalizada (opcional)
- LLM_TEMPERATURE / LLM_MAX_TOKENS / LLM_MAX_STEPS
- LLM_JUDGE_* : configuracion independiente para el LLM-as-judge
"""

from __future__ import annotations

import os
from typing import Any, Dict, Optional

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel

load_dotenv()

OPENCODE_BASE_URL = "https://opencode.ai/zen/v1"
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
OLLAMA_BASE_URL = "http://localhost:11434"

# Variables de entorno nativas por proveedor, en orden de preferencia
_PROVIDER_ENV_KEYS: Dict[str, tuple[str, ...]] = {
    "opencode": ("OPENCODE_API_KEY", "LLM_API_KEY"),
    "openrouter": ("OPENROUTER_API_KEY", "LLM_API_KEY"),
    "openai": ("OPENAI_API_KEY", "LLM_API_KEY"),
    "google_genai": ("GEMINI_API_KEY", "GOOGLE_API_KEY", "LLM_API_KEY"),
    "ollama": (),
}


def _env_prefix(judge: bool) -> str:
    return "LLM_JUDGE_" if judge else "LLM_"


def _get_provider(judge: bool) -> str:
    return (os.getenv("LLM_JUDGE_PROVIDER") or os.getenv("LLM_PROVIDER") or "opencode").strip().lower()


def _get_model(judge: bool) -> str:
    val = os.getenv("LLM_JUDGE_MODEL") or os.getenv("LLM_MODEL") or "mimo-v2.6-flash-free"
    return val.strip()


def _get_api_key(provider: str) -> Optional[str]:
    if provider == "ollama":
        return None
    for var in _PROVIDER_ENV_KEYS.get(provider, ()):
        val = os.getenv(var)
        if val:
            return val
    return None


def _base_kwargs(provider: str, api_key: Optional[str]) -> Dict[str, Any]:
    kwargs: Dict[str, Any] = {
        "temperature": float(os.getenv("LLM_TEMPERATURE", "0") or 0),
    }
    max_tokens = os.getenv("LLM_MAX_TOKENS")
    if max_tokens and max_tokens.strip():
        kwargs["max_tokens"] = int(max_tokens)

    if provider == "opencode":
        kwargs["base_url"] = os.getenv("LLM_BASE_URL") or OPENCODE_BASE_URL
        kwargs["api_key"] = api_key
        kwargs["use_responses_api"] = False
        # El endpoint /v1/chat/completions de Zen requiere el header HTTP-Referer
        # con un origen valido; se deja un valor por defecto razonable.
        kwargs.setdefault("default_headers", {}).update(
            {"HTTP-Referer": "https://localhost", "X-Title": "deep-agent-benchmark"}
        )
    elif provider == "openrouter":
        kwargs["base_url"] = os.getenv("LLM_BASE_URL") or OPENROUTER_BASE_URL
        kwargs["api_key"] = api_key
        # ChatOpenRouter no acepta `use_responses_api`; se omite.
        kwargs.setdefault("default_headers", {}).update(
            {"HTTP-Referer": "https://localhost", "X-Title": "deep-agent-benchmark"}
        )
    elif provider == "openai":
        kwargs["api_key"] = api_key
        kwargs["use_responses_api"] = False
    elif provider == "google_genai":
        kwargs["google_api_key"] = api_key
    elif provider == "ollama":
        kwargs["base_url"] = os.getenv("LLM_BASE_URL") or OLLAMA_BASE_URL
    else:
        raise ValueError(
            f"LLM_PROVIDER desconocido: {provider!r}. "
            "Soportados: opencode, openrouter, openai, google_genai, ollama"
        )
    return kwargs


def build_chat_model(judge: bool = False) -> BaseChatModel:
    """Construye el modelo de chat configurado para el agente o para el juez."""
    provider = _get_provider(judge)
    model_id = _get_model(judge)
    api_key = _get_api_key(provider)
    kwargs = _base_kwargs(provider, api_key)

    # El proveedor `opencode` es OpenAI-compatible: se expone ante init_chat_model
    # como provider `openai` con base_url de OpenCode Zen. `openrouter` es un
    # provider nativo de LangChain (langchain-openrouter).
    lc_provider = "openai" if provider == "opencode" else provider
    spec = f"{lc_provider}:{model_id}"
    return init_chat_model(spec, **kwargs)


def build_judge_model() -> BaseChatModel:
    return build_chat_model(judge=True)


def describe_config() -> Dict[str, Any]:
    """Devuelve un dict inmutable con la configuracion activa (para el reporte)."""
    provider = _get_provider(False)
    kwargs = _base_kwargs(provider, _get_api_key(provider))
    judge_provider = _get_provider(True)
    judge_kwargs = _base_kwargs(judge_provider, _get_api_key(judge_provider))
    return {
        "agente": {
            "provider": provider,
            "model": _get_model(False),
            "base_url": kwargs.get("base_url"),
            "temperature": kwargs.get("temperature"),
            "max_tokens": kwargs.get("max_tokens"),
        },
        "juez": {
            "enabled": os.getenv("JUDGE_ENABLED", "true").strip().lower() in ("1", "true", "yes", "on"),
            "provider": judge_provider,
            "model": _get_model(True),
            "base_url": judge_kwargs.get("base_url"),
        },
        "llm_enabled": os.getenv("LLM_ENABLED", "true").strip().lower() in ("1", "true", "yes", "on"),
        "max_steps": int(os.getenv("LLM_MAX_STEPS", "6") or 6),
    }


def model_spec_keys(model: BaseChatModel) -> tuple[Optional[str], Optional[str]]:
    """Devuelve (provider, identifier) extraidos del modelo para registrar profiles."""
    try:
        from deepagents._models import get_model_identifier, get_model_provider

        return (get_model_provider(model), get_model_identifier(model))
    except Exception:
        return (None, None)

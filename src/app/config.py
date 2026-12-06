import math
import os
from dataclasses import dataclass
from urllib.parse import urlsplit

from dotenv import load_dotenv


class ConfigurationError(ValueError):
    """Representa erros na configuração de acesso ao LLM."""


@dataclass(frozen=True)
class LLMConfig:
    api_key: str
    base_url: str
    model: str
    max_tokens: int
    temperature: float
    timeout: int


def load_llm_config() -> LLMConfig:
    """Carrega e valida as configurações necessárias para acessar o LLM."""

    load_dotenv()

    api_key = os.getenv("LLM_API_KEY", "").strip()
    base_url = os.getenv("LLM_BASE_URL", "").strip()
    model = os.getenv("LLM_MODEL", "").strip()

    if not api_key:
        raise ConfigurationError(
            "A credencial de acesso não foi configurada. "
            "Defina LLM_API_KEY no arquivo .env."
        )

    if not base_url:
        raise ConfigurationError(
            "O endereço do serviço não foi configurado. "
            "Defina LLM_BASE_URL no arquivo .env."
        )

    parsed_url = urlsplit(base_url)

    if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
        raise ConfigurationError(
            "O endereço do serviço é inválido. "
            "Verifique o valor de LLM_BASE_URL."
        )

    if not model:
        raise ConfigurationError(
            "O modelo de LLM não foi configurado. "
            "Defina LLM_MODEL no arquivo .env."
        )

    try:
        max_tokens = int(os.getenv("LLM_MAX_TOKENS", "2048").strip())
    except ValueError as error:
        raise ConfigurationError(
            "LLM_MAX_TOKENS deve ser um número inteiro."
        ) from error

    if not 1 <= max_tokens <= 131072:
        raise ConfigurationError(
            "LLM_MAX_TOKENS deve estar entre 1 e 131072."
        )

    try:
        temperature = float(
            os.getenv("LLM_TEMPERATURE", "1.0").strip()
        )
    except ValueError as error:
        raise ConfigurationError(
            "LLM_TEMPERATURE deve ser um número."
        ) from error

    if not math.isfinite(temperature) or not 0 <= temperature <= 2:
        raise ConfigurationError(
            "LLM_TEMPERATURE deve estar entre 0 e 2."
        )

    try:
        timeout = int(os.getenv("LLM_TIMEOUT", "60").strip())
    except ValueError as error:
        raise ConfigurationError(
            "LLM_TIMEOUT deve ser um número inteiro."
        ) from error

    if timeout <= 0:
        raise ConfigurationError(
            "LLM_TIMEOUT deve ser maior que zero."
        )

    return LLMConfig(
        api_key=api_key,
        base_url=base_url.rstrip("/"),
        model=model,
        max_tokens=max_tokens,
        temperature=temperature,
        timeout=timeout,
    )
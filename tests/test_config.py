import pytest

from src.config import load_config


def test_config(monkeypatch):
    # Valida se as credenciais estão sendo lidas
    monkeypatch.setenv("LLM_API_HOST", "https://test-url-host")
    monkeypatch.setenv("LLM_API_KEY", "test-key")
    monkeypatch.setenv("LLM_VERSION", "test-model")

    config = load_config()

    assert config["LLM_API_HOST"] == "https://test-url-host"
    assert config["LLM_API_KEY"] == "test-key"
    assert config["LLM_VERSION"] == "test-model"

    # Valida se o programa percebe credenciais faltantes
    monkeypatch.delenv("LLM_API_HOST", raising=False)
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    monkeypatch.delenv("LLM_VERSION", raising=False)

    with pytest.raises(ValueError):
        load_config()
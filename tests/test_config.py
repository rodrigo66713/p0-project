import pytest

from src.config import load_config

def test_config(monkeypatch):
    monkeypatch.setenv("LLM_API_HOST", "https://test-url-host")
    monkeypatch.setenv("LLM_API_KEY", "test-key")
    monkeypatch.setenv("LLM_VERSION", "test-model")
    monkeypatch.setenv("SERVER_NAME", "https://server-name")
    monkeypatch.setenv("SERVER_PORT", "8000")

    config = load_config()

    # Valida se a porta está sendo passada como inteiro
    assert isinstance(config["SERVER_PORT"], int) == True
    
    # Valida se as credenciais estão sendo lidas corretamente
    assert config["LLM_API_HOST"] == "https://test-url-host"
    assert config["LLM_API_KEY"] == "test-key"
    assert config["LLM_VERSION"] == "test-model"
    assert config["SERVER_NAME"] == "https://server-name"
    assert config["SERVER_PORT"] == 8000

    # Valida se o programa percebe credenciais faltantes
    monkeypatch.delenv("LLM_API_HOST", raising=False)
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    monkeypatch.delenv("LLM_VERSION", raising=False)
    monkeypatch.delenv("SERVER_NAME", raising=False)
    monkeypatch.delenv("SERVER_PORT", raising=False)

    with pytest.raises(ValueError):
        load_config()
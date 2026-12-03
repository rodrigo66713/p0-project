import pytest

from src.prompt import validate_input, SYSTEM_PROMPT, prepare_payload

def test_input():
    assert validate_input('') == None
    assert validate_input("    ") == None
    assert validate_input("Escrever um relatório") == "Escrever um relatório"
    assert validate_input("   Escrever um relatório   ") == "Escrever um relatório"

# Verifica se: 
# 1- payload recebe o prompt de sistema
# 2- recebe as atividades
# 3- o histórico está vazio

def test_payload(monkeypatch):
    monkeypatch.setenv("LLM_VERSION", "test-version")

    payload = prepare_payload("atividade", [])

    assert payload["messages"][0] == {"role": "system", "content": SYSTEM_PROMPT}
    assert payload["messages"][1] == {"role": "user", "content": "atividade"}
    assert len(payload["messages"]) == 2


    
import pytest
import openai
import gradio as gr
from unittest.mock import Mock, patch

from src.llm_client import send_request

# Teste para ler uma resposta simulada
def test_response(): 
    with patch("src.llm_client.client.chat.completions.create") as mock:
        mock.return_value = Mock(
            choices = [
                Mock(
                    message = Mock(
                        content = "Atividade categorizada com sucesso."
                    )
                )
            ]
        )

        response = send_request({"model": "test_model"})

        assert response.choices[0].message.content == "Atividade categorizada com sucesso."
        mock.assert_called_once()

# Testa as principais exceções 
def test_exceptions():
    with patch("src.llm_client.client.chat.completions.create") as mock:

        errors = [
            (
                openai.APIConnectionError(request=Mock()),
                "Não foi possível se conectar ao servidor."
            ),
            (
                openai.APITimeoutError(request=Mock()),
                "O servidor demorou demais a responder. Tente novamente."
            ),
            (
                openai.AuthenticationError(
                    message="Erro de autenticação",
                    response=Mock(status_code=401, request=Mock()),
                    body=None
                ),
                "Não foi possível autenticar ao servidor. Verifique se as credenciais informadas são válidas."
            ),
            (
                openai.PermissionDeniedError(
                    message="Permissão negada",
                    response=Mock(status_code=403, request=Mock()),
                    body=None
                ),
                "A aplicação não possui permissão de acesso."
            ),
            (
                openai.BadRequestError(
                    message="Requisição inválida",
                    response=Mock(status_code=400, request=Mock()),
                    body=None
                ),
                "Não foi possível processar a requisição."
            ),
            (
                openai.RateLimitError(
                    message="Limite excedido",
                    response=Mock(status_code=429, request=Mock()),
                    body=None
                ),
                "Limite de requisições alcançado. Tente novamente mais tarde"
            ),
            (
                openai.InternalServerError(
                    message="Erro interno",
                    response=Mock(status_code=500, request=Mock()),
                    body=None
                ),
                "Erro interno no servidor. HTTP: 500"
            ),
            (
                openai.APIError(
                    message="Erro interno",
                    request=Mock(),
                    body=None
                ),
                "Ocorreu um erro inesperado ao tentar se comunicar com a LLM."
            )
        ]

        for exception, expected_message in errors:
            mock.side_effect = exception

            with pytest.raises(gr.Error, match=expected_message):
                send_request({})

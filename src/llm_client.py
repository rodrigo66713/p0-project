import openai
import gradio as gr

from src.config import load_config
from src.logger import logger

config = load_config()

client = openai.OpenAI(
    base_url=config["LLM_API_HOST"], 
    api_key=config["LLM_API_KEY"],
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300
)

def send_request(payload):
    try: 
        logger.info("Requisição enviada com sucesso.")
        
        return client.chat.completions.create(**payload)

    except openai.APITimeoutError:
        logger.error("API Runtime Error: O servidor demorou demais a responder.")
        raise gr.Error("O servidor demorou demais a responder. Tente novamente.")

    except openai.APIConnectionError:
        logger.error("API Connection Error: Não foi possível se conectar ao servidor.")
        raise gr.Error("Não foi possível se conectar ao servidor.")

    except openai.AuthenticationError:
        logger.error("Authentication Error: Não foi possível autenticar ao servidor. Verifique se as credenciais informadas são válidas.")
        raise gr.Error("Não foi possível autenticar ao servidor. Verifique se as credenciais informadas são válidas.")

    except openai.PermissionDeniedError:
        logger.error("Permission Denied: A aplicação não possui permissão de acesso.")
        raise gr.Error("A aplicação não possui permissão de acesso.")

    except openai.BadRequestError: 
        logger.error("Bad Request Error: Não foi possível processar a requisição.")
        raise gr.Error("Não foi possível processar a requisição.")

    except openai.RateLimitError: 
        logger.error("Rate Limit Error: Limite de requisições alcançado. Tente novamente mais tarde.")
        raise gr.Error("Limite de requisições alcançado. Tente novamente mais tarde")

    except openai.InternalServerError as e:
        logger.error(f"Interal Server Error: Erro interno no servidor. HTTP: {e.status_code}.")
        raise gr.Error(f"Erro interno no servidor. HTTP: {e.status_code}")

    except openai.APIError as e:
        logger.error(f"API Error: Ocorreu um erro inesperado ao tentar se comunicar com a LLM. HTTP: {e.status_code}.")
        raise gr.Error(f"Ocorreu um erro inesperado ao tentar se comunicar com a LLM.")
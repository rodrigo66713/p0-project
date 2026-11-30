import openai
import gradio as gr

from config import load_config

config = load_config()

client = openai.OpenAI(
    base_url=config["LLM_API_HOST"], 
    api_key=config["LLM_API_KEY"],
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300
)

def send_request(payload):
    try: 
        return client.chat.completions.create(**payload)

    except openai.APIConnectionError:
        raise gr.Error("Não foi possível se conectar ao servidor.")
    
    except openai.APITimeoutError:
        raise gr.Error("O servidor demorou demais a responder. Tente novamente.")

    except openai.AuthenticationError:
        raise gr.Error("Não foi possível autenticar ao servidor. Verifique se as credenciais informadas são válidas.")

    except openai.PermissionDeniedError:
        raise gr.Error("A aplicação não possui permissão de acesso.")

    except openai.BadRequestError: 
        raise gr.Error("Não foi possível processar a requisição.")

    except openai.RateLimitError: 
        raise gr.Error("Limite de requisições alcançado. Tente novamente mais tarde")

    except openai.InternalServerError as e:
        print(e)
        raise gr.Error(f"Erro interno no servidor. HTTP: {e.status_code}")

    except openai.APIError as e:
        print(e)
        raise gr.Error(f"Ocorreu um erro inesperado ao tentar se comunicar com a LLM. HTTP: {e.status_code}")
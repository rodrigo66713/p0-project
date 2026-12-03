import gradio as gr

from src.prompt import prepare_payload, validate_input
from src.llm_client import send_request

def process_response(response):
    return response.choices[0].message.content

def categorization(activities, history):
    activities = validate_input(activities)

    if activities is None:
        return "Erro: informe uma lista de atividades antes de enviar."

    payload = prepare_payload(activities, history)

    try:
        response = send_request(payload)

    except gr.Error as error:
        raise error

    return process_response(response)


def create_interface():
    return gr.ChatInterface(
        fn=categorization,
        title="Categorização automática de atividades",
        chatbot=gr.Chatbot(
            show_label="Insira aqui a lista de atividades a serem categorizadas",
            buttons=[]
        )
    )
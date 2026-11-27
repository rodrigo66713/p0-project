import openai
from config import load_config

config = load_config()

client = openai.OpenAI(
    base_url=config["LLM_API_HOST"], 
    api_key=config["LLM_API_KEY"],
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300
)

def send_request(payload):
    return client.chat.completions.create(**payload)
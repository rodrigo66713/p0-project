import openai
from config import LLM_API_HOST, LLM_API_KEY

client = openai.OpenAI(
    base_url=LLM_API_HOST, 
    api_key=LLM_API_KEY,
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300
)

def send_request(payload):
    return client.chat.completions.create(**payload)
import os 
from dotenv import load_dotenv

load_dotenv()

LLM_API_HOST = os.getenv("LLM_API_HOST")
LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_VERSION = os.getenv("LLM_VERSION")
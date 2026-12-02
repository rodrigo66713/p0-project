import os 
from dotenv import load_dotenv

load_dotenv()

def load_config():
    config = {
        "LLM_API_HOST": os.getenv("LLM_API_HOST"), 
        "LLM_API_KEY": os.getenv("LLM_API_KEY"),
        "LLM_VERSION": os.getenv("LLM_VERSION")
    }

    missing = [
        key for key, value in config.items()
        if not value or not value.strip()
    ]

    if missing: 
        raise ValueError(
            f"Configurações ausentes ou vazias: {", ".join(missing)}"
        )

    return config
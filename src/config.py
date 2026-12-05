import os 
from dotenv import load_dotenv

from src.logger import logger

load_dotenv()

def load_config():
    config = {
        "SERVER_NAME": os.getenv("SERVER_NAME"),
        "SERVER_PORT": os.getenv("SERVER_PORT"),
        "LLM_API_HOST": os.getenv("LLM_API_HOST"), 
        "LLM_API_KEY": os.getenv("LLM_API_KEY"),
        "LLM_VERSION": os.getenv("LLM_VERSION")
    }

    missing = [
        key for key, value in config.items()
        if not value or not value.strip()
    ]

    if missing: 
        logger.error(f"Configurações ausentes ou vazias: {", ".join(missing)}")
    
        raise ValueError(
            f"Configurações ausentes ou vazias: {", ".join(missing)}"
        )

    config["SERVER_PORT"] = int(config["SERVER_PORT"])

    if not isinstance(config["SERVER_PORT"], int):
        logger.error("SERVER_PORT não foi declarado como tipo 'int'.")
        
        raise TypeError(
            "SERVER_PORT não foi declarado como tipo 'int'."
        )

    logger.info("As configurações foram carregadas corretamente.")

    return config
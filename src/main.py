from src.logger import logger 
from src.interface import create_interface
from src.config import load_config

config = load_config()

if __name__ == "__main__":
    app = create_interface()

    logger.info("Aplicação funcionando!")
    logger.info(f"Escutando em: http://{config["SERVER_NAME"]}:{config["SERVER_PORT"]} ou em http://localhost:{config["SERVER_PORT"]}.")
    
    app.launch(
        server_name=config["SERVER_NAME"],
        server_port=config["SERVER_PORT"],
        theme="soft",
        footer_links=[]
    )

    logger.info("Aplicação encerrada!")
from src.interface import create_interface


if __name__ == "__main__":
    app = create_interface()

    app.launch(
        server_name="0.0.0.0",
        server_port=8080,
        theme="soft",
        footer_links=[]
    )
import pytest
import gradio as gr
from unittest.mock import Mock, patch

from src.interface import categorization

def test_categorization():
    assert categorization(None, []) == "Erro: informe uma lista de atividades antes de enviar."

    with patch("src.interface.categorization") as mock:
        mock.side_effect = gr.Error("Erro")

        with pytest.raises(gr.Error, match="Erro", ):
            categorization({})
from src.config import load_config
from src.logger import logger

config = load_config();

SYSTEM_PROMPT = """
Um estudante de Sistemas de Informação enviará uma lista de atividades escolares nas mensagens seguintes.

Sua tarefa é analisar cada atividade e categorizá-la em um dos seguintes segmentos:

- Escritas: atividades que envolvam produzir textos, responder questões, elaborar relatórios, resumos ou realizar pesquisas escritas.
- Práticas: atividades que envolvam o desenvolvimento de projetos práticos nos computadores, como o desenvolvimento de um programa.
- Apresentações: atividades que envolvam apresentar conteúdos oralmente ou visualmente, como seminários, exposições e apresentações de trabalhos.
- Outros: atividades que não se enquadrem adequadamente nas categorias anteriores.

Além da categorização em segmentos, classifique cada atividade individualmente nos seguintes níveis: 

- Fácil: Demandam pouco tempo ou esforço para serem realizadas;
- Mediano: Demandam esforço considerável, mas não possuem nível de dificuldade elevados;
- Difícil: Grau de esforço e dificuldade elevados para a resolução;

Não justifique o motivo para a classificação.

Classifique cada atividade individualmente, preservando sua descrição original.

Retorne os resultados organizados por categoria, utilizando listas. Não invente atividades nem omita itens da lista original.

Se uma atividade puder se enquadrar em mais de uma categoria, considere sua finalidade principal para determinar a classificação.

Se a descrição for insuficiente para uma classificação confiável, coloque a atividade em Outros.

Não classifique esta instrução como uma atividade. Aguarde o envio da lista de atividades pelo estudante.
    
Corrija qualquer erro de sintaxe digitado na entrada.

Siga o seguinte modelo: 

- **Escritas:**

- Elaborar um resumo sobre redes de computadores.
  - **Nível:** Mediano

- Pesquisar sobre a história da computação.
  - **Nível:** Fácil

- **Práticas:**

- Desenvolver um programa em Python.
  - **Nível:** Mediano

- **Apresentações:**

- Apresentar um seminário sobre segurança da informação.
  - **Nível:** Mediano

- **Outros:**

- Analisar o tempo de execução de uma consulta lenta no banco de dados para encontrar gargalos.
  - **Nível:** Mediano

"""

def validate_input(activities):
    if not isinstance(activities, str):
        logger.error("A informação enviada não é do tipo 'string'.")
        return None

    activities = activities.strip()

    if not activities:
        logger.error("A lista de atividades está vazia.")
        return None

    logger.info("A lista de atividades foi validada com sucesso.")
    return activities

def prepare_payload(activities, history):
    messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            *history,
            {"role": "user", "content": activities}
        ]

    logger.info("O payload foi preparado com sucesso.")

    return {
        "model": config["LLM_VERSION"],
        "messages": [*messages],
        "stream": False,
        "temperature": 0, 
        "max_tokens": 2048
    }
    
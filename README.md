# Categorização Automática de Atividades

Aplicação desenvolvida em Python para realizar a categorização automática de atividades escolares utilizando um Large Language Model (LLM).

O sistema recebe uma lista de atividades informada pelo usuário e utiliza um modelo de linguagem para classificá-las em quatro grupos: **Escritas**, **Práticas**, **Apresentações** e **Outros**.

O sistema as classifica, também, cada atividade individual nos seguintes graus de dificuldade: **Fácil**, **Mediano** e **Difícil**.

A aplicação utiliza o Gradio para disponibilizar uma interface interativa e se comunica com qualquer servidor de LLM compatível com a interface da OpenAI por meio de uma API compatível com o SDK da OpenAI.

## Objetivo

Facilitar a organização de atividades escolares por meio da inteligência artificial, automatizando sua classificação de acordo com a finalidade principal de cada atividade.

### Categorias

#### Tipos de Atividade

- **Escritas:** atividades que envolvam produzir textos, responder questões, elaborar relatórios, resumos ou realizar pesquisas escritas.
- **Práticas:** atividades que envolvam o desenvolvimento de projetos práticos em computadores, como a implementação de programas.
- **Apresentações:** atividades que envolvam apresentar conteúdos oralmente ou visualmente, como seminários, exposições e apresentações de trabalhos.
- **Outros:** atividades que não se enquadrem adequadamente nas categorias anteriores.

#### Níveis de dificuldade

- **Fácil:** atividades que demandam menos tempo e esforço para serem realizadas.
- **Mediano:** atividades que demandam esforço considerável, mas não possuem grau de dificuldade elevado.
- **Difícil:** atividades que possuem graus de esforço e dificuldade elevados para a resolução;

## Tecnologias utilizadas

| Tecnologia | Finalidade |
| --- | --- |
| Python 3.15.2 | Linguagem de programação |
| Gradio | Construção da interface interativa |
| OpenAI SDK | Comunicação com a API compatível com a interface da OpenAI |
| python-dotenv | Carregamento das variáveis de ambiente |
| pytest | Execução dos testes automatizados |
| Docker | Containerização da aplicação |
| Git e GitHub | Versionamento e hospedagem do código |

## Estrutura do projeto

A aplicação foi organizada em módulos, separando as responsabilidades para facilitar a manutenção e a evolução do código.

```text
projeto/
│
├── src
│   ├──__init__.py
│   ├── config.py
│   ├── prompt.py
│   ├── llm_client.py
│   ├── interface.py
│   ├── logger.py
│   ├── main.py
│
├── tests/
│   ├── __init__.py
│   ├── test_client.py
│   ├── test_config.py
│   ├── test_interface.py
│   └── test_prompt.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── Dockerfile
└── README.md
```

### Responsabilidades dos módulos

- **config.py:** carrega e disponibiliza as configurações definidas nas variáveis de ambiente.
- **prompt.py:** realiza o tratamento da entrada e prepara as instruções e a solicitação que serão encaminhadas ao modelo.
- **llm_client.py:** gerencia a comunicação com a API da LLM e trata as respostas e possíveis falhas da requisição.
- **interface.py:** gerencia o processamento das respostas, a interface visual e a integração entre os módulos por meio da função `categorization()`.
- **logger.py:** configura e registra os logs de execução da aplicação.
- **main.py:** inicializa a interface principal do programa.

## Requisitos

Antes de executar o projeto, certifique-se de possuir:

- Python 3.12 ou acima;
- pip;
- Docker (caso opte pela execução em container);
- Acesso à qualquer provedor de LLM compatível com a interface da OpenAI;
- Credenciais e informações necessárias para acessar a API da LLM.

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/rodrigo66713/p0-project.git
```

Entre no diretório do projeto:

```bash
cd p0-project
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente virtual:

**Windows:**

```bash
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& "c:\Users\rodrigo\Documents\TrendsAI - Capacitação\p0-project\.venv\Scripts\Activate.ps1")
```

Esse comando configura temporariamente a política de execução de scripts do PowerShell e ativa o ambiente virtual Python (.venv) do projeto na sessão atual.

**Linux:**

```bash
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## Configuração

As configurações devem ser definidas em um arquivo `.env`, criado a partir do modelo disponibilizado no repositório.

### 1. Crie o arquivo `.env`

```bash
cp .env.example .env
```

No Windows, também é possível copiar o arquivo manualmente.

### 2. Configure as variáveis de ambiente

Preencha o arquivo `.env` com as informações correspondentes ao ambiente de execução:

```env
SERVER_NAME=YOUR_SERVER_NAME
SERVER_PORT=YOUR_SERVER_PORT
LLM_API_HOST=YOUR_URL_HOST
LLM_API_KEY=YOUR_API_KEY
LLM_VERSION=YOUR_LLM_VERSION
```

| Variável | Descrição |
| --- | --- |
| `SERVER_NAME` | Endereço no qual a aplicação será disponibilizada |
| `SERVER_PORT` | Porta utilizada pela interface |
| `LLM_API_HOST` | Endereço do servidor institucional da LLM |
| `LLM_API_KEY` | Credencial utilizada na comunicação com a API |
| `LLM_VERSION` | Identificação do modelo de linguagem utilizado |

**Importante:** substitua os valores de exemplo pelas configurações fornecidas para o ambiente institucional. Não compartilhe credenciais nem publique o arquivo `.env` no repositório.

## Execução

Após instalar as dependências e configurar as variáveis de ambiente, inicialize a aplicação:

```bash
python -m src.main
```

A interface será disponibilizada no endereço e na porta definidos nas configurações do ambiente.

## Utilização

1. Acesse a interface disponibilizada pela aplicação.
2. Insira a lista de atividades escolares no campo de entrada.
3. Envie a mensagem para iniciar o processamento.
4. Aguarde a resposta do modelo.
5. Consulte as atividades organizadas nas respectivas categorias.

### Exemplo de entrada

```text
- Elaborar um resumo sobre redes de computadores.
- Desenvolver um programa em Python.
- Apresentar um seminário sobre segurança da informação.
- Pesquisar sobre a história da computação.
```

### Exemplo de saída

*Exemplo ilustrativo do formato esperado de categorização:*

- **Escritas**
- Elaborar um resumo sobre redes de computadores.
  - Nível: Mediano
- Pesquisar sobre a história da computação.
  - Nível: Fácil

- **Práticas**
- Desenvolver um programa em Python.
  - Nível: Mediano

- **Apresentações**
- Apresentar um seminário sobre segurança da informação.
  - Nível: Mediano

- **Outros**
- Nenhuma atividade.

Para finalizar a execução, abra o terminal e pressione a combinação `CTRL + C`. A execução deve ser finalizada instantaneamente.

## Tratamento de erros e registros

A aplicação possui mecanismos de validação e tratamento de erros para evitar interrupções inesperadas durante sua execução.

Entre as situações tratadas estão:

- Entradas vazias ou inválidas;
- Variáveis de ambiente ausentes ou inválidas;
- Credenciais ausentes ou inválidas;
- Indisponibilidade do servidor da LLM;
- Falhas de comunicação;
- Tempo limite excedido durante as requisições;
- Respostas vazias ou inesperadas do modelo.

Quando ocorre uma falha, a aplicação apresenta uma mensagem compreensível ao usuário e registra informações sobre o erro por meio do sistema de logs.

Os registros não armazenam credenciais, tokens ou outras informações sensíveis.

## Testes automatizados

O projeto utiliza `pytest` para executar testes automatizados das funcionalidades locais.

Os testes estão organizados de acordo com os módulos da aplicação:

| Arquivo | Responsabilidade |
| --- | --- |
| `test_client.py` | Testes relacionados à comunicação com a LLM |
| `test_config.py` | Testes de carregamento e validação das configurações |
| `test_interface.py` | Testes relacionados ao processamento da interface |
| `test_prompt.py` | Testes de validação e preparação das solicitações |

As integrações externas são simuladas utilizando `Mock()` da biblioteca `unittest.mock`, permitindo verificar o comportamento da aplicação sem depender da disponibilidade do servidor institucional.

Para executar os testes, utilize:

```bash
python -m pytest -v
```

## Execução com Docker

O projeto também pode ser executado em um container Docker.

### 1. Entre no diretório do projeto

```bash
cd p0-project
```

### 2. Construa a imagem

```bash
docker build -t categorizacao .
```

### 3. Execute o container

```bash
docker run --env-file .env categorizacao
```

A porta padrão exposta pelo `Dockerfile` é a `8080`. Para modificá-la, é necessária fazer a seguinte modificação:

```docker
EXPOSE CONTAINER_PORT
```

Substitua `CONTAINER_PORT` pela porta a qual você gostaria de expor o container.

## Segurança

Para proteger as informações de acesso e configuração:

- As credenciais devem ser armazenadas em variáveis de ambiente;
- O arquivo `.env` não deve ser versionado;
- O arquivo `.env.example` contém apenas valores ilustrativos;
- Os logs não devem armazenar informações sensíveis.

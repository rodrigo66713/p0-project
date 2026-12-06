# Relatório de Desenvolvimento do Projeto

## 1. Introdução

O projeto tem como objetivo desenvolver uma aplicação capaz de categorizar automaticamente atividades escolares utilizando um Modelo de Linguagem de Grande Escala (LLM). A aplicação recebe uma lista de atividades fornecida pelo usuário e realiza sua classificação de acordo com dois critérios: **tipo de atividade** e **nível de dificuldade**.

A classificação por tipo contempla as categorias:

- **Escritas:** atividades que envolvem a produção de textos, respostas a questões, elaboração de relatórios, resumos ou pesquisas escritas.
- **Práticas:** atividades que envolvem o desenvolvimento de projetos práticos em computadores, como a implementação de programas.
- **Apresentações:** atividades que envolvem a exposição de conteúdos oralmente ou visualmente, como seminários e apresentações de trabalhos.
- **Outros:** atividades que não se enquadram adequadamente nas categorias anteriores.

Já a classificação por dificuldade considera três níveis:

- **Fácil:** atividades que exigem menos tempo e esforço.
- **Mediano:** atividades que demandam esforço considerável, mas não apresentam elevado grau de dificuldade.
- **Difícil:** atividades que exigem alto nível de esforço e apresentam maior complexidade.

Ao longo dos três níveis de desenvolvimento, evoluí a aplicação desde uma implementação inicial funcional até uma solução modularizada, documentada, testada e preparada para execução em diferentes ambientes.

## 2. Evolução da escolha e integração dos modelos

Durante as etapas iniciais de desenvolvimento, considerei a utilização de uma LLM executada localmente, com o objetivo de reduzir os custos de operação da aplicação. Para isso, utilizei o modelo **Llama 3.2 1B**, por meio do Ollama.

Entretanto, durante os testes, identifiquei algumas limitações importantes nessa abordagem. O modelo apresentava baixa precisão nas respostas, além de consumir uma quantidade considerável de recursos computacionais, tornando sua execução pouco eficiente e comprometendo o desempenho do dispositivo. Dessa forma, concluí que a utilização de uma LLM local não seria adequada para os objetivos do projeto.

Diante dessas dificuldades, optei pela migração para a API do **Google Gemini**. Minha escolha foi motivada principalmente pela disponibilidade de uma modalidade gratuita que, apesar de possuir limites de utilização, permitia o acesso a modelos mais precisos sem custos de operação. Além disso, sua integração apresentava menor complexidade.

Essa mudança exigiu a substituição da SDK do Ollama pela SDK do Gemini, além da adaptação da estrutura de comunicação com o modelo. Como resultado, observei melhorias significativas na precisão das respostas e no tempo de processamento das requisições, além da eliminação do consumo de recursos computacionais locais associado à execução da LLM.

Posteriormente, realizei uma nova migração, dessa vez para a infraestrutura disponibilizada pela própria instituição. Foi disponibilizado um servidor Ollama, acessível internamente pelo ambiente de execução da aplicação, utilizando o modelo **Qwen 3.5 9B**.

A decisão foi motivada principalmente pela questão financeira, uma vez que os custos de utilização da API do Gemini seriam de minha responsabilidade, enquanto a instituição já disponibilizava uma infraestrutura própria para a execução de modelos de linguagem.

Para realizar essa integração, precisei adaptar novamente a comunicação com o modelo. Inicialmente, tentei utilizar a biblioteca `requests` para realizar as requisições diretamente ao servidor, mas essa abordagem não apresentou os resultados esperados. Após identificar que o servidor disponibilizado era compatível com a API da OpenAI, optei pela utilização da SDK oficial da OpenAI. Essa escolha permitiu aproveitar sua estrutura de comunicação sem depender dos serviços ou modelos da própria OpenAI, mantendo o servidor institucional como responsável pelo processamento das requisições.

Essa decisão também tornou a aplicação compatível com outros serviços que disponibilizem uma interface de API compatível com a OpenAI, permitindo substituir o provedor da LLM por meio das configurações, sem necessariamente modificar a estrutura central da aplicação.

Em relação aos resultados, observei que o modelo institucional apresentou uma qualidade de respostas semelhante à alternativa anterior. Entretanto, identifiquei algumas limitações operacionais, principalmente a indisponibilidade do servidor e o tempo elevado de processamento, presente nas requisições realizadas.

Apesar dessas limitações, defini a utilização da infraestrutura institucional como solução para o projeto, principalmente por eliminar os custos de utilização de serviços externos e permitir o aproveitamento dos recursos disponibilizados pela própria instituição.

## 3. Ambiente e tecnologias utilizadas

Durante o desenvolvimento, utilizei **Python 3.15.2**, mantendo essa versão ao longo do processo de implementação.

Entretanto, para a construção da imagem Docker, utilizei a imagem-base `python:3.12-slim`. Essa configuração permite executar a aplicação em um ambiente conteinerizado com uma versão específica do Python, independentemente daquela utilizada diretamente no ambiente de desenvolvimento. A aplicação apresentou funcionamento normal nessa configuração.

As principais bibliotecas utilizadas, declaradas no arquivo `requirements.txt`, são:

- **python-dotenv:** responsável pelo carregamento das variáveis de ambiente armazenadas no arquivo `.env`.
- **openai:** utilizada para realizar a comunicação com serviços que disponibilizam uma API compatível com a interface da OpenAI.
- **gradio:** utilizada para construir a interface visual da aplicação.
- **pytest:** utilizada para desenvolver e executar os testes automatizados.

A escolha do Gradio ocorreu por sugestão do mentor, principalmente pela facilidade de implementação e pelos recursos disponibilizados, como o gerenciamento do histórico de conversas.

A utilização da SDK da OpenAI também ocorreu por sugestão do mentor. Além de apresentar documentação ampla, trata-se de uma ferramenta bastante difundida no mercado, facilitando sua compreensão e utilização.

Como ferramentas complementares, utilizei:

- **Docker:** para conteinerizar a aplicação e facilitar sua execução em diferentes ambientes.
- **Git e GitHub:** para controlar as versões do código, registrar as alterações e organizar o desenvolvimento.

## 4. Organização e arquitetura da aplicação

Inicialmente, todas as funcionalidades estavam concentradas em um único arquivo, dividido principalmente entre a função `categorization()` e a configuração da interface `gr.ChatInterface`.

Com a evolução do projeto, percebi a necessidade de separar as responsabilidades para facilitar a manutenção, compreensão e expansão do código. Dessa forma, reorganizei a aplicação em diferentes módulos:

- **`config.py`:** responsável por carregar as variáveis de ambiente definidas no arquivo `.env`.
- **`prompt.py`:** responsável pelo tratamento das entradas, validação das atividades e preparação do prompt e do payload enviado à LLM.
- **`llm_client.py`:** responsável pela comunicação com a API da LLM e pelo tratamento das respostas e falhas da requisição.
- **`interface.py`:** responsável pelo processamento da resposta, criação da interface visual e integração dos demais módulos por meio da função `categorization()`.
- **`main.py`:** responsável por inicializar a interface principal da aplicação.
- **`logger.py`:** responsável pela criação e organização dos registros de execução do projeto.

Também utilizei arquivos `__init__.py` nos diretórios correspondentes, permitindo organizar os módulos como pacotes Python e facilitar suas importações.

A reorganização apresentou dificuldades, principalmente na identificação de quais responsabilidades deveriam permanecer em cada módulo. Para resolver esse problema, precisei estudar melhor a estruturação de projetos Python e compreender o funcionamento das importações entre pacotes.

### 4.1. Fluxo de processamento

Atualmente, o funcionamento da aplicação ocorre da seguinte maneira:

1. O arquivo `main.py` inicializa a aplicação.
2. O módulo `config.py` carrega as configurações e variáveis de ambiente.
3. O usuário insere a lista de atividades pela interface do Gradio.
4. A função `categorization()` recebe a entrada e solicita ao módulo `prompt.py` sua validação e preparação.
5. O módulo `prompt.py` verifica a entrada e retorna o payload estruturado.
6. A função `categorization()` verifica se existem atividades válidas para processamento e encaminha o payload ao módulo `llm_client.py`.
7. O módulo `llm_client.py` realiza a requisição à API e verifica se a comunicação foi bem-sucedida.
8. A resposta retorna à função `categorization()`, que realiza seu processamento e a encaminha para a interface visual.
9. O usuário recebe o resultado da categorização na interface.

## 5. Configurações da LLM

Para facilitar a configuração da aplicação e evitar que informações sensíveis permaneçam diretamente no código-fonte, utilizei variáveis de ambiente.

Atualmente, as principais configurações são:

- `SERVER_NAME`: define o endereço de inicialização do servidor da aplicação.
- `SERVER_PORT`: define a porta utilizada pela aplicação.
- `LLM_API_HOST`: define o endereço da API da LLM.
- `LLM_API_KEY`: armazena a credencial necessária para acessar o serviço, quando aplicável.
- `LLM_VERSION`: identifica o modelo utilizado.

O carregamento dessas configurações é realizado pelo módulo `config.py`, utilizando a biblioteca `python-dotenv`. Dessa maneira, é possível modificar os parâmetros de acesso sem precisar alterar diretamente o núcleo da aplicação.

Em relação aos parâmetros de geração, defini valores fixos para orientar o comportamento do modelo. A temperatura é mantida em seu menor valor utilizado na configuração, buscando reduzir variações nas respostas e favorecer a consistência da categorização.

Também configurei um limite máximo de **2.048 tokens** por requisição, buscando manter as respostas objetivas e evitar o consumo desnecessário de recursos.

Esses parâmetros não são disponibilizados para personalização pelo usuário, pois a finalidade da aplicação é realizar a categorização de maneira consistente, sem exigir ajustes manuais durante sua utilização.

## 6. Tratamento de erros e registros

Durante o desenvolvimento, implementei mecanismos para identificar e tratar situações que poderiam comprometer o funcionamento da aplicação.

Entre as principais validações realizadas estão:

- Verificação do tipo de dado recebido, garantindo que as atividades sejam fornecidas como texto.
- Impedimento do envio de entradas vazias.
- Verificação do carregamento correto das variáveis de ambiente.
- Identificação de problemas relacionados à configuração e às credenciais de acesso.
- Tratamento de falhas de comunicação, indisponibilidade do servidor e tempo limite das requisições.
- Verificação de possíveis erros retornados pela API da LLM.

Quando ocorre uma falha de comunicação ou timeout, a aplicação apresenta uma mensagem de erro por meio do `gr.Error` e registra a ocorrência nos logs.

Já nos casos de credenciais ausentes ou inválidas, é gerado um `ValueError`, acompanhado de um registro correspondente no log.

Para organizar esses registros, desenvolvi o módulo `logger.py`, responsável por centralizar a criação dos logs de execução.

Também realizei alterações no `.gitignore` para evitar o versionamento de arquivos de configuração e informações sensíveis, como credenciais e variáveis de ambiente.

## 7. Testes automatizados

Para verificar o funcionamento dos diferentes componentes da aplicação, desenvolvi testes automatizados utilizando o `pytest`.

Os testes foram organizados nos seguintes módulos:

- **`test_client`:** verifica o comportamento do componente responsável pela comunicação com a API.
- **`test_config`:** verifica o carregamento e a validação das configurações.
- **`test_interface`:** verifica o comportamento da interface e a integração entre os componentes.
- **`test_prompt`:** verifica a validação das entradas e a preparação das solicitações enviadas à LLM.

Todos os testes utilizam integração simulada, sem depender de uma comunicação real com o servidor institucional.

Para isso, utilizei a classe `Mock()` da biblioteca `unittest.mock`, permitindo simular respostas e comportamentos da API. Dessa forma, consigo verificar o funcionamento da lógica local mesmo quando o servidor da LLM está indisponível.

Essa abordagem também permite testar diferentes situações de erro de maneira controlada e reproduzível.

## 8. Documentação técnica

Inicialmente, o README do projeto apresentava apenas instruções básicas para iniciar o container em outra máquina.

Com a evolução para o nível avançado, ampliei a documentação para apresentar melhor o funcionamento e a utilização da aplicação.

Entre as principais alterações realizadas estão:

- Apresentação do problema abordado pelo projeto.
- Justificativa para o desenvolvimento da solução.
- Descrição dos requisitos necessários.
- Instruções de instalação e configuração.
- Orientações para execução e encerramento da aplicação.
- Exemplos práticos de entrada e saída.
- Informações necessárias para configurar o acesso à LLM.

Também mantive o arquivo `.env.example`, que apresenta as variáveis necessárias para configuração sem expor credenciais reais. Durante o nível avançado, acrescentei as variáveis `SERVER_NAME` e `SERVER_PORT`.

Além disso, atualizei o `.gitignore` para proteger arquivos de configuração e informações sensíveis, evitando que sejam publicados indevidamente no repositório.

## 9. Validação e reprodutibilidade

Realizei a validação da aplicação em um ambiente limpo, diferente daquele utilizado durante o desenvolvimento, com o objetivo de verificar se terceiros conseguiriam instalar e executar o projeto seguindo as instruções disponibilizadas no README.

Durante esse processo, identifiquei alguns problemas que exigiram ajustes na documentação e na organização dos arquivos.

O primeiro problema ocorreu no Windows, devido à política de execução de scripts do PowerShell, que impedia a ativação do ambiente virtual Python. Para solucionar a situação, incluí no README a orientação para configurar temporariamente a política de execução de scripts durante a sessão atual e, em seguida, ativar o ambiente virtual.

Outro problema identificado foi a ausência da pasta de logs no repositório do GitHub. Como essa pasta era necessária para o funcionamento adequado dos registros, resolvi a situação adicionando um arquivo `logs/app.log` vazio ao repositório.

Também identifiquei que a documentação não explicava como encerrar a aplicação. Corrigi essa ausência acrescentando as instruções correspondentes ao README.

Após essas alterações, a instalação e a execução foram comprovadas em um ambiente limpo, com as instruções atualizadas. Esse processo permitiu identificar e corrigir problemas que poderiam dificultar a utilização da aplicação por outras pessoas.

## 10. Versionamento e organização do desenvolvimento

Durante o desenvolvimento dos níveis intermediário e avançado, criei duas branchs, `p0-intermediate` e `p0-advanced`, destinadas à implementação e organização das melhorias.

Organizei os commits utilizando identificadores de desenvolvimento e mensagens objetivas, buscando deixar claro o propósito de cada alteração. Um exemplo desse padrão é:

`feat: maximo de tokens por requisição`

Essa organização permitiu acompanhar melhor a evolução do código e identificar as funcionalidades implementadas em cada etapa.

Após a conclusão das alterações, atualizei o Pull Request para integrar as modificações à branch principal e também atualizei a tag `p0-avancado`, registrando a conclusão dessa etapa do projeto.

## 11. Dificuldades e aprendizados

Ao longo dos três níveis de desenvolvimento, uma das principais dificuldades foi encontrar as ferramentas adequadas para cada necessidade, compreender seu funcionamento e conseguir aplicá-las corretamente no projeto.

Também enfrentei dificuldades durante a modularização da aplicação, especialmente na divisão das responsabilidades entre os diferentes arquivos e na integração dos módulos.

Outro desafio importante foi adaptar a comunicação entre a aplicação e os diferentes provedores de LLM utilizados durante o desenvolvimento. Cada mudança exigiu compreender melhor o funcionamento das APIs, das requisições HTTP e das bibliotecas responsáveis pela integração.

Apesar dessas dificuldades, o projeto proporcionou um aprofundamento significativo dos meus conhecimentos técnicos.

Entre os principais conhecimentos desenvolvidos, destaco:

- Compreensão do funcionamento de LLMs e de suas aplicações.
- Utilização de APIs e compreensão de requisições HTTP.
- Desenvolvimento e organização de aplicações em Python.
- Utilização de bibliotecas externas e gerenciamento de dependências.
- Modularização e estruturação de projetos.
- Tratamento de exceções e criação de registros de execução.
- Desenvolvimento de testes automatizados com simulações.
- Utilização de Docker para conteinerização.
- Controle de versão com Git e organização de repositórios no GitHub.

## 12. Uso de Inteligência Artificial no projeto

Durante o desenvolvimento, utilizei ferramentas de inteligência artificial como apoio em diferentes atividades:

1. **Engenharia de Prompt:** elaboração, estruturação e aprimoramento do conjunto de instruções utilizado para orientar as respostas da LLM.
2. **Revisão de código:** identificação de possíveis erros, análise de trechos de código e sugestões pontuais de melhoria.
3. **Documentação:** revisão textual, correção gramatical e aprimoramento da clareza e organização da documentação do projeto.
4. **Apoio ao aprendizado:** esclarecimento de dúvidas técnicas e compreensão do funcionamento de bibliotecas, ferramentas e tecnologias utilizadas.
5. **Elaboração da bateria de testes:** sugestões de cenários de teste, definição de entradas para validação da aplicação e identificação de situações que permitissem verificar o comportamento esperado e o tratamento de erros.

A utilização dessas ferramentas ocorreu como apoio ao desenvolvimento e ao aprendizado, contribuindo para a resolução de problemas e para o aprimoramento da solução.

## 13. Considerações finais

A evolução do projeto ao longo dos três níveis permitiu transformar uma implementação inicial simples em uma aplicação mais organizada, modularizada e preparada para utilização por terceiros.

Durante esse processo, aprimorei a estrutura do código, implementei mecanismos de validação e tratamento de erros, desenvolvi testes automatizados e ampliei a documentação técnica.

Também aprendi a trabalhar com diferentes modelos de linguagem e formas de integração, compreendendo melhor as vantagens e limitações de cada abordagem.

Por fim, a validação em um ambiente limpo e a organização do versionamento contribuíram para tornar a entrega mais reproduzível e facilitar sua manutenção.

Considero que o desenvolvimento do projeto foi uma oportunidade importante para consolidar conhecimentos de programação, integração de serviços, organização de software e utilização de ferramentas empregadas no desenvolvimento de aplicações reais.
